#!/usr/bin/env python3
"""
reconcile_payments_momo_bank.py - Rapprochement deterministe hors-ligne des encaissements
(MTN MoMo, Orange Money, virement Afriland First Bank, virement SEPA EUR) avec les factures en attente.
Regle absolue : ne declenche jamais wf_05_facture_payee automatiquement ; produit un bordereau
de rapprochement soumis a validation humaine explicite du role 'comptable' ou 'admin'.
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path


def normalize_ref(text: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", (text or "").upper())


def reconcile_transactions(invoices: list[dict], transactions: list[dict]) -> dict:
    """
    Chaque facture attend : invoice_ref, client_name, currency ('XAF'|'EUR'), net_expected_int (entier strict).
    Chaque transaction attend : tx_id, channel ('MTN_MOMO'|'ORANGE_MONEY'|'AFRILAND_BANK'|'SEPA_EUR'),
    currency, amount_int (entier strict), memo_or_ref, payer_name.
    """
    matched = []
    partial_or_mismatch = []
    unmatched_tx = []
    duplicate_txs = []

    inv_by_norm = {normalize_ref(inv["invoice_ref"]): inv for inv in invoices}
    used_invoices = set()
    seen_tx_ids = set()
    partials_acc: dict[str, dict] = {}

    for tx in transactions:
        tx_id_raw = str(tx.get("tx_id", "")).strip()
        tx_id_norm = normalize_ref(tx_id_raw)
        if tx_id_norm and tx_id_norm in seen_tx_ids:
            duplicate_txs.append(
                {
                    **tx,
                    "status": "DUPLICATE_TX_ID_QUARANTINED",
                    "auto_trigger_wf05": False,
                }
            )
            continue
        if tx_id_norm:
            seen_tx_ids.add(tx_id_norm)

        tx_amt = int(tx["amount_int"])
        tx_cur = tx["currency"].upper()
        memo_norm = normalize_ref(tx.get("memo_or_ref", ""))

        hit_inv = None
        for norm_key, inv in inv_by_norm.items():
            if norm_key and norm_key in memo_norm:
                hit_inv = inv
                break

        if hit_inv is None:
            # Fallback : meme devise + montant exact unique non encore rapproche
            candidates = [
                inv
                for k, inv in inv_by_norm.items()
                if k not in used_invoices
                and inv["currency"].upper() == tx_cur
                and int(inv["net_expected_int"]) == tx_amt
            ]
            if len(candidates) == 1:
                hit_inv = candidates[0]

        if hit_inv is None:
            unmatched_tx.append({**tx, "status": "UNMATCHED_NEEDS_MANUAL_LOOKUP", "auto_trigger_wf05": False})
            continue

        inv_key = normalize_ref(hit_inv["invoice_ref"])
        expected_amt = int(hit_inv["net_expected_int"])
        if hit_inv["currency"].upper() != tx_cur:
            partial_or_mismatch.append(
                {
                    "invoice_ref": hit_inv["invoice_ref"],
                    "tx_id": tx["tx_id"],
                    "status": "CURRENCY_MISMATCH",
                    "expected_currency": hit_inv["currency"],
                    "received_currency": tx_cur,
                    "auto_trigger_wf05": False,
                }
            )
        elif inv_key in used_invoices:
            partial_or_mismatch.append(
                {
                    "invoice_ref": hit_inv["invoice_ref"],
                    "tx_id": tx["tx_id"],
                    "channel": tx["channel"],
                    "currency": tx_cur,
                    "expected_int": expected_amt,
                    "received_int": tx_amt,
                    "delta_int": tx_amt,
                    "status": "DUPLICATE_INVOICE_SETTLEMENT_QUARANTINED",
                    "auto_trigger_wf05": False,
                }
            )
        elif tx_amt == expected_amt:
            used_invoices.add(inv_key)
            matched.append(
                {
                    "invoice_ref": hit_inv["invoice_ref"],
                    "tx_id": tx["tx_id"],
                    "channel": tx["channel"],
                    "currency": tx_cur,
                    "amount_int": tx_amt,
                    "status": "EXACT_MATCH_AWAITING_ACCOUNTANT_SIGNOFF",
                    "required_role": "comptable",
                    "auto_trigger_wf05": False,
                }
            )
        else:
            delta = tx_amt - expected_amt
            partial_or_mismatch.append(
                {
                    "invoice_ref": hit_inv["invoice_ref"],
                    "tx_id": tx["tx_id"],
                    "channel": tx["channel"],
                    "currency": tx_cur,
                    "expected_int": expected_amt,
                    "received_int": tx_amt,
                    "delta_int": delta,
                    "status": "ACOMPTE_PARTIEL" if tx_amt < expected_amt else "SURPLUS_A_VERIFIER",
                    "auto_trigger_wf05": False,
                }
            )
            inv_ref = hit_inv["invoice_ref"]
            bucket = partials_acc.setdefault(
                inv_ref,
                {
                    "invoice_ref": inv_ref,
                    "currency": tx_cur,
                    "expected_int": expected_amt,
                    "cumulative_received_int": 0,
                    "installments_count": 0,
                    "tx_ids": [],
                    "auto_trigger_wf05": False,
                },
            )
            bucket["cumulative_received_int"] += tx_amt
            bucket["installments_count"] += 1
            bucket["tx_ids"].append(tx["tx_id"])

    for inv_ref, b in partials_acc.items():
        cum = b["cumulative_received_int"]
        exp = b["expected_int"]
        b["remaining_int"] = max(0, exp - cum)
        if cum == exp:
            b["cumulative_status"] = "CUMULATIVE_MATCH_READY_FOR_ACCOUNTANT"
            used_invoices.add(normalize_ref(inv_ref))
        elif cum > exp:
            b["cumulative_status"] = "CUMULATIVE_SURPLUS_TO_VERIFY"
        else:
            b["cumulative_status"] = "CUMULATIVE_PARTIAL_INCOMPLETE"

    return {
        "human_gate_policy": "AUCUN_DECLENCHEMENT_AUTOMATIQUE_WF05",
        "exact_matches": matched,
        "discrepancies_or_partials": partial_or_mismatch,
        "duplicate_transactions": duplicate_txs,
        "cumulative_partials_by_invoice": partials_acc,
        "unmatched_transactions": unmatched_tx,
    }


def run_self_test() -> int:
    invoices = [
        {"invoice_ref": "FAC-2026-0104", "client_name": "Client Agro CEMAC", "currency": "XAF", "net_expected_int": 945_000},
        {"invoice_ref": "FAC-2026-0105", "client_name": "Client SaaS Paris", "currency": "EUR", "net_expected_int": 1_250_000},
        {"invoice_ref": "FAC-2026-0106", "client_name": "Client Retail Douala", "currency": "XAF", "net_expected_int": 500_000},
    ]
    txs = [
        {
            "tx_id": "MOMO-CM-88991",
            "channel": "MTN_MOMO",
            "currency": "XAF",
            "amount_int": 945_000,
            "memo_or_ref": "Reglement FAC 2026 0104",
            "payer_name": "Client Agro CEMAC",
        },
        {
            "tx_id": "SEPA-FR-44321",
            "channel": "SEPA_EUR",
            "currency": "EUR",
            "amount_int": 1_250_000,
            "memo_or_ref": "VIR SEPA FAC-2026-0105",
            "payer_name": "Client SaaS Paris",
        },
        {
            "tx_id": "OM-CM-77210",
            "channel": "ORANGE_MONEY",
            "currency": "XAF",
            "amount_int": 250_000,
            "memo_or_ref": "Acompte 50pct FAC-2026-0106",
            "payer_name": "Client Retail Douala",
        },
    ]
    report = reconcile_transactions(invoices, txs)
    assert len(report["exact_matches"]) == 2
    assert all(m["auto_trigger_wf05"] is False for m in report["exact_matches"])
    assert len(report["discrepancies_or_partials"]) == 1
    assert report["discrepancies_or_partials"][0]["status"] == "ACOMPTE_PARTIEL"

    # Cas durcis ADR-021 : doublon tx_id, double solde facture et acompte en 2 tranches MoMo
    txs_hard = txs + [
        {
            "tx_id": "MOMO-CM-88991",
            "channel": "MTN_MOMO",
            "currency": "XAF",
            "amount_int": 945_000,
            "memo_or_ref": "Doublon export MOMO FAC 2026 0104",
            "payer_name": "Client Agro CEMAC",
        },
        {
            "tx_id": "AFR-CM-99911",
            "channel": "AFRILAND_BANK",
            "currency": "XAF",
            "amount_int": 945_000,
            "memo_or_ref": "Second virement par erreur FAC-2026-0104",
            "payer_name": "Client Agro CEMAC",
        },
        {
            "tx_id": "OM-CM-77211",
            "channel": "ORANGE_MONEY",
            "currency": "XAF",
            "amount_int": 250_000,
            "memo_or_ref": "Solde 2e tranche FAC-2026-0106",
            "payer_name": "Client Retail Douala",
        },
    ]
    rep_hard = reconcile_transactions(invoices, txs_hard)
    assert len(rep_hard["exact_matches"]) == 2, "Une facture deja soldee ne doit jamais produire un 3e exact_match"
    assert len(rep_hard["duplicate_transactions"]) == 1
    assert rep_hard["duplicate_transactions"][0]["status"] == "DUPLICATE_TX_ID_QUARANTINED"
    assert any(d["status"] == "DUPLICATE_INVOICE_SETTLEMENT_QUARANTINED" for d in rep_hard["discrepancies_or_partials"])
    cum_106 = rep_hard["cumulative_partials_by_invoice"]["FAC-2026-0106"]
    assert cum_106["cumulative_received_int"] == 500_000 and cum_106["installments_count"] == 2
    assert cum_106["cumulative_status"] == "CUMULATIVE_MATCH_READY_FOR_ACCOUNTANT"
    print("[PASS] reconcile_payments_momo_bank.py : self-test 6/6 (MTN MoMo Net AIR, SEPA EUR, Anti-Doublon tx_id/facture, Cumul 2 tranches + Verrou Comptable) OK.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Offline MoMo / Bank / SEPA Payment Reconciliation")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--invoices-json", help="Fichier JSON des factures ouvertes")
    parser.add_argument("--tx-csv", help="Export CSV des transactions bancaires ou Mobile Money")
    parser.add_argument("--output-json", help="Rapport JSON de rapprochement pour le comptable")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    if args.invoices_json and args.tx_csv:
        invs = json.loads(Path(args.invoices_json).read_text(encoding="utf-8"))
        with Path(args.tx_csv).open("r", encoding="utf-8") as f:
            txs = list(csv.DictReader(f))
        res = reconcile_transactions(invs, txs)
        if args.output_json:
            Path(args.output_json).write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"[PASS] Rapprochement termine : {len(res['exact_matches'])} correspondance(s) exacte(s) soumise(s) au comptable.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
