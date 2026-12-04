#!/data/data/com.termux/files/usr/bin/bash

set -e

echo "=================================="
echo "     TWRP CLI DESKTOP"
echo "       TERMUX INSTALLER"
echo "=================================="

if [ -z "$PREFIX" ]; then
    echo "Error: Run this script inside Termux."
    exit 1
fi

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"

echo "[1/4] Updating packages..."
pkg update -y

echo "[2/4] Installing dependencies..."
pkg install -y python git android-tools libusb

echo "[3/4] Creating Python environment..."
python -m venv "$PROJECT_DIR/.venv"

"$PROJECT_DIR/.venv/bin/python" -m pip install --upgrade pip
"$PROJECT_DIR/.venv/bin/python" -m pip install -r "$PROJECT_DIR/requirements.txt"

echo "[4/4] Creating launcher..."

cat > "$PREFIX/bin/twrp-desktop" <<EOF2
#!/data/data/com.termux/files/usr/bin/sh
cd "$PROJECT_DIR"
exec "$PROJECT_DIR/.venv/bin/python" "$PROJECT_DIR/twrp_desktop.py" "\$@"
EOF2

chmod +x "$PREFIX/bin/twrp-desktop"

echo ""
echo "Installation completed!"
echo "Start with: twrp-desktop"
