# Robot de Tri et Inventaire Automatique
$sourceDir = "04_AUTOMATISATION_DATA\boite_de_reception_vrac"
$outputBase = "04_AUTOMATISATION_DATA\archives_organisees"
$reportFile = "04_AUTOMATISATION_DATA\RAPPORT_INVENTAIRE_AUTOMATIQUE.csv"

Write-Host "[ROBOT] Demarrage de l'analyse automatique..."

if (-not (Test-Path $sourceDir)) {
    Write-Host "Erreur : Dossier source introuvable !"
    exit
}

$categories = @("FACTURES_ET_RECUS", "PHOTOS_PANNES", "CONTRATS_ET_DEVIS", "AUTRES")

foreach ($cat in $categories) {
    $targetPath = Join-Path $outputBase $cat
    if (-not (Test-Path $targetPath)) {
        New-Item -ItemType Directory -Path $targetPath -Force | Out-Null
    }
}

$files = Get-ChildItem -Path $sourceDir -File
$report = @()
$dateToday = Get-Date -Format "yyyy-MM-dd"

foreach ($file in $files) {
    $cat = "AUTRES"
    
    if ($file.Extension -in @(".jpg", ".png", ".jpeg") -or $file.Name -match "photo|panne|capture") {
        $cat = "PHOTOS_PANNES"
    } elseif ($file.Extension -eq ".pdf" -or $file.Name -match "facture|recu") {
        $cat = "FACTURES_ET_RECUS"
    } elseif ($file.Extension -in @(".docx", ".doc") -or $file.Name -match "contrat|devis") {
        $cat = "CONTRATS_ET_DEVIS"
    }

    $targetFolder = Join-Path $outputBase $cat
    $newName = "${dateToday}_$($file.Name)"
    $destinationPath = Join-Path $targetFolder $newName

    Move-Item -Path $file.FullName -Destination $destinationPath -Force

    $report += [PSCustomObject]@{
        DateTraitement     = (Get-Date -Format "yyyy-MM-dd HH:mm:ss")
        NomOriginal        = $file.Name
        NouveauNom         = $newName
        CategorieClassement = $cat
        TailleOctets       = $file.Length
    }
}

$report | Export-Csv -Path $reportFile -NoTypeInformation -Encoding UTF8

Write-Host "[ROBOT] Succes : Fichiers traites = $($report.Count)"
Write-Host "[ROBOT] Rapport genere : $reportFile"
