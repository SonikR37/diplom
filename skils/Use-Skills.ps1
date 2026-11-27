# Dot-source from the project root: . ./skils/Use-Skills.ps1
$skillsRoot = $PSScriptRoot
$runtimeRoot = Join-Path $env:USERPROFILE '.cache\codex-runtimes\codex-primary-runtime\dependencies'
$pythonExe = Join-Path $runtimeRoot 'python\python.exe'
$nodeModules = Join-Path $runtimeRoot 'node\node_modules'
$pandocDir = Join-Path $skillsRoot '_tools\pandoc-3.10'

if (-not (Test-Path -LiteralPath $pythonExe)) { throw "Codex Python not found: $pythonExe" }
if (-not (Test-Path -LiteralPath (Join-Path $pandocDir 'pandoc.exe'))) { throw "Pandoc not found: $pandocDir" }

$env:SKILS_PYTHON = $pythonExe
$env:SKILS_PANDOC = Join-Path $pandocDir 'pandoc.exe'
$env:PYTHONPATH = (Join-Path $skillsRoot '_python') + [IO.Path]::PathSeparator + $env:PYTHONPATH
$env:NODE_PATH = $nodeModules + [IO.Path]::PathSeparator + $env:NODE_PATH
$env:Path = $pandocDir + [IO.Path]::PathSeparator + $env:Path
