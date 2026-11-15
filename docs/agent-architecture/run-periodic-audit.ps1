<#
.SYNOPSIS
    Audit periodique unifie ONOGRAPH (Hebdomadaire / Mensuel) strictement en lecture seule.
.DESCRIPTION
    Execute en 1 commande tous les controles de sante de l'architecture agentique ONOGRAPH v1.0,
    de la doctrine MODEL -> REAL PRODUCT et de la grille Pre-Production Bloc 06 (JWT, Secrets,
    Logs, Sauvegardes & Restore Drill), sans modifier aucun fichier.
    Toutes les sorties sont redigees exclusivement en francais.
.EXAMPLE
    pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Hebdomadaire
    pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Mensuel
#>
param(
    [ValidateSet("Hebdomadaire", "Mensuel", "Weekly", "Monthly")]
    [string]$Mode = "Hebdomadaire",

    [string]$WorkspacePath = "",

    [int]$MaxLlmsTxtAgeDays = 30,

    [int]$MaxRestoreDrillAgeDays = 90,

    [switch]$IncludeTrainingSamples = $false
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$isMonthly = $Mode -in @("Mensuel", "Monthly")
$modeLabel = if ($isMonthly) { "MENSUEL (MODEL -> REAL PRODUCT & PRE-PROD BLOC 06)" } else { "HEBDOMADAIRE (SANTE ARCHITECTURE, ZERO-ERREUR & FRAICHEUR)" }

if ([string]::IsNullOrWhiteSpace($WorkspacePath)) {
    $root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
} else {
    $root = (Resolve-Path -LiteralPath $WorkspacePath).Path
}

$nowStr = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss")
Write-Output "================================================================================"
Write-Output " BILAN PERIODIQUE ONOGRAPH - MODE $modeLabel"
Write-Output " Workspace : $root"
Write-Output " Date      : $nowStr (Lecture seule stricte : 0 fichier modifie)"
Write-Output "================================================================================"

$globalFailures = New-Object System.Collections.Generic.List[string]
$globalWarnings = New-Object System.Collections.Generic.List[string]
$globalNotVerified = New-Object System.Collections.Generic.List[string]

# ------------------------------------------------------------------------------
# 1. Validation de l'Architecture Agentique (.agents/ & docs/)
# ------------------------------------------------------------------------------
Write-Output "`n[1/4] Controle de l'architecture agentique (validate_architecture.js)..."
$archProbe = Join-Path $root ".agents\skills\release-quality-gate\scripts\validate_architecture.js"
if (-not (Test-Path -LiteralPath $archProbe)) {
    $globalFailures.Add("Sonde validate_architecture.js introuvable : $archProbe")
    Write-Output "  [FAIL] validate_architecture.js introuvable."
} else {
    $archOut = & node $archProbe $root 2>&1
    $archExit = $LASTEXITCODE
    if ($archExit -ne 0) {
        $globalFailures.Add("Echec de validate_architecture.js (code $archExit)")
        Write-Output "  [FAIL] Architecture non conforme :"
        $archOut | ForEach-Object { Write-Output "    $_" }
    } else {
        $passCount = ($archOut | Where-Object { $_ -match "\[PASS\]" } | Measure-Object).Count
        Write-Output "  [PASS] Architecture agentique conforme ($passCount controles valides)."
    }
}

# ------------------------------------------------------------------------------
# 2. Controle Constitutionnel Zero-Erreur (Loi 1 U+2014, Loi 3 Int, Secrets)
# ------------------------------------------------------------------------------
Write-Output "`n[2/4] Controle constitutionnel Zero-Erreur (zero_error_gate.js)..."
$zeroGate = Join-Path $root "06_ECOSYSTEME\agency-guardrails-zero-error\scripts\zero_error_gate.js"
if (-not (Test-Path -LiteralPath $zeroGate)) {
    $skillsJsonPath = Join-Path $root ".agents\skills.json"
    if (Test-Path -LiteralPath $skillsJsonPath) {
        try {
            $sj = Get-Content -LiteralPath $skillsJsonPath -Raw -Encoding UTF8 | ConvertFrom-Json
            foreach ($entry in $sj.entries) {
                if ($entry.path -and (Test-Path -LiteralPath $entry.path)) {
                    $candidate = Join-Path $entry.path "agency-guardrails-zero-error\scripts\zero_error_gate.js"
                    if (Test-Path -LiteralPath $candidate) {
                        $zeroGate = $candidate
                        break
                    }
                }
            }
        } catch {}
    }
}

if (Test-Path -LiteralPath $zeroGate) {
    $zgOut = & node $zeroGate $root 2>&1
    $zgExit = $LASTEXITCODE
    if ($zgExit -ne 0) {
        $globalFailures.Add("Violation detectee par zero_error_gate.js")
        Write-Output "  [FAIL] Anomalie Zero-Erreur detectee :"
        $zgOut | ForEach-Object { Write-Output "    $_" }
    } else {
        Write-Output "  [PASS] Zero violation constitutionnelle (0 tiret U+2014, 0 secret expose)."
    }
} else {
    $globalWarnings.Add("Sonde zero_error_gate.js non localisee sur ce perimetre")
    Write-Output "  [WARN] zero_error_gate.js absent sur ce perimetre."
}

# ------------------------------------------------------------------------------
# 3. Etat Git du Workspace (Modifications non commitees)
# ------------------------------------------------------------------------------
Write-Output "`n[3/4] Verification de la proprete Git (git status --short)..."
if (Test-Path -LiteralPath (Join-Path $root ".git")) {
    $gitStatus = & git -C $root status --short 2>&1
    if ($LASTEXITCODE -eq 0) {
        $dirtyLines = @($gitStatus | Where-Object { -not [string]::IsNullOrWhiteSpace($_) })
        if ($dirtyLines.Count -eq 0) {
            Write-Output "  [PASS] Arborescence Git parfaitement propre (0 fichier en attente)."
        } else {
            $globalWarnings.Add("$($dirtyLines.Count) fichier(s) modifie(s) ou non suivi(s) dans Git")
            Write-Output "  [WARN] $($dirtyLines.Count) fichier(s) non commite(s) :"
            $dirtyLines | Select-Object -First 15 | ForEach-Object { Write-Output "    $_" }
            if ($dirtyLines.Count -gt 15) {
                Write-Output "    ... ($($dirtyLines.Count - 15) autres fichiers)"
            }
        }
    }
} else {
    $globalWarnings.Add("Aucun depot Git (.git) detecte a la racine")
    Write-Output "  [WARN] Aucun depot Git initialise sur $root."
}

# ------------------------------------------------------------------------------
# Decouverte automatique des dossiers de projets metiers
# ------------------------------------------------------------------------------
$projectDirs = New-Object System.Collections.Generic.List[System.IO.DirectoryInfo]
$skippedTrainingSamples = 0
foreach ($container in @("01_SITES_WEB", "05_APPLICATIONS")) {
    $cPath = Join-Path $root $container
    if (Test-Path -LiteralPath $cPath) {
        Get-ChildItem -LiteralPath $cPath -Directory | Where-Object {
            (Get-ChildItem -LiteralPath $_.FullName -Force | Where-Object { $_.Name -ne ".gitkeep" } | Measure-Object).Count -gt 0
        } | ForEach-Object {
            $sampleMarker = Join-Path $_.FullName ".onograph-training-sample"
            if ((Test-Path -LiteralPath $sampleMarker) -and (-not $IncludeTrainingSamples)) {
                $skippedTrainingSamples++
            } else {
                $projectDirs.Add($_)
            }
        }
    }
}
# Si le workspace est lui-meme un projet autonome (sans 01_SITES_WEB ni 05_APPLICATIONS)
# et contient au moins un fichier ou dossier metier hors gouvernance ONOGRAPH
if ($projectDirs.Count -eq 0 -and $skippedTrainingSamples -eq 0 -and -not (Test-Path -LiteralPath (Join-Path $root "00_FONDATIONS"))) {
    $govEntries = @(".git", ".agents", "docs", "AGENTS.md", "README.md", ".gitignore", ".onograph-training-sample")
    $hasProductEntries = @(Get-ChildItem -LiteralPath $root -Force | Where-Object { $_.Name -notin $govEntries }).Count -gt 0
    if ($hasProductEntries) {
        $projectDirs.Add((Get-Item -LiteralPath $root))
    }
}

# ------------------------------------------------------------------------------
# 4. Controles par Projet (Fraicheur Hebdo OU Audit Complet Mensuel Bloc 06 + IA)
# ------------------------------------------------------------------------------
if (-not $isMonthly) {
    Write-Output "`n[4/4] Fraicheur GEO (/llms.txt) et suites d'evaluation IA sur $($projectDirs.Count) projet(s) actif(s)..."
    if ($skippedTrainingSamples -gt 0) {
        Write-Output "  [INFO] $skippedTrainingSamples cas d'ecole de formation ignore(s) (.onograph-training-sample). Ajoutez -IncludeTrainingSamples pour les auditer."
    }
    if ($projectDirs.Count -eq 0) {
        Write-Output "  [INFO] Aucun sous-projet client actif a auditer."
    }
    foreach ($proj in $projectDirs) {
        $relName = $proj.FullName.Replace($root, "").TrimStart('\', '/')
        if ([string]::IsNullOrWhiteSpace($relName)) { $relName = $proj.Name }

        $llmsCandidates = @(
            (Join-Path $proj.FullName "public\llms.txt"),
            (Join-Path $proj.FullName "llms.txt")
        )
        $llmsFile = $llmsCandidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
        $llmsInfo = "Absent (N/A ou non encore genere)"
        if ($llmsFile) {
            $ageDays = [math]::Floor(((Get-Date) - (Get-Item -LiteralPath $llmsFile).LastWriteTime).TotalDays)
            if ($ageDays -gt $MaxLlmsTxtAgeDays) {
                $llmsInfo = "A ACTUALISER ($ageDays j > $MaxLlmsTxtAgeDays j)"
                $globalWarnings.Add("${relName} : llms.txt date de $ageDays jours")
            } else {
                $llmsInfo = "A jour ($ageDays j)"
            }
        }

        $evalFile = Join-Path $proj.FullName "evals\golden_cases.json"
        $evalInfo = "Aucun (mode sans IA runtime)"
        if (Test-Path -LiteralPath $evalFile) {
            try {
                $evJson = Get-Content -LiteralPath $evalFile -Raw -Encoding UTF8 | ConvertFrom-Json
                $caseCount = @($evJson.cases).Count
                $evalInfo = "$caseCount cas de reference"
            } catch {
                $evalInfo = "JSON INVALIDE"
                $globalFailures.Add("${relName} : evals/golden_cases.json invalide")
            }
        }

        Write-Output ("  - Projet : {0} | llms.txt : {1} | Evals IA : {2}" -f $relName, $llmsInfo, $evalInfo)
    }
} else {
    Write-Output "`n[4/4] Audit Mensuel MODEL -> REAL PRODUCT & Pre-Production Bloc 06 sur $($projectDirs.Count) projet(s) actif(s)..."
    if ($skippedTrainingSamples -gt 0) {
        Write-Output "  [INFO] $skippedTrainingSamples cas d'ecole de formation ignore(s) (.onograph-training-sample). Ajoutez -IncludeTrainingSamples pour les auditer."
    }
    $prodProbe = Join-Path $root ".agents\skills\release-quality-gate\scripts\verify_production_gate_probe.js"
    $aiProbe   = Join-Path $root ".agents\skills\ai-production-engineering\scripts\verify_ai_engineering_probe.js"
    $editProbe = Join-Path $root ".agents\skills\release-quality-gate\scripts\verify_editorial_probe.js"

    if ($projectDirs.Count -eq 0) {
        Write-Output "  [INFO] Aucun sous-projet client actif a auditer."
    }

    foreach ($proj in $projectDirs) {
        $relName = $proj.FullName.Replace($root, "").TrimStart('\', '/')
        if ([string]::IsNullOrWhiteSpace($relName)) { $relName = $proj.Name }

        # Execution sonde Pre-Production Bloc 06
        $prodOut = & node $prodProbe $proj.FullName 2>&1
        $prodExit = $LASTEXITCODE
        $prodText = ($prodOut -join "`n")

        $profil = "N/A"
        if ($prodText -match "Profil technologique evalue\s*:\s*(PROFIL\s+[A-E])") {
            $profil = $Matches[1]
        }

        $prodStatus = "PASS"
        $isSpecOnly = $prodText -match "\[PRODUIT\] Stade SPECIFICATION uniquement"
        if ($prodExit -ne 0 -or $prodText -match "VERDICT PRE-PROD\s*:\s*FAIL") {
            $prodStatus = "FAIL"
            $globalFailures.Add("${relName} [${profil}] : echec sonde Pre-Production Bloc 06")
        } elseif ($isSpecOnly) {
            $prodStatus = "NOT VERIFIED (SPEC_ONLY)"
            $globalNotVerified.Add("${relName} [${profil}] : stade SPECIFICATION uniquement (0 fichier executable construit -> pas encore un REAL PRODUCT)")
        } elseif ($prodText -match "VERDICT PRE-PROD\s*:\s*NOT VERIFIED") {
            $prodStatus = "NOT VERIFIED"
            $globalNotVerified.Add("${relName} [${profil}] : prerequis Pre-Production en attente (PRODUCTION_READINESS / Restore Drill)")
        } elseif ($prodText -match "VERDICT PRE-PROD\s*:\s*PASS WITH WARNINGS") {
            $prodStatus = "PASS WITH WARNINGS"
            $globalWarnings.Add("${relName} [${profil}] : avertissements d'hygiene Clean Code 85/15 detectes par verify_production_gate_probe.js")
        }

        # Verification de l'anciennete du dernier Restore Drill si renseigne
        $drillInfo = if ($isSpecOnly) { "Produit non construit (SPEC)" } elseif ($profil -eq "PROFIL A") { "Git statique (OK)" } else { "Non atteste" }
        foreach ($manRel in @("PRODUCTION_READINESS.md", "docs\PRODUCTION_READINESS.md")) {
            $manFull = Join-Path $proj.FullName $manRel
            if (Test-Path -LiteralPath $manFull) {
                $manRaw = Get-Content -LiteralPath $manFull -Raw -Encoding UTF8
                if ($manRaw -match "Date Dernier Restore Drill\*\*\s*:\s*`?(\d{4}-\d{2}-\d{2})`?") {
                    $drillDateStr = $Matches[1]
                    try {
                        $drillDate = [datetime]::ParseExact($drillDateStr, "yyyy-MM-dd", $null)
                        $drillAge = [math]::Floor(((Get-Date) - $drillDate).TotalDays)
                        if ($drillAge -gt $MaxRestoreDrillAgeDays) {
                            $drillInfo = "EXPIRE ($drillDateStr, $drillAge j > $MaxRestoreDrillAgeDays j)"
                            $prodStatus = "NOT VERIFIED"
                            $globalNotVerified.Add("${relName} : Restore Drill expire ($drillAge jours)")
                        } else {
                            $drillInfo = "Valide ($drillDateStr, $drillAge j)"
                        }
                    } catch {
                        $drillInfo = "Date invalide"
                    }
                }
                break
            }
        }

        # Execution sonde AI Production Engineering
        $aiOut = & node $aiProbe $proj.FullName 2>&1
        $aiExit = $LASTEXITCODE
        $aiStatus = if ($aiExit -eq 0) { "PASS" } else { "FAIL" }
        if ($aiExit -ne 0) {
            $globalFailures.Add("${relName} : echec sonde AI Production Engineering")
        }

        # Execution sonde Clarte Editoriale & Gouvernance i18n
        $editStatus = "N/A"
        if (Test-Path -LiteralPath $editProbe) {
            $editOut = & node $editProbe $proj.FullName 2>&1
            $editExit = $LASTEXITCODE
            $editText = ($editOut -join "`n")
            if ($editExit -ne 0) {
                $editStatus = "FAIL"
                $globalFailures.Add("${relName} : echec sonde Clarte Editoriale & i18n")
            } elseif ($editText -match "PASS WITH WARNINGS") {
                $editStatus = "WARN"
                $globalWarnings.Add("${relName} : avertissements ergonomiques detectes par verify_editorial_probe.js")
            } else {
                $editStatus = "PASS"
            }
        }

        $projVerdict = if ($prodStatus -eq "FAIL" -or $aiStatus -eq "FAIL" -or $editStatus -eq "FAIL") {
            "FAIL"
        } elseif ($prodStatus -like "NOT VERIFIED*") {
            "NOT VERIFIED"
        } else {
            "PASS"
        }

        Write-Output ("  - {0} [{1}] => Pre-Prod: {2} | IA: {3} | Editorial: {4} | Restore Drill: {5} | Verdict: {6}" -f $relName, $profil, $prodStatus, $aiStatus, $editStatus, $drillInfo, $projVerdict)
    }
}

# ------------------------------------------------------------------------------
# Synthese et Verdict Officiel ONOGRAPH
# ------------------------------------------------------------------------------
Write-Output "`n================================================================================"
if ($globalFailures.Count -gt 0) {
    $finalVerdict = "FAIL"
} elseif ($isMonthly -and $globalNotVerified.Count -gt 0) {
    $finalVerdict = "NOT VERIFIED"
} elseif ($globalWarnings.Count -gt 0) {
    $finalVerdict = "PASS WITH WARNINGS"
} else {
    $finalVerdict = "PASS"
}

Write-Output " VERDICT GLOBAL : $finalVerdict"
if ($globalFailures.Count -gt 0) {
    Write-Output " Points bloquants (FAIL) :"
    $globalFailures | ForEach-Object { Write-Output "   - $_" }
}
if ($globalNotVerified.Count -gt 0) {
    Write-Output " Preuves d'exploitation a completer avant mise en ligne (NOT VERIFIED) :"
    $globalNotVerified | ForEach-Object { Write-Output "   - $_" }
}
if ($globalWarnings.Count -gt 0) {
    Write-Output " Points d'attention (WARNINGS) :"
    $globalWarnings | ForEach-Object { Write-Output "   - $_" }
}
Write-Output "================================================================================"

if ($globalFailures.Count -gt 0) {
    exit 1
}
exit 0
