# Create quickcredit-microservices on GitHub and push (GitHub CLI / Option B).
# Run from repo root:  .\scripts\publish-with-gh.ps1
# Requires: gh — https://cli.github.com/ or portable: $env:TEMP\gh_cli\bin\gh.exe
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

$gh = $null
if (Get-Command gh -ErrorAction SilentlyContinue) {
    $gh = "gh"
}
elseif (Test-Path "$env:TEMP\gh_cli\bin\gh.exe") {
    $gh = "$env:TEMP\gh_cli\bin\gh.exe"
}
else {
    Write-Error "GitHub CLI (gh) not found. Install from https://cli.github.com/ or extract gh to $env:TEMP\gh_cli\bin\"
}

$ErrorActionPreference = "Continue"
& $gh auth status 2>&1 | Out-Null
$authExit = $LASTEXITCODE
$ErrorActionPreference = "Stop"
if ($authExit -ne 0) {
    Write-Host "Not logged in. Starting device login (browser)..."
    & $gh auth login --hostname github.com --git-protocol https --web
}

# Let gh set origin during create (avoids conflicts with a preconfigured remote)
git remote remove origin 2>$null

& $gh repo create quickcredit-microservices --public --source=. --remote=origin --push --description "QuickCredit microservices"
$createExit = $LASTEXITCODE

if ($createExit -ne 0) {
    Write-Host "repo create failed (e.g. repo already exists). Using origin URL and pushing..."
    git remote add origin https://github.com/phanindra522/quickcredit-microservices.git
    git push -u origin main
}

Write-Host "Done. Remote:"; git remote -v
