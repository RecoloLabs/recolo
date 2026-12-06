# Installation

Recolo supports macOS, Linux, and Windows on Intel/AMD64 and ARM64. Install your coding tool separately.

## Install with npm

With Node.js and npm installed, install the CLI globally so it is available to your terminal and coding tools.

```bash
npm i -g @recolo/recolo
```

For a project-local install, run `npm i @recolo/recolo` and use `npm exec -- recolo` from the same project.

## Install without npm

macOS and Linux:

```bash
curl -fsSL https://recolo.sh/install.sh | bash
```

Windows PowerShell:

```powershell
irm https://recolo.sh/install.ps1 | iex
```

The installer picks the archive for your platform and checks it against the release's `checksums.txt`.

## Install from this checkout

You can also run the installers from a clone of this repository.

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

Choose the archive that matches your machine:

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
recolo login
recolo status
recolo doctor
```

`recolo login` opens the console so you can sign in or create a free account and approve this machine. For CI and scripts, use a console API key with `recolo config init` or `RECOLO_API_KEY` instead. Follow [Get started](./getting-started.md) for the rest of the setup.

## Remove the CLI

If you enabled capture, disable it for each tool while the executable is still installed. For example, run `recolo claude capture disable`.

For npm, run `npm uninstall -g @recolo/recolo` or run `npm uninstall @recolo/recolo` from the project where you installed it. For a standalone install, remove the binary and remove its directory from your user PATH on Windows if you added it for Recolo.

Removing the binary does not delete cloud agents or workspace data. It also leaves local configuration and installed skills in place. Inspect those separately before removing them.
