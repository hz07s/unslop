# Genera dist/unslop.zip con la carpeta de la skill en la raíz (formato que pide claude.ai).
$ErrorActionPreference = 'Stop'
$raiz = $PSScriptRoot
$dist = Join-Path $raiz 'dist'
New-Item -ItemType Directory -Force $dist | Out-Null
$zip = Join-Path $dist 'unslop.zip'
if (Test-Path $zip) { Remove-Item $zip -Force }

Add-Type -AssemblyName System.IO.Compression, System.IO.Compression.FileSystem
$origen = Join-Path $raiz 'unslop'
$archivo = [System.IO.Compression.ZipFile]::Open($zip, 'Create')
try {
    Get-ChildItem $origen -Recurse -File |
        Where-Object { $_.FullName -notmatch '__pycache__' } |
        ForEach-Object {
            # Rutas con "/" para que el zip funcione igual en cualquier sistema
            $rel = 'unslop/' + $_.FullName.Substring($origen.Length + 1).Replace('\', '/')
            [void][System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($archivo, $_.FullName, $rel)
        }
} finally { $archivo.Dispose() }
Write-Host "Listo: $zip"
