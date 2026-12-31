# Install Python, the course packages and Quarto on Windows. Safe to run again.
# It checks the processor first, so only Windows on ARM laptops get the ARM settings.
#
#   powershell -ExecutionPolicy ByPass -File scripts\install_windows.ps1

Set-Location (Split-Path $PSScriptRoot)

$uv = (Get-Command uv -ErrorAction SilentlyContinue).Source
if (-not $uv) { $uv = "$env:USERPROFILE\.local\bin\uv.exe" }
if (-not (Test-Path $uv)) {
    Write-Host "uv isn't installed yet. Install uv first, then run this again."
    exit 1
}

# A short cache folder, because Windows limits file paths to 260 characters.
if (-not [Environment]::GetEnvironmentVariable("UV_CACHE_DIR", "User")) {
    [Environment]::SetEnvironmentVariable("UV_CACHE_DIR", "C:\uv", "User")
}
$env:UV_CACHE_DIR = [Environment]::GetEnvironmentVariable("UV_CACHE_DIR", "User")

# Earlier setup steps saved this Python for every project, which breaks courses
# that use another version. Remove only the value this course saved.
$intelPython = "cpython-3.14-windows-x86_64-none"
if ([Environment]::GetEnvironmentVariable("UV_PYTHON", "User") -eq $intelPython) {
    [Environment]::SetEnvironmentVariable("UV_PYTHON", $null, "User")
    Write-Host "Removed the old UV_PYTHON setting."
}
if ($env:UV_PYTHON -eq $intelPython) { Remove-Item Env:UV_PYTHON }

# The machine-level value says ARM64 even when this terminal is an Intel program.
$processor = [Environment]::GetEnvironmentVariable("PROCESSOR_ARCHITECTURE", "Machine")
Write-Host "Processor: $processor"
if ($processor -eq "ARM64") {
    # lets-plot has no ARM version, so use the Intel Python. Polars then needs its
    # processor check turned off.
    [Environment]::SetEnvironmentVariable("POLARS_SKIP_CPU_CHECK", "1", "User")
    $env:POLARS_SKIP_CPU_CHECK = "1"
    & $uv sync --locked --python $intelPython
} else {
    & $uv sync --locked
}
if ($LASTEXITCODE -ne 0) {
    Write-Host "The install didn't finish. The error is above."
    exit $LASTEXITCODE
}

# Prove the packages load, and show which Python was installed (win-amd64 is Intel).
& $uv run --no-sync python -c "import platform, sysconfig, polars, lets_plot, sklearn; print('Ready: Python', platform.python_version(), sysconfig.get_platform())"
exit $LASTEXITCODE
