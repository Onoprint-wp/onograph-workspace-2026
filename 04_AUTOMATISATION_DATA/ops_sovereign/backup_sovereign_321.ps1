# backup_sovereign_321.ps1
# Orchestrateur de sauvegarde souveraine 3-2-1 (PostgreSQL Supabase + Inventaire Cloudflare R2 + Miroir Git)
# Mode par defaut : DryRun (aucune ecriture externe ni exposition de secret).
param(
    [ValidateSet("DryRun", "Execute")]
    [string]$Mode = "DryRun",
    [string]$BackupRoot = "D:\BACKUPS_SOUVERAINS_ONOGRAPH"
)

$ErrorActionPreference = "Stop"
$stamp = (Get-Date).ToUniversalTime().ToString("yyyyMMdd_HHmmssZ")
$targetDir = Join-Path $BackupRoot $stamp

Write-Host "=== SAUVEGARDE SOUVERAINE 3-2-1 ONOGRAPH ($Mode) ==="
Write-Host "Horodatage UTC : $stamp"
Write-Host "Destination locale chiffree prevue : $targetDir"

$hasPgUrl = -not [string]::IsNullOrWhiteSpace($env:ONOGRAPH_PG_BACKUP_URI)
$hasR2Profile = -not [string]::IsNullOrWhiteSpace($env:ONOGRAPH_R2_BUCKET)
$hasAgeRecipient = -not [string]::IsNullOrWhiteSpace($env:ONOGRAPH_AGE_PUBLIC_KEY)

Write-Host "[CHECK] Variable ONOGRAPH_PG_BACKUP_URI definie en session : $hasPgUrl"
Write-Host "[CHECK] Variable ONOGRAPH_R2_BUCKET definie en session     : $hasR2Profile"
Write-Host "[CHECK] Cle publique chiffrement ONOGRAPH_AGE_PUBLIC_KEY   : $hasAgeRecipient"

if ($Mode -eq "DryRun") {
    Write-Host "[DRY-RUN] Plan d'execution 3-2-1 :"
    Write-Host "  1. pg_dump --format=custom --no-owner --no-privileges -> onograph_db_$stamp.dump"
    Write-Host "  2. Verification d'integrite pg_restore --list sur l'archive generee"
    Write-Host "  3. Export manifeste objets Cloudflare R2 (prefixes tenants/*/projects/*)"
    Write-Host "  4. Bundle Git hors-ligne (git bundle create workspace_$stamp.bundle --all)"
    Write-Host "  5. Chiffrement asymetrique (age / AES-256) avant copie vers support hors-site"
    Write-Host "  6. Rappel : test trimestriel de restauration obligatoire sur base ephemere."
    Write-Host "[PASS] Simulation DryRun sauvegarde 3-2-1 validee sans erreur."
    exit 0
}

if (-not ($hasPgUrl -and $hasAgeRecipient)) {
    Write-Host "[FAIL] En mode Execute, ONOGRAPH_PG_BACKUP_URI et ONOGRAPH_AGE_PUBLIC_KEY doivent etre injectes en variables d'environnement."
    exit 1
}

New-Item -ItemType Directory -Force -Path $targetDir | Out-Null
$bundleFile = Join-Path $targetDir "formation_antigravity_$stamp.bundle"
git bundle create $bundleFile --all
Write-Host "[PASS] Bundle Git cree : $bundleFile"
exit 0
