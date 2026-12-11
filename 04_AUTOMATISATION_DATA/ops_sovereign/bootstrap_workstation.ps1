# bootstrap_workstation.ps1
# Verification non destructive d'un poste collaborateur (Multi-PC Onboarding ONOGRAPH v2.1)
param(
    [string]$WorkspaceRoot = (Resolve-Path (Join-Path $PSScriptRoot "../.." )).Path
)

$ErrorActionPreference = "Stop"
$failures = 0

Write-Host "=== ONOGRAPH WORKSTATION BOOTSTRAP CHECK v2.1 ==="
Write-Host "Workspace : $WorkspaceRoot"

# 1. Outils requis
foreach ($cmd in @("node", "python", "git")) {
    $found = Get-Command $cmd -ErrorAction SilentlyContinue
    if (-not $found) {
        Write-Host "[FAIL] Binaire manquant dans le PATH : $cmd"
        $failures++
    } else {
        $ver = & $cmd --version 2>&1 | Select-Object -First 1
        Write-Host "[PASS] $cmd detecte : $ver"
    }
}

# 2. Verification du hook pre_tool_guard.js
$hooksPath = Join-Path $WorkspaceRoot ".agents/hooks.json"
$guardPath = Join-Path $WorkspaceRoot ".agents/scripts/pre_tool_guard.js"
if ((Test-Path $hooksPath) -and (Test-Path $guardPath)) {
    $hooksJson = Get-Content $hooksPath -Raw -Encoding UTF8 | ConvertFrom-Json
    $guardEntry = $hooksJson.'onograph-destructive-command-guard'
    if (($hooksJson.enabled -eq $true) -or ($null -ne $guardEntry -and $guardEntry.enabled -eq $true)) {
        Write-Host "[PASS] Hook de securite .agents/hooks.json actif."
    } else {
        Write-Host "[FAIL] .agents/hooks.json existe mais enabled != true."
        $failures++
    }
} else {
    Write-Host "[FAIL] Fichiers hooks.json ou pre_tool_guard.js introuvables."
    $failures++
}

# 3. Verification de la matrice des 18 skills
$matrixPath = Join-Path $WorkspaceRoot "06_ECOSYSTEME/SKILL_ROUTING_MATRIX.json"
if (Test-Path $matrixPath) {
    $matrix = Get-Content $matrixPath -Raw -Encoding UTF8 | ConvertFrom-Json
    $count = $matrix.skills.Count
    $missingSkills = 0
    foreach ($s in $matrix.skills) {
        $relSkill = if ($s.skill_md) { $s.skill_md } else { "06_ECOSYSTEME/$($s.id)/SKILL.md" }
        $sp = Join-Path $WorkspaceRoot $relSkill
        if (-not (Test-Path $sp)) {
            Write-Host "[FAIL] SKILL.md introuvable : $relSkill"
            $missingSkills++
        }
    }
    if ($missingSkills -eq 0 -and $count -eq 18) {
        Write-Host "[PASS] Matrice des 18 skills verifiee (18/18 SKILL.md presents)."
    } else {
        Write-Host "[FAIL] Matrice invalide : $count skills declares, $missingSkills manquants."
        $failures++
    }
} else {
    Write-Host "[FAIL] 06_ECOSYSTEME\SKILL_ROUTING_MATRIX.json introuvable."
    $failures++
}

if ($failures -gt 0) {
    Write-Host "VERDICT BOOTSTRAP : FAIL ($failures anomalie(s))"
    exit 1
}
Write-Host "VERDICT BOOTSTRAP : PASS (Poste conforme a la constitution ONOGRAPH v2.1)"
exit 0
