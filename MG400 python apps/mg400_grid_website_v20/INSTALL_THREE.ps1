$ErrorActionPreference = 'Stop'
$root = Join-Path $PSScriptRoot 'static\vendor\three'
New-Item -ItemType Directory -Force $root | Out-Null
$base = 'https://raw.githubusercontent.com/mrdoob/three.js/r180/'
$files = @{'three.module.js'='build/three.module.js'; 'three.core.js'='build/three.core.js'; 'LICENSE'='LICENSE'}
foreach ($name in $files.Keys) {
  $temp = Join-Path $root ($name + '.download')
  Invoke-WebRequest -UseBasicParsing -Uri ($base + $files[$name]) -OutFile $temp
  if ((Get-Item $temp).Length -lt 1000) { throw "Invalid download: $name" }
}
if (-not (Select-String -Quiet -SimpleMatch "const REVISION = '180'" (Join-Path $root 'three.core.js.download'))) { throw 'Unexpected Three.js version' }
foreach ($name in $files.Keys) { Move-Item -Force (Join-Path $root ($name + '.download')) (Join-Path $root $name) }
Write-Host 'Three.js r180 installed locally. Refresh MG400 Studio with Ctrl+F5.'
