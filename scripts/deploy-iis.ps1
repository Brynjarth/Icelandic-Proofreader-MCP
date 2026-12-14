<#
.SYNOPSIS
    Publishes BinMcp.Iis and copies it to the IIS site folder.

.DESCRIPTION
    Builds the runtime first if it is missing, publishes the IIS project, takes
    the site offline with app_offline.htm while files are copied, and brings it
    back. Run from an elevated PowerShell on the IIS server.
#>
[CmdletBinding()]
param(
    [string]$Target = 'C:\inetpub\webs\mcp'
)

$ErrorActionPreference = 'Stop'
$repo = Split-Path $PSScriptRoot -Parent

if (-not (Test-Path (Join-Path $repo 'bin-mcp\python\python.exe'))) {
    & (Join-Path $PSScriptRoot 'setup-runtime.ps1')
}

dotnet publish (Join-Path $repo 'src\BinMcp.Iis\BinMcp.Iis.csproj') -c Release -p:RestoreSources=https://api.nuget.org/v3/index.json
if ($LASTEXITCODE -ne 0) { throw 'dotnet publish failed.' }
$publish = Join-Path $repo 'src\BinMcp.Iis\bin\Release\net10.0\win-x64\publish'

New-Item -ItemType Directory $Target -Force | Out-Null
$offline = Join-Path $Target 'app_offline.htm'
Set-Content $offline '<p>Updating, back in a moment.</p>' -Encoding UTF8
try {
    # Give IIS a moment to shut the app down and release its files
    Start-Sleep -Seconds 2
    robocopy $publish $Target /MIR /XF app_offline.htm /XD logs /NFL /NDL /NJH /NP | Out-Host
    if ($LASTEXITCODE -ge 8) { throw "robocopy failed with exit code $LASTEXITCODE." }
}
finally {
    Remove-Item $offline -ErrorAction SilentlyContinue
}
Write-Host "Deployed to $Target"
# robocopy exit codes 1-7 mean success; don't pass them on to the caller
exit 0
