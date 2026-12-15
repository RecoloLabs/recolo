# Install the Recolo CLI from GitHub releases.
#
#   irm https://recolo.sh/install.ps1 | iex
#   .\install.ps1 -Version 0.1.0 -Dir C:\tools\recolo
#
# Environment: RECOLO_INSTALL_DIR, RECOLO_VERSION, RECOLO_REPO

[CmdletBinding()]
param(
    [string]$Version = $(if ($env:RECOLO_VERSION) { $env:RECOLO_VERSION } else { "latest" }),
    [string]$Dir = $(if ($env:RECOLO_INSTALL_DIR) { $env:RECOLO_INSTALL_DIR } else { "$env:LOCALAPPDATA\Programs\recolo" }),
    [string]$Repo = $(if ($env:RECOLO_REPO) { $env:RECOLO_REPO } else { "RecoloLabs/recolo" })
)

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"

switch ($env:PROCESSOR_ARCHITECTURE) {
    "AMD64" { $arch = "amd64" }
    "ARM64" { $arch = "arm64" }
    default { throw "install: unsupported architecture: $($env:PROCESSOR_ARCHITECTURE)" }
}

if ($Version -eq "latest") {
    $base = "https://github.com/$Repo/releases/latest/download"
}
else {
    $Version = $Version.TrimStart("v")
    $base = "https://github.com/$Repo/releases/download/v$Version"
}

$asset = "recolo_windows_$arch.zip"
$tmp = Join-Path ([System.IO.Path]::GetTempPath()) ("recolo-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $tmp | Out-Null

try {
    Write-Host "Downloading $asset"
    Invoke-WebRequest "$base/$asset" -OutFile (Join-Path $tmp $asset)
    $zipPath = Join-Path $tmp $asset

    $checksums = Join-Path $tmp "checksums.txt"
    $haveChecksums = $true
    try { Invoke-WebRequest "$base/checksums.txt" -OutFile $checksums }
    catch { $haveChecksums = $false }

    if ($haveChecksums) {
        $expected = (Get-Content $checksums |
            Where-Object { $_ -match "\s+$([regex]::Escape($asset))$" } |
            ForEach-Object { ($_ -split "\s+")[0] })
        if (-not $expected) { throw "checksums.txt does not list $asset" }
        $actual = (Get-FileHash $zipPath -Algorithm SHA256).Hash.ToLower()
        if ($actual -ne $expected.ToLower()) { throw "checksum mismatch for $asset" }
        Write-Host "Checksum verified"
    }
    else {
        Write-Warning "checksums.txt unavailable, skipping verification"
    }

    Expand-Archive -Path $zipPath -DestinationPath $tmp
    $exe = Join-Path $tmp "recolo.exe"
    if (-not (Test-Path $exe)) { throw "archive did not contain recolo.exe" }

    New-Item -ItemType Directory -Force -Path $Dir | Out-Null
    $target = Join-Path $Dir "recolo.exe"
    $launcher = Join-Path $tmp "recolo-schedule.exe"
    if (Test-Path $launcher) { Copy-Item $launcher (Join-Path $Dir "recolo-schedule.exe") -Force }
    Copy-Item $exe $target -Force

    $userPath = [Environment]::GetEnvironmentVariable("Path", "User")
    if ($userPath -notlike "*$Dir*") {
        [Environment]::SetEnvironmentVariable("Path", "$userPath;$Dir", "User")
        Write-Host "Added $Dir to the user PATH (open a new terminal to use it)"
    }

    Write-Host "`nInstalled $target"
    Write-Host "Run recolo to connect your workspace and coding tools."
}
finally {
    Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
}
