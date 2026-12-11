<#
.SYNOPSIS
    Deploie l'architecture ONOGRAPH Agent Architecture v1.0 vers n'importe quel workspace cible.
.DESCRIPTION
    Copie de maniere non destructive AGENTS.md, .agents/ (rules, skills, hooks, scripts),
    docs/agent-architecture/ et fusionne les regles de protection .gitignore dans un
    dossier projet existant ou nouveau, sans jamais ecraser de fichier metier existant.
    Par defaut, s'execute en mode simulation (-DryRun).
.EXAMPLE
    pwsh -NoProfile -File "docs/agent-architecture/install-onograph-architecture.ps1" -TargetWorkspace "D:\MES_WORKSPACES\MON_PROJET_X" -DryRun
    pwsh -NoProfile -File "docs/agent-architecture/install-onograph-architecture.ps1" -TargetWorkspace "D:\MES_WORKSPACES\MON_PROJET_X" -Apply
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$TargetWorkspace,
    [switch]$DryRun = $true,
    [switch]$Apply = $false,
    [switch]$ForceOverwriteConfig = $false,
    [switch]$InitGitIfMissing = $false
)

$ErrorActionPreference = "Stop"
$sourceRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)

if ($Apply) {
    $DryRun = $false
}

Write-Output "=== INSTALLATEUR ONOGRAPH AGENT ARCHITECTURE v1.0 ==="
Write-Output "Source : $sourceRoot"
Write-Output "Cible  : $TargetWorkspace"
Write-Output ("Mode   : {0}" -f ($(if ($DryRun) { "SIMULATION (-DryRun, aucune ecriture)" } else { "DEPLOIEMENT REEL (-Apply)" })))

if (-not $DryRun -and -not (Test-Path -LiteralPath $TargetWorkspace)) {
    New-Item -ItemType Directory -Path $TargetWorkspace -Force | Out-Null
    Write-Output "[CREATED DIR] $TargetWorkspace"
}

$filesToDeploy = @(
    "AGENTS.md",
    ".agents\package.json",
    ".agents\hooks.json",
    ".agents\scripts\pre_tool_guard.js",
    ".agents\rules\architecture.md",
    ".agents\rules\code-quality.md",
    ".agents\rules\collaboration.md",
    ".agents\rules\omnicanal-and-stage-gates.md",
    ".agents\rules\design-system.md",
    ".agents\rules\security.md",
    ".agents\rules\testing.md",
    ".agents\skills\project-audit\SKILL.md",
    ".agents\skills\project-audit\scripts\audit_workspace.ps1",
    ".agents\skills\digital-product-blueprint\SKILL.md",
    ".agents\skills\digital-product-blueprint\README.md",
    ".agents\skills\digital-product-blueprint\agents\openai.yaml",
    ".agents\skills\digital-product-blueprint\assets\diagnostic.example.json",
    ".agents\skills\digital-product-blueprint\references\diagnostic.md",
    ".agents\skills\digital-product-blueprint\references\engineering-trust.md",
    ".agents\skills\digital-product-blueprint\references\examples.md",
    ".agents\skills\digital-product-blueprint\references\experience.md",
    ".agents\skills\digital-product-blueprint\references\gates.md",
    ".agents\skills\digital-product-blueprint\references\relational-model.md",
    ".agents\skills\digital-product-blueprint\references\profiles\A-vitrine.md",
    ".agents\skills\digital-product-blueprint\references\profiles\B-transaction.md",
    ".agents\skills\digital-product-blueprint\references\profiles\C-saas.md",
    ".agents\skills\digital-product-blueprint\references\profiles\D-offline.md",
    ".agents\skills\digital-product-blueprint\references\profiles\E-automation.md",
    ".agents\skills\digital-product-blueprint\scripts\assess.py",
    ".agents\skills\digital-product-blueprint\scripts\check_blueprint.py",
    ".agents\skills\digital-product-blueprint\scripts\scaffold.py",
    ".agents\skills\digital-product-blueprint\templates\adr.md",
    ".agents\skills\digital-product-blueprint\templates\agent-task.md",
    ".agents\skills\digital-product-blueprint\templates\brief.md",
    ".agents\skills\digital-product-blueprint\templates\data-contract.md",
    ".agents\skills\digital-product-blueprint\templates\diagnostic.md",
    ".agents\skills\digital-product-blueprint\templates\gate-report.md",
    ".agents\skills\digital-product-blueprint\templates\relational-blueprint.md",
    ".agents\skills\digital-product-blueprint\tests\test_tools.py",
    ".agents\skills\ux-ui-review\SKILL.md",
    ".agents\skills\ux-ui-review\resources\template_glossaire_editorial.json",
    ".agents\skills\frontend-implementation\SKILL.md",
    ".agents\skills\backend-review\SKILL.md",
    ".agents\skills\ai-production-engineering\SKILL.md",
    ".agents\skills\ai-production-engineering\resources\template_golden_evals.json",
    ".agents\skills\ai-production-engineering\resources\template_token_policy.json",
    ".agents\skills\ai-production-engineering\scripts\verify_ai_engineering_probe.js",
    ".agents\skills\visual-validation\SKILL.md",
    ".agents\skills\release-quality-gate\SKILL.md",
    ".agents\skills\release-quality-gate\resources\template_production_readiness.md",
    ".agents\skills\release-quality-gate\resources\template_github_ci_quality_gate.yml",
    ".agents\skills\release-quality-gate\scripts\validate_architecture.js",
    ".agents\skills\release-quality-gate\scripts\verify_editorial_probe.js",
    ".agents\skills\release-quality-gate\scripts\verify_production_gate_probe.js",
    ".github\workflows\onograph-quality-gate.yml",
    "docs\agent-architecture\overview.md",
    "docs\agent-architecture\agent-responsibilities.md",
    "docs\agent-architecture\delegation-protocol.md",
    "docs\agent-architecture\quality-gates.md",
    "docs\agent-architecture\operations-guide.md",
    "docs\agent-architecture\MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md",
    "docs\agent-architecture\MODE_EMPLOI_MODEL_TO_REAL_PRODUCT.md",
    "docs\agent-architecture\DECISIONS.md",
    "docs\agent-architecture\LEGACY_MIGRATION_MAP.md",
    "docs\agent-architecture\visuel-onograph-architecture-v1.png",
    "docs\agent-architecture\visuel-onograph-architecture-v1.html",
    "docs\agent-architecture\visuel-sop-model-to-real-product.png",
    "docs\agent-architecture\visuel-sop-model-to-real-product.html",
    "docs\agent-architecture\visuel-mode-emploi-model-to-real-product.png",
    "docs\agent-architecture\visuel-mode-emploi-model-to-real-product.html",
    "docs\agent-architecture\run-periodic-audit.ps1",
    "docs\agent-architecture\install-onograph-architecture.ps1",
    "docs\agent-architecture\rollback-architecture.ps1"
)

foreach ($rel in $filesToDeploy) {
    $srcFile = Join-Path $sourceRoot $rel
    $dstFile = Join-Path $TargetWorkspace $rel

    if (-not (Test-Path -LiteralPath $srcFile)) {
        Write-Warning "Fichier source manquant : $rel"
        continue
    }

    $exists = Test-Path -LiteralPath $dstFile
    if ($exists -and -not $ForceOverwriteConfig) {
        Write-Output "[SKIP - DEJA PRESENT] $rel"
        continue
    }

    if ($DryRun) {
        Write-Output ("[DRY-RUN] Copierait : {0}" -f $rel)
    } else {
        $parent = Split-Path -Parent $dstFile
        if (-not (Test-Path -LiteralPath $parent)) {
            New-Item -ItemType Directory -Path $parent -Force | Out-Null
        }
        Copy-Item -LiteralPath $srcFile -Destination $dstFile -Force
        Write-Output ("[INSTALLED] {0}" -f $rel)
    }
}

# Generation d'un .agents/skills.json adapte au workspace cible (pointant vers les skills partages ONOGRAPH)
$dstSkillsJson = Join-Path $TargetWorkspace ".agents\skills.json"
if (-not (Test-Path -LiteralPath $dstSkillsJson) -or $ForceOverwriteConfig) {
    $entriesList = @()
    $localEco = Join-Path $TargetWorkspace "06_ECOSYSTEME"
    $sourceEco = Join-Path $sourceRoot "06_ECOSYSTEME"
    if (Test-Path -LiteralPath $localEco) {
        $entriesList += @{ path = "06_ECOSYSTEME" }
    } elseif (Test-Path -LiteralPath $sourceEco) {
        $entriesList += @{ path = $sourceEco.Replace('\', '/') }
    }
    $entriesList += @{
        path = "~/.gemini/config/skills"
        include_only = @(
            "onograph-brand-and-rules",
            "onograph-client-portal-and-pdf",
            "onograph-rbac-and-workflows",
            "onograph-snapshot-guard"
        )
    }
    $skillsJsonObj = @{
        entries = $entriesList
    }
    if ($DryRun) {
        Write-Output "[DRY-RUN] Genererait : .agents\skills.json (lie a 06_ECOSYSTEME et aux 4 skills onograph-*)"
    } else {
        $jsonDir = Split-Path -Parent $dstSkillsJson
        if (-not (Test-Path -LiteralPath $jsonDir)) {
            New-Item -ItemType Directory -Path $jsonDir -Force | Out-Null
        }
        $jsonText = $skillsJsonObj | ConvertTo-Json -Depth 4
        [System.IO.File]::WriteAllText($dstSkillsJson, $jsonText + "`n", (New-Object System.Text.UTF8Encoding($false)))
        Write-Output "[INSTALLED] .agents\skills.json"
    }
}

# Durcissement additif du .gitignore cible
$dstGitignore = Join-Path $TargetWorkspace ".gitignore"
$guardLines = @(
    "# === ONOGRAPH SECURITY GUARDRAILS ===",
    ".env",
    ".env.*",
    "!.env.example",
    "*.pem",
    "*.key",
    "*.db",
    "*.db-journal",
    "**/_COFFRE_ACCES_HORS_GIT/",
    "**/_LEGACY_READONLY/",
    "**/_ARCHIVE_DEBUG/",
    ".backup_*/"
)
if ($DryRun) {
    Write-Output "[DRY-RUN] Verifierait/completerait : .gitignore"
} else {
    if (Test-Path -LiteralPath $dstGitignore) {
        $cur = [System.IO.File]::ReadAllText($dstGitignore, [System.Text.Encoding]::UTF8)
        $missing = $guardLines | Where-Object { -not $cur.Contains($_) }
        if ($missing.Count -gt 0) {
            $merged = $cur.TrimEnd() + "`r`n`r`n" + ($missing -join "`r`n") + "`r`n"
            [System.IO.File]::WriteAllText($dstGitignore, $merged, (New-Object System.Text.UTF8Encoding($false)))
            Write-Output "[UPDATED] .gitignore (regles de protection ajoutees sans ecrasement)"
        }
    } else {
        $base = @("node_modules/", ".next/", "dist/", "build/", ".vercel/", ".expo/") + $guardLines
        [System.IO.File]::WriteAllText($dstGitignore, ($base -join "`r`n") + "`r`n", (New-Object System.Text.UTF8Encoding($false)))
        Write-Output "[INSTALLED] .gitignore"
    }
}

# Initialisation Git optionnelle si demandee
if ($InitGitIfMissing) {
    $hasGit = Test-Path -LiteralPath (Join-Path $TargetWorkspace ".git")
    if (-not $hasGit) {
        if ($DryRun) {
            Write-Output "[DRY-RUN] Executerait : git init -b main"
        } else {
            git -C $TargetWorkspace init -b main | Out-Null
            Write-Output "[GIT INIT] Depot Git initialise sur main"
            Write-Output "[IMPORTANT] Si ce dossier etait deja ouvert dans Antigravity, reouvrez le workspace (Reload Window) et effectuez un premier commit avant d'utiliser workspace: 'share' ou 'branch'."
        }
    }
}

if ($DryRun) {
    Write-Output "`nSimulation terminee. Relancez avec -Apply pour installer effectivement."
} else {
    Write-Output "`nInstallation ONOGRAPH Agent Architecture v1.0 terminee avec succes."
}
