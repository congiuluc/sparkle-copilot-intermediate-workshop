<#
.SYNOPSIS
  Verifica che sia disponibile Python >= 3.11 ed esegue i test Python (src\python\tests).

.DESCRIPTION
  Cerca Python in .venv, python, python3 e "py -3".
  Se pytest non è installato usa il runner di riserva scripts\mini_pytest.py.
  Tutti gli argomenti vengono passati a pytest (default: -q); i percorsi sono relativi a src\python.

.EXAMPLE
  .\scripts\check.ps1
  .\scripts\check.ps1 -q tests/test_smoke.py
#>

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$PytestArgs = @($args)
$Root = Split-Path -Parent $PSScriptRoot
$Project = Join-Path (Join-Path $Root 'src') 'python'
Set-Location $Project

function Invoke-Python {
    param(
        [hashtable]$Py,
        [string[]]$Arguments,
        [switch]$Capture
    )
    $all = @($Py.Args) + @($Arguments)
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        if ($Capture) {
            $out = & $Py.Exe @all 2>$null
        }
        else {
            & $Py.Exe @all | Out-Host
            $out = $null
        }
        return [pscustomobject]@{ Code = $LASTEXITCODE; Output = $out }
    }
    finally {
        $ErrorActionPreference = $previous
    }
}

$candidates = @(
    @{ Exe = (Join-Path $Root '.venv\Scripts\python.exe'); Args = @() },
    @{ Exe = (Join-Path $Root '.venv/bin/python'); Args = @() },
    @{ Exe = (Join-Path $Project '.venv\Scripts\python.exe'); Args = @() },
    @{ Exe = (Join-Path $Project '.venv/bin/python'); Args = @() },
    @{ Exe = 'python'; Args = @() },
    @{ Exe = 'python3'; Args = @() },
    @{ Exe = 'py'; Args = @('-3') }
)

$py = $null
$found = @()
foreach ($candidate in $candidates) {
    if (-not (Get-Command $candidate.Exe -ErrorAction SilentlyContinue)) { continue }
    $ver = Invoke-Python -Py $candidate -Arguments @('-c', "import sys; print('%d.%d.%d' % sys.version_info[:3])") -Capture
    if ($ver.Code -ne 0 -or -not $ver.Output) { continue }
    $found += "$($candidate.Exe)=$($ver.Output)"
    $ok = Invoke-Python -Py $candidate -Arguments @('-c', 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)') -Capture
    if ($ok.Code -eq 0) {
        $py = $candidate
        $pyVersion = $ver.Output
        break
    }
}

if (-not $py) {
    $list = if ($found.Count -gt 0) { $found -join ', ' } else { 'nessuno' }
    Write-Host "ERRORE: serve Python 3.11 o superiore (trovato: $list)." -ForegroundColor Red
    Write-Host "Vedi docs\materiali\faq.md, voce 'Python non trovato o versione troppo vecchia'."
    exit 1
}
Write-Host "OK: Python $pyVersion ($($py.Exe) $($py.Args -join ' '))" -ForegroundColor Green

$hasPytest = (Invoke-Python -Py $py -Arguments @('-c', 'import pytest') -Capture).Code -eq 0
if ($hasPytest) {
    Write-Host 'Esecuzione dei test con pytest...'
    $testArgs = if ($PytestArgs.Count -gt 0) { $PytestArgs } else { @('-q') }
    $result = Invoke-Python -Py $py -Arguments (@('-m', 'pytest') + $testArgs)
}
else {
    Write-Host 'ATTENZIONE: pytest non è installato (pip install -r src/python/requirements-dev.txt).' -ForegroundColor Yellow
    Write-Host 'Uso il runner di riserva scripts\mini_pytest.py (solo standard library).' -ForegroundColor Yellow
    $runner = Join-Path (Join-Path $Root 'scripts') 'mini_pytest.py'
    $result = Invoke-Python -Py $py -Arguments (@($runner) + $PytestArgs)
}
exit $result.Code
