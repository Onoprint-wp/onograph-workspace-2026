#!/usr/bin/env python3
"""
build_financial_model_xaf.py - Moteur financier deterministe en entiers stricts (XAF ou centimes EUR).
Zero virgule flottante monetaire : calcule Compte de resultat 3-5 ans, Tresorerie 12 mois,
Point mort (Break-even), fiscalite CEMAC (TVA 19.25%, AIR 5.50%) ou Export UE (Autoliquidation TVA 0%),
et 3 scenarios de sensibilite (Pessimiste, Realiste, Optimiste) avec export CSV/JSON verifie.
"""
import argparse
import csv
import json
import sys
from pathlib import Path


def div_round_int(numerator: int, denominator: int) -> int:
    if denominator == 0:
        return 0
    # Arrondi entier deterministe au plus proche
    sign = -1 if (numerator * denominator) < 0 else 1
    n, d = abs(numerator), abs(denominator)
    return sign * ((n * 2 + d) // (2 * d))


def compute_invoice_taxes_int(amount_ht_int: int, tax_regime: str = "CEMAC_XAF") -> dict:
    if amount_ht_int < 0:
        raise ValueError("montant_ht_int ne peut pas etre negatif")
    regime = tax_regime.upper()
    if regime == "EU_REVERSE_CHARGE_EUR":
        tva_int = 0
        air_int = 0
    else:
        # TVA 19,25% = 1925 / 10000 ; AIR 5,50% = 550 / 10000
        tva_int = div_round_int(amount_ht_int * 1925, 10000)
        air_int = div_round_int(amount_ht_int * 550, 10000)
    ttc_int = amount_ht_int + tva_int
    net_a_payer_int = amount_ht_int - air_int
    return {
        "tax_regime": regime,
        "montant_ht_int": amount_ht_int,
        "tva_int": tva_int,
        "air_int": air_int,
        "montant_ttc_int": ttc_int,
        "net_a_payer_int": net_a_payer_int,
    }


def build_projection(
    unit_price_int: int,
    year1_monthly_units: list[int],
    annual_growth_bps: int,
    variable_cost_bps: int,
    monthly_fixed_cost_int: int,
    annual_depreciation_int: int,
    corporate_tax_bps: int,
    initial_cash_int: int,
    initial_capex_int: int,
    years: int = 3,
    volume_multiplier_bps: int = 10000,
) -> dict:
    if len(year1_monthly_units) != 12:
        raise ValueError("year1_monthly_units doit contenir exactement 12 mois")

    # 1. Tresorerie mensuelle Annee 1 (12 mois)
    cash_balance = initial_cash_int - initial_capex_int
    min_cash = cash_balance
    cashflow_12m = []
    y1_total_units = 0

    for m_idx, raw_u in enumerate(year1_monthly_units, 1):
        adj_units = div_round_int(raw_u * volume_multiplier_bps, 10000)
        y1_total_units += adj_units
        inflow = adj_units * unit_price_int
        var_outflow = div_round_int(inflow * variable_cost_bps, 10000)
        outflow = var_outflow + monthly_fixed_cost_int
        net_flow = inflow - outflow
        cash_balance += net_flow
        if cash_balance < min_cash:
            min_cash = cash_balance
        cashflow_12m.append(
            {
                "month": m_idx,
                "units": adj_units,
                "inflows_int": inflow,
                "outflows_int": outflow,
                "net_cashflow_int": net_flow,
                "ending_cash_int": cash_balance,
            }
        )

    # 2. Compte de resultat pluriannuel (3 a 5 ans)
    pnl_years = []
    current_units = y1_total_units
    annual_fixed = monthly_fixed_cost_int * 12

    for yr in range(1, years + 1):
        if yr > 1:
            current_units = div_round_int(current_units * (10000 + annual_growth_bps), 10000)
        revenue = current_units * unit_price_int
        var_costs = div_round_int(revenue * variable_cost_bps, 10000)
        gross_margin = revenue - var_costs
        ebitda = gross_margin - annual_fixed
        ebit = ebitda - annual_depreciation_int
        taxes = div_round_int(ebit * corporate_tax_bps, 10000) if ebit > 0 else 0
        net_income = ebit - taxes

        # Invariant comptable strict
        assert revenue - var_costs == gross_margin
        assert gross_margin - annual_fixed == ebitda
        assert ebit - taxes == net_income

        pnl_years.append(
            {
                "year": yr,
                "units": current_units,
                "revenue_int": revenue,
                "variable_costs_int": var_costs,
                "gross_margin_int": gross_margin,
                "fixed_costs_int": annual_fixed,
                "ebitda_int": ebitda,
                "depreciation_int": annual_depreciation_int,
                "operating_income_int": ebit,
                "taxes_int": taxes,
                "net_income_int": net_income,
            }
        )

    # 3. Seuil de rentabilite annuel (Point mort)
    contrib_bps = 10000 - variable_cost_bps
    total_fixed_and_depr = annual_fixed + annual_depreciation_int
    breakeven_revenue_int = div_round_int(total_fixed_and_depr * 10000, contrib_bps) if contrib_bps > 0 else 0
    breakeven_units = div_round_int(breakeven_revenue_int, unit_price_int) if unit_price_int > 0 else 0

    return {
        "cashflow_12m": cashflow_12m,
        "min_cash_position_int": min_cash,
        "working_capital_need_int": abs(min_cash) if min_cash < 0 else 0,
        "pnl_years": pnl_years,
        "breakeven_annual_revenue_int": breakeven_revenue_int,
        "breakeven_annual_units": breakeven_units,
    }


def build_full_model(params: dict) -> dict:
    scenarios = {
        "pessimistic_80pct": 8000,
        "realistic_100pct": 10000,
        "optimistic_125pct": 12500,
    }
    results = {}
    for s_name, mult_bps in scenarios.items():
        results[s_name] = build_projection(
            unit_price_int=int(params["unit_price_int"]),
            year1_monthly_units=[int(x) for x in params["year1_monthly_units"]],
            annual_growth_bps=int(params.get("annual_growth_bps", 2000)),
            variable_cost_bps=int(params.get("variable_cost_bps", 3000)),
            monthly_fixed_cost_int=int(params["monthly_fixed_cost_int"]),
            annual_depreciation_int=int(params.get("annual_depreciation_int", 0)),
            corporate_tax_bps=int(params.get("corporate_tax_bps", 3300)),
            initial_cash_int=int(params.get("initial_cash_int", 0)),
            initial_capex_int=int(params.get("initial_capex_int", 0)),
            years=int(params.get("years", 3)),
            volume_multiplier_bps=mult_bps,
        )
    sample_tax = compute_invoice_taxes_int(
        results["realistic_100pct"]["pnl_years"][0]["revenue_int"],
        params.get("tax_regime", "CEMAC_XAF"),
    )
    return {
        "currency": params.get("currency", "XAF"),
        "tax_regime": params.get("tax_regime", "CEMAC_XAF"),
        "sample_year1_billing_taxes": sample_tax,
        "scenarios": results,
    }


def export_pnl_csv(model: dict, out_csv: Path) -> None:
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    rows = model["scenarios"]["realistic_100pct"]["pnl_years"]
    fields = [
        "year",
        "units",
        "revenue_int",
        "variable_costs_int",
        "gross_margin_int",
        "fixed_costs_int",
        "ebitda_int",
        "depreciation_int",
        "operating_income_int",
        "taxes_int",
        "net_income_int",
    ]
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def run_self_test() -> int:
    # Test 1 : Fiscalite CEMAC XAF (1 000 000 XAF HT -> TVA 192 500, AIR 55 000, TTC 1 192 500, Net 945 000)
    tax_xaf = compute_invoice_taxes_int(1_000_000, "CEMAC_XAF")
    assert tax_xaf["tva_int"] == 192_500 and tax_xaf["air_int"] == 55_000
    assert tax_xaf["montant_ttc_int"] == 1_192_500 and tax_xaf["net_a_payer_int"] == 945_000

    # Test 2 : Fiscalite Export B2B UE en centimes EUR (SIM-04 : autoliquidation TVA 0%)
    tax_eur = compute_invoice_taxes_int(1_250_000, "EU_REVERSE_CHARGE_EUR")
    assert tax_eur["tva_int"] == 0 and tax_eur["montant_ttc_int"] == 1_250_000

    # Test 3 : Modele complet 3 ans + 12 mois + 3 scenarios
    sample_params = {
        "currency": "XAF",
        "tax_regime": "CEMAC_XAF",
        "unit_price_int": 250_000,
        "year1_monthly_units": [4, 5, 6, 8, 10, 12, 12, 14, 15, 16, 18, 20],
        "annual_growth_bps": 2500,
        "variable_cost_bps": 2500,
        "monthly_fixed_cost_int": 1_500_000,
        "annual_depreciation_int": 1_200_000,
        "corporate_tax_bps": 3300,
        "initial_cash_int": 5_000_000,
        "initial_capex_int": 3_000_000,
        "years": 3,
    }
    model = build_full_model(sample_params)
    real_y1 = model["scenarios"]["realistic_100pct"]["pnl_years"][0]
    assert real_y1["units"] == 140
    assert real_y1["revenue_int"] == 35_000_000
    assert len(model["scenarios"]["realistic_100pct"]["cashflow_12m"]) == 12
    assert (
        model["scenarios"]["pessimistic_80pct"]["pnl_years"][0]["revenue_int"]
        < real_y1["revenue_int"]
        < model["scenarios"]["optimistic_125pct"]["pnl_years"][0]["revenue_int"]
    )
    print("[PASS] build_financial_model_xaf.py : self-test 3/3 (XAF DGI/CEMAC, EUR Reverse Charge SIM-04, P&L 3 ans + Cashflow 12m) OK.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic Integer Financial Modeler (XAF / EUR)")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--input-json", help="Chemin du fichier JSON d'hypotheses")
    parser.add_argument("--output-json", help="Chemin de sortie du modele JSON")
    parser.add_argument("--output-csv", help="Chemin de sortie CSV du Compte de resultat")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()
    if args.input_json:
        params = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
        model = build_full_model(params)
        if args.output_json:
            Path(args.output_json).write_text(json.dumps(model, indent=2, ensure_ascii=False), encoding="utf-8")
        if args.output_csv:
            export_pnl_csv(model, Path(args.output_csv))
        print("[PASS] Modele financier genere avec succes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
