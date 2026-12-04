#!/usr/bin/env bash
set -e

PROJECT="$(cd "$(dirname "$0")/.." && pwd)"
PYTHON="${PYTHON:-python3}"

command -v "$PYTHON" >/dev/null || {
    echo "Instale Python 3 primeiro."
    exit 1
}

"$PYTHON" -m venv "$PROJECT/.venv"
"$PROJECT/.venv/bin/pip" install --upgrade pip
"$PROJECT/.venv/bin/pip" install -r "$PROJECT/requirements.txt"

mkdir -p "$HOME/.local/bin"

cat > "$HOME/.local/bin/twrp-desktop" <<EOF
#!/usr/bin/env bash
cd "$PROJECT"
exec "$PROJECT/.venv/bin/python" "$PROJECT/twrp_desktop.py" "\$@"
EOF

chmod +x "$HOME/.local/bin/twrp-desktop"

echo "Instalação concluída."
echo "Execute: twrp-desktop"
