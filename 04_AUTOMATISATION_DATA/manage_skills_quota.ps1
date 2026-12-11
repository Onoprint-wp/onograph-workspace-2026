param(
    [ValidateSet("DryRun", "Apply", "Restore")]
    [string]$Mode = "DryRun"
)

$ErrorActionPreference = "Stop"
$ActiveDir = Join-Path $HOME ".gemini\config\skills"
$ReserveDir = Join-Path $HOME ".gemini\skills_reserve_offline"

# Socle souverain a conserver actif en permanence au niveau global (~35 skills cles)
$KeepList = @(
    "onograph-brand-and-rules",
    "onograph-ecosystem-ops",
    "onograph-rbac-and-workflows",
    "onograph-client-portal-and-pdf",
    "onograph-snapshot-guard",
    "onosky-architecture-and-workflows",
    "onosky-brand-and-rules",
    "dohone-context",
    "dohone-design-system",
    "dohone-roadmap",
    "dohone-tech-support",
    "frontend-design",
    "design-md",
    "design-spells",
    "stitch-loop",
    "stitch-ui-design",
    "remotion",
    "remotion-best-practices",
    "notebooklm",
    "pdf-official",
    "docx-official",
    "pptx-official",
    "xlsx-official",
    "avoid-ai-writing",
    "senior-architect",
    "security-auditor",
    "systematic-debugging",
    "tdd-workflow",
    "run-workflow",
    "skill-creator",
    "skill-writer",
    "n8n-workflow-patterns",
    "n8n-validation-expert",
    "supabase-postgres-best-practices",
    "vercel-deployment",
    "windows-shell-reliability",
    "powershell-windows"
)

if (-not (Test-Path -LiteralPath $ActiveDir)) {
    Write-Output "[WARN] Dossier actif introuvable : $ActiveDir"
    exit 0
}

if ($Mode -eq "Restore") {
    if (-not (Test-Path -LiteralPath $ReserveDir)) {
        Write-Output "[INFO] Aucune reserve hors-ligne a restaurer ($ReserveDir absent)."
        exit 0
    }
    $toRestore = Get-ChildItem -LiteralPath $ReserveDir -Directory
    foreach ($d in $toRestore) {
        Move-Item -LiteralPath $d.FullName -Destination (Join-Path $ActiveDir $d.Name) -Force
    }
    Write-Output "[PASS] Restauration terminee : $($toRestore.Count) skill(s) remis dans $ActiveDir."
    exit 0
}

$allSkills = Get-ChildItem -LiteralPath $ActiveDir -Directory
$keepFound = @()
$moveCandidates = @()

foreach ($s in $allSkills) {
    if ($KeepList -contains $s.Name -or $s.Name -like "onograph-*") {
        $keepFound += $s.Name
    } else {
        $moveCandidates += $s
    }
}

Write-Output "=== AUDIT QUOTA SKILLS GLOBAUX ($Mode) ==="
Write-Output "Total actuel dans config/skills : $($allSkills.Count)"
Write-Output "Conserves actifs (socle souverain) : $($keepFound.Count)"
Write-Output "Candidats a la reserve hors-ligne : $($moveCandidates.Count)"

if ($Mode -eq "Apply") {
    if (-not (Test-Path -LiteralPath $ReserveDir)) {
        New-Item -ItemType Directory -Path $ReserveDir -Force | Out-Null
    }
    foreach ($m in $moveCandidates) {
        Move-Item -LiteralPath $m.FullName -Destination (Join-Path $ReserveDir $m.Name) -Force
    }
    Write-Output "[PASS] Deplacement effectue vers $ReserveDir. Contexte global assaini (0 troncature)."
} else {
    Write-Output "[PASS] Simulation DryRun terminee (aucun fichier deplace ; utiliser -Mode Apply sur validation)."
}
