#!/usr/bin/env bash
# Install the Recolo CLI from GitHub releases.
#
#   curl -fsSL https://recolo.sh/install.sh | bash
#   curl -fsSL ... | bash -s -- --version 0.1.0 --dir ~/bin
#
# Environment: RECOLO_INSTALL_DIR, RECOLO_VERSION, RECOLO_REPO.
set -euo pipefail

REPO="${RECOLO_REPO:-RecoloLabs/recolo}"
VERSION="${RECOLO_VERSION:-latest}"
DIR="${RECOLO_INSTALL_DIR:-$HOME/.local/bin}"

usage() {
	cat <<'EOF'
Install the Recolo CLI.

  install.sh [--version X.Y.Z] [--dir PATH] [--help]

  --version   Release to install (default: latest)
  --dir       Where to put the binary (default: ~/.local/bin)

Environment: RECOLO_INSTALL_DIR, RECOLO_VERSION, RECOLO_REPO
EOF
}

die() {
	printf 'install: %s\n' "$*" >&2
	exit 1
}

while [ $# -gt 0 ]; do
	case "$1" in
	--version | -v)
		[ $# -ge 2 ] || die "--version needs a value"
		VERSION="$2"
		shift 2
		;;
	--dir | -d)
		[ $# -ge 2 ] || die "--dir needs a value"
		DIR="$2"
		shift 2
		;;
	--help | -h)
		usage
		exit 0
		;;
	*) die "unknown option: $1" ;;
	esac
done

case "$(uname -s)" in
Linux) OS=linux ;;
Darwin) OS=darwin ;;
*) die "unsupported OS: $(uname -s). Use install.ps1 on Windows." ;;
esac

case "$(uname -m)" in
x86_64 | amd64) ARCH=amd64 ;;
arm64 | aarch64) ARCH=arm64 ;;
*) die "unsupported architecture: $(uname -m)" ;;
esac

if [ "$VERSION" = latest ]; then
	BASE="https://github.com/$REPO/releases/latest/download"
else
	VERSION="${VERSION#v}"
	BASE="https://github.com/$REPO/releases/download/v$VERSION"
fi

ASSET="recolo_${OS}_${ARCH}.tar.gz"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

fetch() {
	if command -v curl >/dev/null 2>&1; then
		curl -fsSL "$1" -o "$2"
	elif command -v wget >/dev/null 2>&1; then
		wget -q "$1" -O "$2"
	else
		die "curl or wget is required"
	fi
}

printf 'Downloading %s\n' "$ASSET"
fetch "$BASE/$ASSET" "$TMP/$ASSET" || die "download failed: $BASE/$ASSET"

if fetch "$BASE/checksums.txt" "$TMP/checksums.txt" 2>/dev/null; then
	expected="$(awk -v f="$ASSET" '$2 == f { print $1 }' "$TMP/checksums.txt")"
	[ -n "$expected" ] || die "checksums.txt does not list $ASSET"
	if command -v sha256sum >/dev/null 2>&1; then
		actual="$(sha256sum "$TMP/$ASSET" | awk '{ print $1 }')"
	else
		actual="$(shasum -a 256 "$TMP/$ASSET" | awk '{ print $1 }')"
	fi
	[ "$expected" = "$actual" ] || die "checksum mismatch for $ASSET"
	printf 'Checksum verified\n'
else
	printf 'Warning: checksums.txt unavailable, skipping verification\n' >&2
fi

tar -xzf "$TMP/$ASSET" -C "$TMP" recolo || die "archive did not contain recolo"

# Smoke-check the staged program before it replaces the installed one: a
# release that cannot run must fail here, with the previous binary left alone.
chmod 0755 "$TMP/recolo"
if ! "$TMP/recolo" --version >/dev/null 2>&1; then
	die "the downloaded recolo does not run on this machine; nothing was installed"
fi

mkdir -p "$DIR"
install -m 0755 "$TMP/recolo" "$DIR/recolo" 2>/dev/null || {
	cp "$TMP/recolo" "$DIR/recolo"
	chmod 0755 "$DIR/recolo"
}

printf '\nInstalled %s\n' "$DIR/recolo"
"$DIR/recolo" --version

case ":$PATH:" in
*":$DIR:"*) ;;
*) printf '\nAdd it to PATH:\n  export PATH="%s:$PATH"\n' "$DIR" ;;
esac
printf '\nRun recolo to connect your workspace and coding tools.\n'
