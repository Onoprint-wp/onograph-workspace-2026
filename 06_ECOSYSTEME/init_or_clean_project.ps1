# =============================================================================
# init_or_clean_project.ps1 - Utilitaire Universel d'Initialisation (Nouveau)
# et d'Assainissement Non-Destructif (Ancien Projet) aligné sur T0 -> T5
# =============================================================================
param(
    [string]$ProjectPath = "",
    [string]$ProjectsRootPath = ""
)

$ErrorActionPreference = "Stop"

function Ensure-Dir([string]$path) {
    if (-not (Test-Path -LiteralPath $path)) {
        New-Item -ItemType Directory -Path $path -Force | Out-Null
    }
}

function Ensure-GitignoreRules([string]$projDir) {
    $gitignorePath = Join-Path $projDir ".gitignore"
    $requiredRules = @(
        "# === GUARDRAILS T0 (AUTO-PROTECTION) ===",
        ".env",
        ".env.local",
        ".env.*.local",
        ".env.vercel*",
        ".env.production*",
        "*.db",
        "*.db-journal",
        "_ARCHIVE_DEBUG/",
        "00_BRIEF_ET_INTRANTS/_COFFRE_ACCES_HORS_GIT/"
    )
    if (Test-Path -LiteralPath $gitignorePath) {
        $existing = [System.IO.File]::ReadAllText($gitignorePath, [System.Text.Encoding]::UTF8)
        $toAdd = @()
        foreach ($r in $requiredRules) {
            if (-not $existing.Contains($r)) {
                $toAdd += $r
            }
        }
        if ($toAdd.Count -gt 0) {
            $updated = $existing.TrimEnd() + "`r`n`r`n" + ($toAdd -join "`r`n") + "`r`n"
            [System.IO.File]::WriteAllText($gitignorePath, $updated, (New-Object System.Text.UTF8Encoding($false)))
        }
    } else {
        $baseRules = @("node_modules/", ".next/", "dist/", "build/", ".vercel/", ".expo/") + $requiredRules
        [System.IO.File]::WriteAllText($gitignorePath, ($baseRules -join "`r`n") + "`r`n", (New-Object System.Text.UTF8Encoding($false)))
    }
}

function Initialize-Or-Clean-Project([string]$targetDir) {
    if (-not (Test-Path -LiteralPath $targetDir)) {
        Ensure-Dir $targetDir
    }
    $projName = Split-Path $targetDir -Leaf

    # 1. Création des dossiers standards T0 -> T5
    $teamworkDir = Join-Path $targetDir ".agents\teamwork"
    $briefDir    = Join-Path $targetDir "00_BRIEF_ET_INTRANTS"
    $vaultDir    = Join-Path $briefDir "_COFFRE_ACCES_HORS_GIT"
    $cadrageDir  = Join-Path $targetDir "01_CADRAGE_ET_STACK"
    $livrableDir = Join-Path $targetDir "07_LIVRABLES_CLIENT"
    $archiveDir  = Join-Path $targetDir "_ARCHIVE_DEBUG"

    Ensure-Dir $teamworkDir
    Ensure-Dir $briefDir
    Ensure-Dir $vaultDir
    Ensure-Dir $cadrageDir
    Ensure-Dir $livrableDir

    # 2. Initialisation de LESSONS_LEARNED.md (T0) si absent
    $lessonsPath = Join-Path $teamworkDir "LESSONS_LEARNED.md"
    if (-not (Test-Path -LiteralPath $lessonsPath)) {
        $templateLessons = Join-Path $PSScriptRoot "agency-guardrails-zero-error\resources\template_lessons_learned.md"
        if (Test-Path -LiteralPath $templateLessons) {
            Copy-Item -LiteralPath $templateLessons -Destination $lessonsPath -Force
        }
    }

    # 3. Mise sous coffre des dossiers/fichiers d'identifiants sensibles (Loi 4)
    $sensitiveDirs = @("ACCES VERCEL AUTHENTIFICATION", "Clé de signature App Play Store")
    foreach ($sd in $sensitiveDirs) {
        $sdPath = Join-Path $targetDir $sd
        if (Test-Path -LiteralPath $sdPath) {
            $dest = Join-Path $vaultDir $sd
            if (-not (Test-Path -LiteralPath $dest)) {
                Move-Item -LiteralPath $sdPath -Destination $dest -Force
                Write-Host "  [COFFRE LOI 4] Dossier sensible protégé : $sd" -ForegroundColor Yellow
            }
        }
    }

    $movedBriefs = 0
    $movedDebug  = 0
    $movedVault  = 0

    $rootFiles = Get-ChildItem -LiteralPath $targetDir -File -ErrorAction SilentlyContinue
    foreach ($file in $rootFiles) {
        $fName = $file.Name

        # Fichiers sensibles (mots de passe, identifiants, recovery codes) -> _COFFRE_ACCES_HORS_GIT
        if ($fName -match "(?i)(Identifiants|Compte administrateur|recovery-codes|configurations?\.docx|configuration Flutterwave)") {
            Move-Item -LiteralPath $file.FullName -Destination (Join-Path $vaultDir $fName) -Force
            $movedVault++
            continue
        }

        # Scripts jetables et captures de debug à la racine -> _ARCHIVE_DEBUG
        if ($fName -match "^(scratch_|read_.*\.ps1|test_.*\.(py|cjs|mjs|png|pptx)|test-.*\.cjs|audit_and_cleanup\.|create_superadmin_live\.|find_superadmin\.py|devis_(before|after)_save\.png|notebook_(screenshot|extracted)\.|page_(content|text)\.|screenshot_home\.png|meta_ads_carousel.*\.png|build_log\.txt)" -or $fName.Contains("AppDataLocalTemp")) {
            Ensure-Dir $archiveDir
            Move-Item -LiteralPath $file.FullName -Destination (Join-Path $archiveDir $fName) -Force
            $movedDebug++
            continue
        }

        # Documents bruts Client (.docx, .pptx, notes # *.txt) -> 00_BRIEF_ET_INTRANTS
        if ($file.Extension -match "^\.(docx|pptx)$" -or $fName.StartsWith("# ")) {
            Move-Item -LiteralPath $file.FullName -Destination (Join-Path $briefDir $fName) -Force
            $movedBriefs++
            continue
        }
    }

    # 4. Durcissement .gitignore (Loi 4 & Loi 7)
    Ensure-GitignoreRules $targetDir

    Write-Host ("[OK] {0,-32} | Coffre:{1,2} | Briefs:{2,2} | Debug archivés:{3,2}" -f $projName, $movedVault, $movedBriefs, $movedDebug) -ForegroundColor Green
}

if ($ProjectsRootPath -ne "") {
    if (-not (Test-Path -LiteralPath $ProjectsRootPath)) {
        Write-Error "Dossier racine introuvable : $ProjectsRootPath"
        exit 1
    }
    Write-Host "`n=== ASSAINISSEMENT NON-DESTRUCTIF T0->T5 DES PROJETS SOUS $ProjectsRootPath ===" -ForegroundColor Cyan
    Get-ChildItem -LiteralPath $ProjectsRootPath -Directory | Where-Object {
        -not $_.Name.StartsWith("_") -and -not $_.Name.StartsWith(".")
    } | ForEach-Object {
        Initialize-Or-Clean-Project $_.FullName
    }
    Write-Host "=== ASSAINISSEMENT TERMINE AVEC SUCCES (0 suppression de fichier) ===`n" -ForegroundColor Cyan
} elseif ($ProjectPath -ne "") {
    Initialize-Or-Clean-Project $ProjectPath
} else {
    Write-Host "Usage :" -ForegroundColor Yellow
    Write-Host '  Projet unique [X]        : pwsh -NoProfile -File "06_ECOSYSTEME/init_or_clean_project.ps1" -ProjectPath "<chemin_du_projet_x>"'
    Write-Host '  Lot de sous-projets      : pwsh -NoProfile -File "06_ECOSYSTEME/init_or_clean_project.ps1" -ProjectsRootPath "<dossier_parent>"'
}
