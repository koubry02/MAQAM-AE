#!/usr/bin/env python3
"""
MAQAM Audio Engine Web Interface
Complete control interface for LV2 plugin chains, mixer, and routing
"""

import os
import signal
import json
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename

from audio_engine import AudioEngine
from plugin_chain import PluginDatabase

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max
app.config['ALLOWED_EXTENSIONS'] = {'wav', 'mp3', 'ogg', 'flac'}

# Global audio engine instance
audio_engine = AudioEngine(sample_rate=48000, buffer_size=128)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# ============================================================================
# Web Pages
# ============================================================================

@app.route('/')
def index():
    """Main control interface"""
    return render_template('index.html')

# ============================================================================
# Audio Engine Control
# ============================================================================

@app.route('/api/engine/start', methods=['POST'])
def start_engine():
    """Start JACK audio engine"""
    data = request.json or {}
    alsa_device = data.get('device', 'hw:0')
    
    success = audio_engine.start_jack(alsa_device)
    
    return jsonify({
        'success': success,
        'status': audio_engine.get_status()
    })

@app.route('/api/engine/stop', methods=['POST'])
def stop_engine():
    """Stop audio engine"""
    audio_engine.stop_jack()
    return jsonify({'success': True})

@app.route('/api/engine/status')
def engine_status():
    """Get engine status"""
    return jsonify(audio_engine.get_status())

# ============================================================================
# Plugin Management
# ============================================================================

@app.route('/api/plugins/list')
def list_plugins():
    """List all available LV2 plugins"""
    plugins = PluginDatabase.get_guitar_plugins()
    return jsonify(plugins)

@app.route('/api/plugins/search')
def search_plugins():
    """Search plugins by query"""
    query = request.args.get('q', '')
    plugins = PluginDatabase.search_plugins(query)
    return jsonify({'plugins': plugins})

@app.route('/api/chain/get')
def get_chain():
    """Get current plugin chain"""
    return jsonify(audio_engine.chain.to_dict())

@app.route('/api/chain/add', methods=['POST'])
def add_to_chain():
    """Add plugin to chain"""
    data = request.json
    plugin_uri = data.get('plugin_uri')
    position = data.get('position')
    
    if not plugin_uri:
        return jsonify({'error': 'No plugin URI provided'}), 400
    
    try:
        instance_id = audio_engine.chain.add_plugin(plugin_uri, position)
        
        # Reload the chain if engine is running
        if audio_engine.running:
            audio_engine.reload_chain()
        
        return jsonify({
            'success': True,
            'instance_id': instance_id,
            'chain': audio_engine.chain.to_dict()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/chain/remove', methods=['POST'])
def remove_from_chain():
    """Remove plugin from chain"""
    data = request.json
    instance_id = data.get('instance_id')
    
    if not instance_id:
        return jsonify({'error': 'No instance ID provided'}), 400
    
    # Unload plugin if running
    if audio_engine.running:
        audio_engine.unload_plugin(instance_id)
    
    success = audio_engine.chain.remove_plugin(instance_id)
    
    return jsonify({
        'success': success,
        'chain': audio_engine.chain.to_dict()
    })

@app.route('/api/chain/move', methods=['POST'])
def move_in_chain():
    """Move plugin to new position"""
    data = request.json
    instance_id = data.get('instance_id')
    new_position = data.get('position')
    
    if not instance_id or new_position is None:
        return jsonify({'error': 'Missing parameters'}), 400
    
    success = audio_engine.chain.move_plugin(instance_id, new_position)
    
    # Reload chain if engine running
    if audio_engine.running and success:
        audio_engine.reload_chain()
    
    return jsonify({
        'success': success,
        'chain': audio_engine.chain.to_dict()
    })

@app.route('/api/chain/clear', methods=['POST'])
def clear_chain():
    """Clear entire plugin chain"""
    audio_engine.stop_all_plugins()
    audio_engine.chain.clear_chain()
    
    return jsonify({
        'success': True,
        'chain': audio_engine.chain.to_dict()
    })

@app.route('/api/chain/bypass', methods=['POST'])
def bypass_plugin():
    """Bypass/enable plugin"""
    data = request.json
    instance_id = data.get('instance_id')
    bypassed = data.get('bypassed', True)
    
    if not instance_id:
        return jsonify({'error': 'No instance ID provided'}), 400
    
    success = audio_engine.chain.bypass_plugin(instance_id, bypassed)
    
    # Reload chain if engine running
    if audio_engine.running and success:
        audio_engine.reload_chain()
    
    return jsonify({
        'success': success,
        'chain': audio_engine.chain.to_dict()
    })

@app.route('/api/plugin/parameter', methods=['POST'])
def set_plugin_parameter():
    """Set plugin parameter value"""
    data = request.json
    instance_id = data.get('instance_id')
    parameter = data.get('parameter')
    value = data.get('value')
    
    if not all([instance_id, parameter, value is not None]):
        return jsonify({'error': 'Missing parameters'}), 400
    
    try:
        value = float(value)
        audio_engine.set_plugin_parameter(instance_id, parameter, value)
        
        return jsonify({
            'success': True,
            'chain': audio_engine.chain.to_dict()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================================================
# Mixer Controls
# ============================================================================

@app.route('/api/mixer/master', methods=['POST'])
def set_master_volume():
    """Set master volume"""
    data = request.json
    volume = data.get('volume')
    
    if volume is None:
        return jsonify({'error': 'No volume provided'}), 400
    
    try:
        volume = float(volume)
        volume = max(0.0, min(1.0, volume))  # Clamp to 0-1
        audio_engine.chain.master_volume = volume
        
        return jsonify({
            'success': True,
            'volume': volume
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/mixer/input-gain', methods=['POST'])
def set_input_gain():
    """Set input gain"""
    data = request.json
    gain = data.get('gain')
    
    if gain is None:
        return jsonify({'error': 'No gain provided'}), 400
    
    try:
        gain = float(gain)
        gain = max(0.0, min(2.0, gain))  # Clamp to 0-2 (200%)
        audio_engine.chain.input_gain = gain
        
        return jsonify({
            'success': True,
            'gain': gain
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/mixer/output-gain', methods=['POST'])
def set_output_gain():
    """Set output gain"""
    data = request.json
    gain = data.get('gain')
    
    if gain is None:
        return jsonify({'error': 'No gain provided'}), 400
    
    try:
        gain = float(gain)
        gain = max(0.0, min(2.0, gain))  # Clamp to 0-2
        audio_engine.chain.output_gain = gain
        
        return jsonify({
            'success': True,
            'gain': gain
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/mixer/mute', methods=['POST'])
def toggle_mute():
    """Toggle mute"""
    data = request.json
    muted = data.get('muted')
    
    if muted is None:
        # Toggle
        audio_engine.chain.muted = not audio_engine.chain.muted
    else:
        audio_engine.chain.muted = bool(muted)
    
    return jsonify({
        'success': True,
        'muted': audio_engine.chain.muted
    })

# ============================================================================
# File Management
# ============================================================================

@app.route('/api/files/upload', methods=['POST'])
def upload_file():
    """Upload audio file"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'File type not allowed'}), 400
    
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    return jsonify({'success': True, 'filename': filename})

@app.route('/api/files/list')
def list_files():
    """List uploaded audio files"""
    files = []
    upload_dir = Path(app.config['UPLOAD_FOLDER'])
    
    if upload_dir.exists():
        for f in upload_dir.glob('*'):
            if f.is_file() and allowed_file(f.name):
                stat = f.stat()
                files.append({
                    'name': f.name,
                    'size': stat.st_size,
                    'modified': stat.st_mtime
                })
    
    return jsonify({'files': files})

@app.route('/api/files/delete', methods=['POST'])
def delete_file():
    """Delete uploaded file"""
    data = request.json
    filename = data.get('filename')
    
    if not filename:
        return jsonify({'error': 'No filename provided'}), 400
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(filename))
    
    try:
        os.remove(filepath)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================================================
# Playback Control
# ============================================================================

@app.route('/api/play', methods=['POST'])
def play_file():
    """Play audio file through plugin chain"""
    data = request.json
    filename = data.get('filename')
    
    if not filename:
        return jsonify({'error': 'No filename provided'}), 400
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(filename))
    
    if not os.path.exists(filepath):
        return jsonify({'error': 'File not found'}), 404
    
    # Start engine if not running
    if not audio_engine.running:
        audio_engine.start_jack()
    
    success = audio_engine.play_file(filepath)
    
    return jsonify({
        'success': success,
        'status': audio_engine.get_status()
    })

@app.route('/api/stop', methods=['POST'])
def stop_playback():
    """Stop playback"""
    audio_engine.stop_playback()
    return jsonify({'success': True})

# ============================================================================
# Preset Management
# ============================================================================

@app.route('/api/preset/save', methods=['POST'])
def save_preset():
    """Save current chain as preset"""
    data = request.json
    preset_name = data.get('name', 'Unnamed Preset')
    
    preset_data = audio_engine.chain.to_dict()
    preset_data['name'] = preset_name
    
    # Save to file
    preset_dir = Path('presets')
    preset_dir.mkdir(exist_ok=True)
    
    preset_file = preset_dir / f"{preset_name.replace(' ', '_')}.json"
    
    with open(preset_file, 'w') as f:
        json.dump(preset_data, f, indent=2)
    
    return jsonify({'success': True, 'preset_name': preset_name})

@app.route('/api/preset/load', methods=['POST'])
def load_preset():
    """Load preset"""
    data = request.json
    preset_name = data.get('name')
    
    if not preset_name:
        return jsonify({'error': 'No preset name provided'}), 400
    
    preset_file = Path('presets') / f"{preset_name}.json"
    
    if not preset_file.exists():
        return jsonify({'error': 'Preset not found'}), 404
    
    try:
        with open(preset_file, 'r') as f:
            preset_data = json.load(f)
        
        # Clear current chain
        audio_engine.stop_all_plugins()
        audio_engine.chain.clear_chain()
        
        # Load plugins from preset
        for plugin_data in preset_data.get('plugins', []):
            audio_engine.chain.add_plugin(plugin_data['uri'])
        
        # Load mixer settings
        audio_engine.chain.master_volume = preset_data.get('master_volume', 0.8)
        audio_engine.chain.input_gain = preset_data.get('input_gain', 1.0)
        audio_engine.chain.output_gain = preset_data.get('output_gain', 1.0)
        
        # Reload chain if engine running
        if audio_engine.running:
            audio_engine.reload_chain()
        
        return jsonify({
            'success': True,
            'chain': audio_engine.chain.to_dict()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/preset/list')
def list_presets():
    """List saved presets"""
    preset_dir = Path('presets')
    presets = []
    
    if preset_dir.exists():
        for preset_file in preset_dir.glob('*.json'):
            presets.append(preset_file.stem)
    
    return jsonify({'presets': presets})

# ============================================================================
# Startup and Shutdown
# ============================================================================

def signal_handler(sig, frame):
    """Handle shutdown signals"""
    print("\nShutting down audio engine...")
    audio_engine.cleanup()
    exit(0)

if __name__ == '__main__':
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Ensure directories exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs('presets', exist_ok=True)
    
    print("=" * 60)
    print("MAQAM Audio Engine Development Server")
    print("=" * 60)
    print(f"Upload folder: {app.config['UPLOAD_FOLDER']}")
    print(f"Sample rate: {audio_engine.sample_rate} Hz")
    print(f"Buffer size: {audio_engine.buffer_size} samples")
    print("\nStarting Flask server on http://0.0.0.0:5000")
    print("Press Ctrl+C to stop")
    print("=" * 60)
    
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)
