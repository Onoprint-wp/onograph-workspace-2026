# =============================================================================
# init_or_clean_project.ps1 - Utilitaire Universel d'Initialisation (Nouveau)
# et d'Assainissement Non-Destructif (Ancien Projet) aligné sur T0 -> T5
# =============================================================================
param(
    [string]$ProjectPath = "",
    [switch]$CleanAllProjetsEncours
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
        $templateLessons = "d:\BUREAU 2026\FORMATION ANTIGRAVITY\06_ECOSYSTEME\agency-guardrails-zero-error\resources\template_lessons_learned.md"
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

if ($CleanAllProjetsEncours) {
    $encoursRoot = "D:\BUREAU 2026\PROJETS ENCOURS"
    Write-Host "`n=== 1. NETTOYAGE DE LA RACINE DE PROJETS ENCOURS ===" -ForegroundColor Cyan

    # Suppression des 2 dossiers strictement vides
    foreach ($emptyDir in @("BINAC", "Nouveau dossier")) {
        $ep = Join-Path $encoursRoot $emptyDir
        if ((Test-Path -LiteralPath $ep) -and ((Get-ChildItem -LiteralPath $ep -Force).Count -eq 0)) {
            Remove-Item -LiteralPath $ep -Force
            Write-Host "  [SUPPRIMÉ - DOSSIER VIDE] $emptyDir" -ForegroundColor Yellow
        }
    }

    # Fusion de "Nouveau dossier (2)" dans TONTINE ZEN\00_BRIEF_ET_INTRANTS
    $nd2 = Join-Path $encoursRoot "Nouveau dossier (2)"
    $tzBrief = Join-Path $encoursRoot "TONTINE ZEN\00_BRIEF_ET_INTRANTS"
    if (Test-Path -LiteralPath $nd2) {
        Ensure-Dir $tzBrief
        Get-ChildItem -LiteralPath $nd2 -File | ForEach-Object {
            Move-Item -LiteralPath $_.FullName -Destination (Join-Path $tzBrief $_.Name) -Force
        }
        if ((Get-ChildItem -LiteralPath $nd2 -Force).Count -eq 0) {
            Remove-Item -LiteralPath $nd2 -Force
            Write-Host "  [FUSIONNÉ] 'Nouveau dossier (2)' -> TONTINE ZEN\00_BRIEF_ET_INTRANTS" -ForegroundColor Yellow
        }
    }

    # Rangement des fichiers comptables/admin orphelins de la racine de PROJETS ENCOURS
    $adminDir = Join-Path $encoursRoot "_ADMIN_ET_COMPTABILITE_2026"
    Ensure-Dir $adminDir
    Get-ChildItem -LiteralPath $encoursRoot -File | Where-Object { $_.Name -ne "00_INDEX_PROJETS_ET_SKILLS.md" } | ForEach-Object {
        Move-Item -LiteralPath $_.FullName -Destination (Join-Path $adminDir $_.Name) -Force
        Write-Host "  [RANGÉ ADMIN] $($_.Name) -> _ADMIN_ET_COMPTABILITE_2026\" -ForegroundColor Yellow
    }

    Write-Host "`n=== 2. ASSAINISSEMENT INTERNE T0->T5 DES PROJETS PRIORITAIRES ===" -ForegroundColor Cyan
    $priorityProjects = @(
        "AUTHENTICV",
        "BIZFLOW TEST",
        "ECO-PARK",
        "expomobile",
        "hotspot-web",
        "KIOSQUE",
        "MBOLO",
        "MON WORKFLOW 2026",
        "onographcrm",
        "ONOPRINT-COMPTABILITÉ_files",
        "open-tacos",
        "PHASE",
        "PROJET SANKOFA",
        "TONTINE ZEN",
        "ULRICH-TECH"
    )
    foreach ($p in $priorityProjects) {
        $pPath = Join-Path $encoursRoot $p
        if (Test-Path -LiteralPath $pPath) {
            Initialize-Or-Clean-Project $pPath
        }
    }
    Write-Host "=== ASSAINISSEMENT TERMINÉ AVEC SUCCÈS ===`n" -ForegroundColor Cyan
} elseif ($ProjectPath -ne "") {
    Initialize-Or-Clean-Project $ProjectPath
} else {
    Write-Host "Usage :" -ForegroundColor Yellow
    Write-Host '  Nouveau ou Ancien Projet : & "...\init_or_clean_project.ps1" -ProjectPath "D:\...\MonProjet"'
    Write-Host '  Tous les Projets Encours : & "...\init_or_clean_project.ps1" -CleanAllProjetsEncours'
}
