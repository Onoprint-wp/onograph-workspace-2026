param(
    [Parameter(Mandatory = $false)]
    [string]$TargetPath = (Get-Location).Path
)

$ErrorActionPreference = "Continue"

if (-not (Test-Path -LiteralPath $TargetPath)) {
    Write-Error "Chemin introuvable : $TargetPath"
    exit 1
}

$resolved = (Resolve-Path -LiteralPath $TargetPath).Path
Write-Output "=== AUDIT NON DESTRUCTIF : $resolved ==="

# 1. Verification Git
$isGit = git -C $resolved rev-parse --is-inside-work-tree 2>$null
if ($LASTEXITCODE -eq 0 -and $isGit -eq "true") {
    $branch = git -C $resolved branch --show-current 2>$null
    $dirty = (git -C $resolved status --porcelain 2>$null | Measure-Object).Count
    Write-Output "Git          : ACTIF (branche: $branch, fichiers modifies/non suivis: $dirty)"
} else {
    Write-Output "Git          : NON INITIALISE sur ce dossier"
}

# 2. Inventaire des fichiers (hors node_modules, .git, .next, dist, build)
$excluded = '\\(node_modules|\.git|\.next|dist|build|\.venv|__pycache__)(\\|$)'
$files = Get-ChildItem -LiteralPath $resolved -Recurse -File -Force -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -notmatch $excluded }

Write-Output ("Fichiers     : {0} (hors dossiers de build/dependances)" -f $files.Count)

$byExt = $files | Group-Object Extension | Sort-Object Count -Descending | Select-Object -First 10 |
    ForEach-Object { "{0}:{1}" -f ($(if ($_.Name) { $_.Name } else { "(sans_ext)" }), $_.Count) }
Write-Output ("Extensions   : {0}" -f ($byExt -join ", "))

# 3. Manifestes detectes
$manifests = @("package.json", "tsconfig.json", "prisma/schema.prisma", "pyproject.toml", "requirements.txt", "app.json", "eas.json", "AGENTS.md", ".gitignore")
$foundManifests = @()
foreach ($m in $manifests) {
    if (Test-Path -LiteralPath (Join-Path $resolved $m)) {
        $foundManifests += $m
    }
}
Write-Output ("Manifestes   : {0}" -f ($(if ($foundManifests.Count -gt 0) { $foundManifests -join ", " } else { "aucun manifeste standard a la racine" })))

# 4. Controle rapide de fichiers sensibles potentiellement presents (noms uniquement, jamais le contenu)
$envFiles = $files | Where-Object { $_.Name -match '^\.env' -and $_.Name -ne '.env.example' }
Write-Output ("Fichiers .env: {0} detecte(s) (contenu non lu par securite)" -f $envFiles.Count)
exit 0
