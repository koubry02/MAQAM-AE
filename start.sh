#!/bin/bash
# MAQAM Audio Development Server Startup Script

cd "$(dirname "$0")"

echo "========================================"
echo "MAQAM Audio Development Server"
echo "========================================"
echo ""

# Check if Flask is installed
if ! python3 -c "import flask" 2>/dev/null; then
    echo "Error: Flask is not installed"
    echo "Please run: pip install -r requirements.txt --break-system-packages"
    exit 1
fi

# Check if audio tools are installed
if ! command -v aplay &> /dev/null; then
    echo "Error: ALSA utils not installed"
    echo "Please run: apt-get install -y alsa-utils"
    exit 1
fi

if ! command -v jalv &> /dev/null; then
    echo "Error: Jalv not installed"
    echo "Please run: apt-get install -y jalv"
    exit 1
fi

if ! command -v lv2ls &> /dev/null; then
    echo "Error: LV2 tools not installed"
    echo "Please run: apt-get install -y lilv-utils lv2-dev"
    exit 1
fi

# Check if loopback module is loaded (optional)
if ! lsmod | grep -q snd_aloop; then
    echo "Warning: ALSA loopback module not loaded"
    echo "You can load it via the web interface or run: sudo modprobe snd-aloop"
    echo ""
fi

# List available ALSA devices
echo "Available ALSA Playback Devices:"
aplay -l 2>/dev/null | grep "^card" || echo "  No devices found"
echo ""

# List available LV2 plugins
PLUGIN_COUNT=$(lv2ls 2>/dev/null | wc -l)
echo "Available LV2 Plugins: $PLUGIN_COUNT"
echo ""

# Create uploads directory if it doesn't exist
mkdir -p uploads

echo "Starting Flask server..."
echo "Access the web interface at: http://localhost:5000"
echo "========================================"
echo ""

# Start the Flask application
python3 app.py
