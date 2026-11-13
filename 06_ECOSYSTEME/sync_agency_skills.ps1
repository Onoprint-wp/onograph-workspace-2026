# =============================================================================
# sync_agency_skills.ps1 - Script Officiel de Synchronisation & Installation
# Synchronise les 16 Skills (13 Modulaires T0->T5 + 3 Skill Masters A-à-Z) de
# 06_ECOSYSTEME/ vers C:\Users\PcGamerCm\.gemini\config\skills\
# et exécute la sonde constitutionnelle T0 (zero_error_gate.js)
# =============================================================================
$ErrorActionPreference = "Stop"

$skills = @(
    'agency-guardrails-zero-error',
    'agency-cadrage-360',
    'agency-tech-radar',
    'agency-design-system',
    'agency-copy-geo-2026',
    'agency-data-devops',
    'web-builder-pro',
    'saas-builder-pro',
    'mobile-builder-pro',
    'web-qa-auditor',
    'saas-qa-auditor',
    'mobile-qa-auditor',
    'agency-livrables-pro',
    'master-web-az',
    'master-saas-az',
    'master-mobile-az'
)

$srcRoot = "d:\BUREAU 2026\FORMATION ANTIGRAVITY\06_ECOSYSTEME"
$dstRoot = Join-Path $HOME ".gemini\config\skills"

if (-not (Test-Path $dstRoot)) {
    New-Item -ItemType Directory -Path $dstRoot -Force | Out-Null
}

# 1. Hygiène Anti-IA : Purge automatique de tout tiret cadratin (U+2014) dans les .md
Get-ChildItem -Path $srcRoot -Recurse -Include *.md | ForEach-Object {
    $content = [System.IO.File]::ReadAllText($_.FullName, [System.Text.Encoding]::UTF8)
    if ($content.Contains([char]0x2014)) {
        $clean = $content.Replace(" $([char]0x2014) ", " - ").Replace([string][char]0x2014, "-")
        [System.IO.File]::WriteAllText($_.FullName, $clean, (New-Object System.Text.UTF8Encoding($false)))
        Write-Host "[CLEAN U+2014] $($_.FullName)" -ForegroundColor Yellow
    }
}

# 2. Vérification syntaxique Node.js de toutes les sondes exécutables (scripts/*.js)
Get-ChildItem -Path $srcRoot -Recurse -Filter *.js | ForEach-Object {
    node --check $_.FullName
    if ($LASTEXITCODE -ne 0) {
        throw "Erreur de syntaxe JS dans $($_.FullName)"
    }
}

# 3. Copie intégrale et installation directe dans .gemini/config/skills/
Write-Host "`n=== SYNCHRONISATION & INSTALLATION GLOBALE DES 16 SKILLS (13 MODULAIRES + 3 MASTERS A-Z) ===" -ForegroundColor Cyan
foreach ($s in $skills) {
    $src = Join-Path $srcRoot $s
    $dst = Join-Path $dstRoot $s

    if (-not (Test-Path $src)) {
        throw "Skill source introuvable : $src"
    }
    if (Test-Path $dst) {
        Remove-Item -Path $dst -Recurse -Force
    }
    Copy-Item -Path $src -Destination $dst -Recurse -Force

    $skillMd = Join-Path $dst "SKILL.md"
    $filesCount = (Get-ChildItem -Path $dst -Recurse -File).Count
    $sizeKo = [math]::Round((Get-Item $skillMd).Length / 1KB, 1)
    Write-Host ("[OK] /{0,-28} | SKILL.md : {1,5} Ko | {2} fichiers -> {3}" -f $s, $sizeKo, $filesCount, $dst) -ForegroundColor Green
}

# 4. Contrôle Constitutionnel Final T0 (zero_error_gate.js)
$gateScript = Join-Path $dstRoot "agency-guardrails-zero-error\scripts\zero_error_gate.js"
node $gateScript $srcRoot
if ($LASTEXITCODE -ne 0) {
    throw "Échec du contrôle constitutionnel T0 (zero_error_gate.js)"
}
Write-Host "=== INSTALLATION DES 16 SKILLS TERMINÉE AVEC SUCCÈS (100% SYNC & ZERO-ERROR GATE OK) ===`n" -ForegroundColor Cyan
