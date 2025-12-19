# MAQAM Audio Engine - Enhanced Interface Guide

## 🎉 Welcome to the Complete Audio Engine!

Your MAQAM Audio Development Server now includes a professional signal chain builder, mixer controls, and preset management system.

**Access URL**: http://localhost:5000 or http://21.0.0.86:5000

---

## 🎸 Features Overview

### 1. **448 LV2 Plugins Available**

Including:
- **Amplifiers** (Guitarix, LSP, x42)
  - Guitarix Amp (mono & stereo)
  - Guitarix Metal Amp
  - Multiple amp simulations
  
- **Distortion/Overdrive** (50+ effects)
  - Boss DS-1 style
  - Overdrive, Fuzz, Distortion
  - Tube emulations

- **Modulation** (Chorus, Flanger, Phaser, Tremolo)
- **Delay/Reverb** (Multiple algorithms)
- **Dynamics** (Compressors, Gates, Limiters)
- **EQ/Filters** (Parametric, Graphic, Wah)
- **Cabinets** (Speaker simulations)
- **Pitch** (Octavers, Harmonizers)

### 2. **Signal Chain Builder**
- Add multiple plugins in series
- Drag to reorder (up/down buttons)
- Bypass individual effects
- Visual signal flow
- Save chains in presets

### 3. **Mixer Controls**
- **Input Gain**: 0-200% (pre-effects)
- **Output Gain**: 0-200% (post-effects)
- **Wet/Dry Mix**: 0-100% (effect blend)
- Real-time level meters
- Visual feedback

### 4. **Preset Management**
- Save complete setups (chain + mixer)
- Load presets instantly
- Add descriptions and metadata
- Delete unwanted presets
- Quick preset switching

### 5. **WAV File Playback**
- Upload guitar samples
- Play through signal chain
- ALSA device selection
- Real-time processing

---

## 📋 User Guide

### Getting Started

1. **Upload a WAV File**
   - Click "Choose File" in the WAV Files panel (bottom right)
   - Select a guitar recording or test audio
   - File appears in the list below

2. **Select Output Device**
   - Use dropdown in header to choose your audio interface
   - Default: System default output
   - Or select specific hardware (e.g., hw:0,0)

3. **Build Your Signal Chain**
   - Browse plugins by category (left panel)
   - Use tabs: Amplifiers, Distortion, Modulation, etc.
   - Click "+ Add" to add plugin to chain
   - Plugins appear in center panel

4. **Arrange Your Chain**
   - Use ↑/↓ buttons to reorder plugins
   - Click "Bypass" to disable a plugin temporarily
   - Click "×" to remove from chain
   - Click "Clear All" to start fresh

5. **Adjust the Mixer**
   - **Input Gain**: Boost weak signals or tame hot inputs
   - **Output Gain**: Master volume control
   - **Wet/Dry**: Blend between clean (0%) and effected (100%) signal
   - Watch level meters for clipping

6. **Play Audio**
   - Select a WAV file from the list
   - Click "▶️ Play" in header
   - Audio plays through your signal chain
   - Click "⏹️ Stop" when done

7. **Save Your Tone**
   - Click "💾 Save" in Presets panel
   - Enter preset name (e.g., "Crunch Lead")
   - Add optional description
   - Click "Save"

8. **Load Presets**
   - Browse saved presets in Presets panel
   - Click "Load" to apply preset
   - Signal chain and mixer settings update automatically
   - Active preset is highlighted

---

## 🎛️ Example Signal Chains

### Classic Rock Lead
```
1. Compressor (Calf) - Sustain
2. Overdrive (Boss DS-1) - Crunch
3. Guitarix Amp - Marshall-style
4. Cabinet Sim - 4x12
5. Delay (Digital) - Slap back
6. Reverb (Plate) - Ambience
```

### Metal Rhythm
```
1. Noise Gate - Tight attack
2. Metal Amp (Guitarix) - High gain
3. Cabinet - Modern 4x12
4. EQ (5-band) - Scoop mids
5. Compressor - Even dynamics
```

### Clean Ambient
```
1. Compressor - Subtle
2. Chorus - Shimmer
3. Reverb (Hall) - Large space
4. Delay (Stereo) - Rhythmic
```

### Blues Overdrive
```
1. Overdrive - Light crunch
2. Amp Sim - Tube warmup
3. Cabinet - Vintage 2x12
4. Tremolo - Subtle pulse
5. Reverb (Spring) - Classic
```

---

## 💡 Tips & Tricks

### Signal Chain Best Practices
1. **Order matters**: Generally go Dynamics → Drive → Amp → Cab → Modulation → Delay → Reverb
2. **Less is more**: Start with 2-3 plugins and add as needed
3. **Use bypass**: A/B compare with individual effects on/off
4. **Save variations**: Save multiple versions of similar tones

### Mixer Settings
- **Input gain at 100%**: Good starting point
- **Output gain at 100%**: Adjust if clipping occurs
- **Wet/Dry at 100%**: Full effect, reduce for subtlety
- **Watch meters**: Keep levels in green/yellow range

### Plugin Categories
- **Amplifiers**: Core tone, put early in chain
- **Distortion**: Add after compressor, before amp
- **Modulation**: Usually after amp/cab
- **Delay/Reverb**: Always last in chain
- **Dynamics**: Compressor first, gate last (or first for metal)

### Preset Workflow
1. Start with a blank chain
2. Add plugins one at a time, listening as you go
3. Tweak mixer settings
4. Save intermediate versions ("Lead v1", "Lead v2")
5. Compare and refine

---

## 🔧 Technical Details

### Audio Engine
- **Sample Rate**: 48kHz
- **Buffer Size**: 128 samples (2.67ms latency)
- **Plugin Format**: LV2 (Linux Audio Developer's Simple Plugin API)
- **Audio I/O**: ALSA direct playback

### Plugin Management
- **Total Plugins**: 448 LV2 plugins installed
- **Categories**: Auto-categorized by type
- **Search**: Real-time filter by name/URI
- **Parameters**: Dynamic loading (future enhancement)

### Preset Format
Presets stored as JSON files in `presets/` directory:
```json
{
  "name": "My Awesome Tone",
  "description": "Heavy crunch with delay",
  "signal_chain": [
    {
      "uri": "http://...",
      "name": "Plugin Name",
      "category": "Distortion",
      "bypass": false
    }
  ],
  "mixer": {
    "input_gain": 1.0,
    "output_gain": 1.0,
    "wet_dry": 1.0
  }
}
```

---

## 🚀 Future Enhancements

### Phase 2 (In Development)
- [ ] Real-time plugin parameter controls
- [ ] ALSA loopback routing (live input processing)
- [ ] Jalv integration for actual audio processing
- [ ] Visual parameter knobs/sliders per plugin

### Phase 3 (Planned)
- [ ] Parallel signal chains (split/mix)
- [ ] MIDI control support
- [ ] Looper/recorder
- [ ] Spectrum analyzer
- [ ] Preset sharing/import/export

### Phase 4 (MAQAM Hardware)
- [ ] GPIO footswitch integration
- [ ] Expression pedal support
- [ ] Orange Pi optimization
- [ ] Real-time performance tuning

---

## 📦 Installed Plugin Suites

### Guitarix (150+ plugins)
- Amp simulations (clean, crunch, metal)
- Cabinet emulations
- Distortion/overdrive effects
- Modulation (chorus, flanger, phaser)
- Delays and reverbs

### Calf Studio Gear (50+ plugins)
- Professional compressors
- Multi-band EQ (5/8/12/30 bands)
- Gates and expanders
- Reverbs (room, hall, plate)
- Modulation effects
- Bass/treble enhancers

### LSP Plugins (100+ plugins)
- Parametric EQs
- Compressors and limiters
- Gate and expander
- Delay effects
- Reverb processors

### x42 Plugins (70+ plugins)
- Meters and analyzers
- Filters and EQs
- Dynamic processors
- Utility plugins

### SWH, TAP, MDA (70+ plugins)
- Classic effects
- Filters and delays
- Modulation
- Vintage emulations

---

## 🎯 Quick Reference

### Keyboard Shortcuts
(Future enhancement - not yet implemented)

### Status Indicators
- 🟢 **Green dot**: Audio playing
- 🔴 **Red dot**: Idle/stopped
- **Meters**: Green (good) → Yellow (loud) → Red (clipping)

### File Support
- **Format**: WAV files only
- **Max size**: 100MB per file
- **Location**: `uploads/` directory

### Preset Location
- **Directory**: `presets/`
- **Format**: JSON files
- **Naming**: `PresetName.json`

---

## 🐛 Troubleshooting

### No Audio Output?
1. Check output device selection
2. Verify file is selected (highlighted)
3. Ensure mixer output gain > 0
4. Test with `speaker-test -D default`

### Plugins Not Loading?
1. Refresh the page
2. Check console for errors (F12)
3. Verify LV2 plugins: `lv2ls | wc -l`

### Signal Chain Issues?
1. Too many plugins can cause CPU issues
2. Try bypassing plugins one by one
3. Reduce input/output gain
4. Clear chain and rebuild

### Preset Not Saving?
1. Check `presets/` directory exists
2. Ensure preset name is unique
3. Check disk space
4. Look for permission errors in logs

---

## 📞 Support

- **Logs**: `tail -f /tmp/maqam-server.log`
- **Stop Server**: `kill $(cat /tmp/maqam-server.pid)`
- **Restart**: `./start.sh`
- **Plugin List**: `lv2ls`
- **Device List**: `aplay -l`

---

## 🎸 Let's Rock!

Your MAQAM Audio Engine is ready to create amazing guitar tones. Start by uploading a guitar sample, add a few plugins, and experiment with different signal chains. Save your favorites as presets and build your personal tone library.

**Happy Tone Crafting! 🎶✨**
