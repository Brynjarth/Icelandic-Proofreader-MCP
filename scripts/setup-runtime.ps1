<#
.SYNOPSIS
    Rebuilds the bundled Python runtime that the .NET host uses for BÍN lookups.

.DESCRIPTION
    Downloads the Python embeddable package and the islenska, cffi and
    typing_extensions wheels, checks each against a pinned SHA-256 hash, and
    unpacks them into bin-mcp\python and bin-mcp\libs. The build copies these
    folders into the publish output (see src\BinMcp.Shared\Morphology.props).
    No Python installation is needed on the machine running this script.
#>
[CmdletBinding()]
param(
    [string]$Root = (Join-Path $PSScriptRoot '..\bin-mcp')
)

$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'

$downloads = @(
    @{ Url = 'https://www.python.org/ftp/python/3.12.10/python-3.12.10-embed-amd64.zip'
       Sha256 = '4ACBED6DD1C744B0376E3B1CF57CE906F9DC9E95E68824584C8099A63025A3C3'; Target = 'python' }
    @{ Url = 'https://files.pythonhosted.org/packages/12/40/ed2e603e0a3ed4f8f298b09d0556660ecd140b3ce4b3d3bdc5e95f1937a7/islenska-1.3.2-cp39-abi3-win_amd64.whl'
       Sha256 = 'ABEBAAF94FCCE9595AF6A32298CB08B59A935DAD57ABB3C0DDF2650CCCA97BCE'; Target = 'libs' }
    @{ Url = 'https://files.pythonhosted.org/packages/d9/79/615cc094e2fb508cade7de88d3b4f6c4ec2bab695c97bce9153dc65aadf5/cffi-2.1.1-cp312-cp312-win_amd64.whl'
       Sha256 = 'F53E442B08449D42821FA4A4FBA000095AF9F62742A500F978A9F557EC44339A'; Target = 'libs' }
    @{ Url = 'https://files.pythonhosted.org/packages/49/d3/b8441a820a491ddfc024b0b0cf0393375b75ea13866d9c66727e54c2fc80/typing_extensions-4.16.0-py3-none-any.whl'
       Sha256 = '481CAA481374E813C1B176ADA14E97F1F67A4539CE9CFEB3F350D78D6370C2E8'; Target = 'libs' }
)

$Root = [IO.Path]::GetFullPath($Root)
$temp = Join-Path ([IO.Path]::GetTempPath()) ("bin-mcp-runtime-" + [guid]::NewGuid())
New-Item -ItemType Directory $temp | Out-Null

try {
    $pythonDir = Join-Path $Root 'python'
    if (Test-Path $pythonDir) { Remove-Item $pythonDir -Recurse -Force }

    foreach ($d in $downloads) {
        $name = [IO.Path]::GetFileName(([uri]$d.Url).AbsolutePath)
        Write-Host "Downloading $name"
        # Expand-Archive in Windows PowerShell only accepts the .zip extension
        $file = Join-Path $temp ($name + '.zip')
        Invoke-WebRequest $d.Url -OutFile $file -UseBasicParsing
        $hash = (Get-FileHash $file -Algorithm SHA256).Hash
        if ($hash -ne $d.Sha256) { throw "SHA-256 mismatch for ${name}: got $hash" }
        Expand-Archive $file (Join-Path $Root $d.Target) -Force
    }

    # Python searches its standard library, its own folder, then ..\libs
    Set-Content (Join-Path $pythonDir 'python312._pth') @('python312.zip', '.', '..\libs') -Encoding Ascii

    $check = & (Join-Path $pythonDir 'python.exe') -B -c "from islenska import Bin; print(Bin().lookup_lemmas_and_cats('rekstri'))"
    if ($LASTEXITCODE -ne 0) { throw 'The runtime check failed.' }
    Write-Host "Runtime ready: $check"
}
finally {
    Remove-Item $temp -Recurse -Force -ErrorAction SilentlyContinue
}
