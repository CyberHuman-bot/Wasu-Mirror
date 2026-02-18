#!/bin/bash
# Setup and run Wasu-Prod server on host

sudo apt update
sudo apt install portaudio19-dev libasound2-dev libjack-jackd2-dev -y

# Install dependencies
pip install -r requirements.txt --break-system-packages

# Start weather + birthday server
python3 host/main.py &

# Start Vosk voice recognition
python3 host/vosk_listener.py &

# Start Chipper
export DDL_RPC_PORT=8084
export DDL_RPC_CLIENT_AUTHENTICATION=NoClientCert
export DDL_RPC_TLS_CERTIFICATE=""
export DDL_RPC_TLS_KEY=""
./chipper/chipper

