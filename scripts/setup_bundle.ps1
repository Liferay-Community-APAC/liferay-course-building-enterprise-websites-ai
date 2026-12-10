#
# Option B (workbook Setup S.2) on Windows: prepares the Liferay DXP Tomcat bundle in bundles\
# for its first start. It doesn't start Liferay: you do that, with `blade server start --tail`.
#
#   powershell -ExecutionPolicy Bypass -File scripts\setup_bundle.ps1                PostgreSQL (the default)
#   powershell -ExecutionPolicy Bypass -File scripts\setup_bundle.ps1 -Hypersonic    Hypersonic, the last resort
#
# The same three steps as scripts/setup_bundle.sh: blade server init, remove the bundle's
# sample data (bundles\data, bundles\osgi\state), and with -Hypersonic copy
# configs\hypersonic\portal-setup-wizard.properties into bundles\. It runs only when bundles\
# has no Tomcat bundle yet, and never touches one that exists.
#

param(
	[switch]$Hypersonic
)

$ErrorActionPreference = "Stop"

Set-Location (Join-Path $PSScriptRoot "..")

if (Test-Path "bundles\tomcat*") {
	Write-Host "Stopped: bundles\ already has a Tomcat bundle, so nothing was changed."
	Write-Host "If Liferay has never started from it, delete bundles\ and run this again."
	Write-Host "If it has, keep it: start it with blade server start --tail."

	exit 1
}

if (-not (Test-Path "configs\local\deploy\*.xml")) {
	Write-Host "Stopped: no activation key (.xml) in configs\local\deploy\. Copy it there first:"
	Write-Host "blade server init copies it into the bundle."

	exit 1
}

if (-not (Get-Command blade -ErrorAction SilentlyContinue)) {
	Write-Host "Stopped: blade isn't on your PATH. See the workbook, Setup S.2, if Blade is blocked."

	exit 1
}

Write-Host "Unpacking the bundle with blade server init (a few minutes)..."

& blade server init

if ($LASTEXITCODE -ne 0 -or -not (Test-Path "bundles\tomcat*")) {
	Write-Host "Stopped: blade server init didn't create bundles\tomcat. Read its output above."

	exit 1
}

Write-Host "Removing the bundle's sample data (bundles\data, bundles\osgi\state)..."

foreach ($path in "bundles\data", "bundles\osgi\state") {
	if (Test-Path $path) {
		Remove-Item -Recurse -Force $path
	}
}

if ($Hypersonic) {
	Copy-Item "configs\hypersonic\portal-setup-wizard.properties" "bundles\"

	Write-Host "Database: Hypersonic (bundles\portal-setup-wizard.properties)."
}
else {
	Write-Host "Database: PostgreSQL at localhost:5432 (configs\local\portal-ext.properties)."
}

Write-Host "Done. Start Liferay yourself with: blade server start --tail"
