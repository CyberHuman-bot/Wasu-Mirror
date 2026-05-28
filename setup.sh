#!/bin/bash
# Setup and run Wasu-Prod server on multiple Linux distributions

set -e # Exit immediately if a command exits with a non-zero status

echo "🤖 Detecting OS and installing dependencies..."

# 1. Detect Package Manager and Install System Audio Dependencies
if command -v apt &> /dev/null; then
    echo "📦 Debian/Ubuntu-based system detected."
    sudo apt update
    sudo apt install python3-pip python3-venv portaudio19-dev libasound2-dev libjack-jackd2-dev golang -y
elif command -v dnf &> /dev/null; then
    echo "📦 Fedora/RHEL-based system detected."
    sudo dnf check-update || true
    sudo dnf install -y python3-pip portaudio-devel alsa-lib-devel jack-audio-connection-kit-devel gold golang
elif command -v pacman &> /dev/null; then
    echo "📦 Arch Linux-based system detected."
    sudo pacman -Sy --needed --noconfirm python-pip portaudio alsa-lib jack2 go
else
    echo "❌ Unsupported package manager. Please install portaudio, alsa, jack, and golang manually."
    exit 1
fi

# 2. Setup Python Virtual Environment (Prevents system package corruption)
echo "🐍 Setting up Python Virtual Environment..."
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
fi
source .venv/bin/activate

# Install requirements safely inside the venv
pip install --upgrade pip
pip install -r requirements.txt

# 3. Build Chipper if binary doesn't exist
if [ ! -f "./chipper/chipper" ]; then
    echo "🐹 Building Chipper binary..."
    cd chipper
    go build -o chipper cmd/main.go
    cd ..
fi

# 4. Environment Variables for Chipper
export DDL_RPC_PORT=8084
export DDL_RPC_CLIENT_AUTHENTICATION=NoClientCert
export DDL_RPC_TLS_CERTIFICATE=""
export DDL_RPC_TLS_KEY=""

# 5. Launch Services
echo "🚀 Starting Wasu-Prod Services..."

# Start background Python tasks inside the venv
python3 host/main.py &
python3 host/vosk_listener.py &

# Start Chipper in the foreground
exec ./chipper/chipper
