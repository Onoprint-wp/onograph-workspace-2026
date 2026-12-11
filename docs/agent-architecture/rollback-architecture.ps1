<#
.SYNOPSIS
    Script securise de retour arriere (Rollback) pour ONOGRAPH Agent Architecture v1.0.
.DESCRIPTION
    Permet de retirer uniquement les fichiers de configuration et de documentation ajoutes
    par l'installation ONOGRAPH Agent Architecture v1.0, sans jamais toucher aux dossiers
    metier existants (00_FONDATIONS a 06_ECOSYSTEME, _RESSOURCES, README.md).
    Par defaut, s'execute en mode simulation (-DryRun) sans rien supprimer.
#>
param(
    [switch]$DryRun = $true,
    [switch]$ConfirmRollback = $false
)

$ErrorActionPreference = "Stop"
$wsRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)

$managedPaths = @(
    "AGENTS.md",
    ".agents\package.json",
    ".agents\hooks.json",
    ".agents\scripts\pre_tool_guard.js",
    ".agents\skills.json",
    ".agents\rules\architecture.md",
    ".agents\rules\code-quality.md",
    ".agents\rules\collaboration.md",
    ".agents\rules\omnicanal-and-stage-gates.md",
    ".agents\rules\design-system.md",
    ".agents\rules\security.md",
    ".agents\rules\testing.md",
    ".agents\skills\project-audit",
    ".agents\skills\digital-product-blueprint",
    ".agents\skills\ux-ui-review",
    ".agents\skills\frontend-implementation",
    ".agents\skills\backend-review",
    ".agents\skills\ai-production-engineering",
    ".agents\skills\visual-validation",
    ".agents\skills\release-quality-gate",
    ".github\workflows\onograph-quality-gate.yml",
    "docs\agent-architecture"
)

if ($ConfirmRollback) {
    $DryRun = $false
}

Write-Output "=== ROLLBACK ONOGRAPH AGENT ARCHITECTURE v1.0 ==="
Write-Output "Workspace : $wsRoot"
Write-Output ("Mode      : {0}" -f ($(if ($DryRun) { "SIMULATION (DryRun - aucune suppression)" } else { "EXECUTION REELLE" })))

foreach ($rel in $managedPaths) {
    $full = Join-Path $wsRoot $rel
    if (Test-Path -LiteralPath $full) {
        if ($DryRun) {
            Write-Output "[DRY-RUN] Supprimerait : $rel"
        } else {
            Remove-Item -LiteralPath $full -Recurse -Force
            Write-Output "[REMOVED] $rel"
        }
    } else {
        Write-Output "[ABSENT]  $rel"
    }
}

if (-not $DryRun) {
    foreach ($emptyCandidate in @(".agents\rules", ".agents\skills", ".agents\scripts", ".agents", ".github\workflows", ".github", "docs")) {
        $p = Join-Path $wsRoot $emptyCandidate
        if ((Test-Path -LiteralPath $p) -and ((Get-ChildItem -LiteralPath $p -Force).Count -eq 0)) {
            Remove-Item -LiteralPath $p -Force
            Write-Output "[CLEANED EMPTY DIR] $emptyCandidate"
        }
    }
    Write-Output "Rollback termine. Les dossiers projets (00 a 06) n'ont pas ete touches."
} else {
    Write-Output "`nAucune modification effectuee. Relancez avec -ConfirmRollback pour executer."
}
