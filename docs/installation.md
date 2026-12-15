# Installation

Recolo supports macOS, Linux, and Windows on AMD64 and ARM64. Install your coding tool separately.

## Install with a script

**macOS and Linux**

```bash
curl -fsSL https://recolo.sh/install.sh | bash
```

**Windows PowerShell**

```powershell
irm https://recolo.sh/install.ps1 | iex
```

The installer chooses the archive for your platform and checks its SHA-256 digest when the release's `checksums.txt` is available. On macOS and Linux the default directory is `~/.local/bin`. On Windows it is `%LOCALAPPDATA%\Programs\recolo`. Open a new PowerShell session after the Windows installer updates your user PATH.

## Choose a version or directory

You can run the installers from a clone of this repository. Replace `X.Y.Z` with a published release version.

```bash
bash install.sh --version X.Y.Z --dir "$HOME/bin"
```

```powershell
.\install.ps1 -Version X.Y.Z -Dir "$env:LOCALAPPDATA\Programs\recolo"
```

`RECOLO_VERSION` and `RECOLO_INSTALL_DIR` provide the same choices through environment variables. Rerunning an installer replaces the binary at that location and keeps your configuration.

## Manual installation

Get the archive for your machine and `checksums.txt` from the same [release](https://github.com/RecoloLabs/recolo/releases).

| Platform | Architecture | Archive |
| --- | --- | --- |
| macOS | Apple silicon | `recolo_darwin_arm64.tar.gz` |
| macOS | Intel | `recolo_darwin_amd64.tar.gz` |
| Linux | ARM64 | `recolo_linux_arm64.tar.gz` |
| Linux | AMD64 | `recolo_linux_amd64.tar.gz` |
| Windows | ARM64 | `recolo_windows_arm64.zip` |
| Windows | AMD64 | `recolo_windows_amd64.zip` |

Use `shasum -a 256 ARCHIVE` on macOS, `sha256sum ARCHIVE` on Linux, or `Get-FileHash ARCHIVE -Algorithm SHA256` in Windows PowerShell. Replace `ARCHIVE` with your downloaded file and compare the digest with its line in `checksums.txt` before extracting it.

Place `recolo` or `recolo.exe` in a directory on your PATH. On Windows, keep `recolo-schedule.exe` beside `recolo.exe` so Recolo can schedule background capture. See the [Recolo license](../LICENSE.md). Releases that bundle third-party notices include them in `THIRD-PARTY-NOTICES.txt`.

## Verify and connect

```bash
recolo
```

Setup opens browser sign-in if needed. Approve the machine and return to your terminal to review the plan. After setup, open a fresh session in a connected tool to start capturing.

For CI and scripts, use `recolo setup --yes` with a Capture or Write key from `RECOLO_API_KEY` or `recolo api-login`.

## Remove the CLI

If you enabled capture, disable it for each tool while the executable is still installed. For example, run `recolo claude capture disable`.

Remove the Recolo executable from its installation directory. On Windows, remove the scheduler executable as well and remove that directory from your user PATH if you added it for Recolo. Local configuration, skills, and workspace data are managed separately.
