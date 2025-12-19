# MAQAM Audio Development Server

A web-based ALSA audio playback system with LV2 plugin hosting for MAQAM guitar multi-effects pedal development.

## Features

- **WAV File Playback**: Upload and play WAV files through any ALSA output device
- **LV2 Plugin Support**: Browse and load LV2 audio plugins via Jalv host
- **ALSA Device Management**: Automatic detection and selection of audio output devices
- **Web Interface**: Clean, responsive web UI for all controls
- **Real-time Status**: Live status updates for playback and plugin state

## Quick Start

```bash
# 1. Start the server
./start.sh

# 2. Open browser
# Navigate to http://localhost:5000

# 3. Upload a WAV file and play!
```

## Installation

### Required Packages

```bash
# Audio Tools
apt-get install -y alsa-utils jalv lv2-dev lilv-utils

# LV2 Plugins (optional but recommended)
apt-get install -y guitarix calf-plugins swh-plugins tap-plugins mda-lv2

# Python Dependencies
pip install -r requirements.txt --break-system-packages
```

## Usage

### Web Interface

1. **Select Output Device**: Choose your ALSA playback device
2. **Upload WAV File**: Click "Choose File" and select a .wav file
3. **Play Audio**: Select a file and click "▶️ Play"
4. **LV2 Plugins**: Browse and load plugins (integration in progress)

### Audio Signal Flow (Planned)

```
WAV File → ALSA Loopback → Jalv (LV2 Plugins) → ALSA Output → Speakers
```

## API Endpoints

- `GET /api/devices` - List ALSA output devices
- `GET /api/files` - List uploaded WAV files
- `POST /api/upload` - Upload WAV file
- `POST /api/play` - Start playback
- `POST /api/stop` - Stop playback
- `GET /api/status` - Get current status
- `GET /api/plugins` - List LV2 plugins
- `POST /api/jalv/start` - Start Jalv with plugin
- `POST /api/jalv/stop` - Stop Jalv

## Project Structure

```
maqam-audio-dev/
├── app.py              # Flask application
├── start.sh            # Startup script
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Web interface
└── uploads/            # Uploaded WAV files
```

## Troubleshooting

### No Audio Output
```bash
aplay -l                  # List devices
speaker-test -D hw:0,0    # Test audio
sudo usermod -aG audio $USER  # Add user to audio group
```

### No Plugins Found
```bash
apt-get install -y guitarix calf-plugins  # Install plugins
lv2ls                                      # List plugins
```

## Development Roadmap

- ✅ Phase 1: WAV playback, device management, web UI
- ⏳ Phase 2: Jalv integration, audio routing
- ⏳ Phase 3: MIDI control, presets
- ⏳ Phase 4: MAQAM hardware integration

## Author

Yassine Koubry - MAQAM Project
