# Installation

Recolo ships standalone binaries for macOS, Linux, and Windows, on Intel/AMD64 and ARM64. The CLI has no runtime dependencies. Your coding tool is installed separately.

The [README](../README.md#2-install-and-connect) shows current public download availability and, once available, the direct install commands. The installers in this checkout require published release assets; they cannot install an unpublished build.

## Install from this checkout

After a release is published, run the installer for your platform from the repository directory.

macOS or Linux:

```bash
bash install.sh
```

Windows PowerShell:

```powershell
.\install.ps1
```

The macOS/Linux installer defaults to `~/.local/bin`. If that directory is outside your PATH, follow the instruction it prints. The Windows installer defaults to `%LOCALAPPDATA%\Programs\recolo` and updates the user PATH; open a new terminal afterward.

## Choose a version or directory

For an existing published version, use its version number. The examples below use `X.Y.Z` as a placeholder; replace it with the version you selected.

```bash
bash install.sh --version X.Y.Z --dir "$HOME/bin"
```

```powershell
.\install.ps1 -Version X.Y.Z -Dir "$env:LOCALAPPDATA\Programs\recolo"
```

`RECOLO_VERSION` and `RECOLO_INSTALL_DIR` provide the same choices through environment variables. Rerunning the installer replaces the binary at that location and keeps your configuration.

## Manual installation

Once releases are available, choose the archive that matches your machine:

| Platform | Architecture | Archive |
| --- | --- | --- |
| macOS | Apple silicon | `recolo_darwin_arm64.tar.gz` |
| macOS | Intel | `recolo_darwin_amd64.tar.gz` |
| Linux | ARM64 | `recolo_linux_arm64.tar.gz` |
| Linux | AMD64 | `recolo_linux_amd64.tar.gz` |
| Windows | ARM64 | `recolo_windows_arm64.zip` |
| Windows | AMD64 | `recolo_windows_amd64.zip` |

Download the archive and `checksums.txt` from the same release. Verify the archive's SHA-256 digest, extract it, and place `recolo` or `recolo.exe` on your PATH. Read the included license and third-party notices.

## Verify and connect

```bash
recolo --version
recolo config init
recolo status
recolo doctor
```

`config init` accepts the API key through a hidden prompt. Follow [Get started](./getting-started.md) to sign up, create the key, and save your first decision.

## Remove the CLI

If you enabled capture, disable it for each tool while the executable is still installed, for example `recolo claude capture disable`. Then remove the installed binary and, on Windows, its directory from your user PATH if you added it for Recolo.

Removing the binary does not delete cloud agents or workspace data. It also leaves local configuration and installed skills in place. Inspect those separately before removing them.
