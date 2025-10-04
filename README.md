# Morse Code Audio Generator

This project converts text to Morse code and generates audio files from the Morse code.

## Files

- `morse.py` - Original Morse code text converter
- `morse_audio.py` - Audio generation functionality
- `test_morse.py` - Test script for both text and audio conversion
- `requirements.txt` - Python dependencies

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **For audio functionality, you may also need ffmpeg:**
   ```bash
   # Ubuntu/Debian
   sudo apt install ffmpeg
   
   # macOS
   brew install ffmpeg
   
   # Windows
   # Download from https://ffmpeg.org/download.html
   ```

## Usage

### Basic Morse Code Conversion (No Audio)
```python
from morse import text_to_morse

text = "HELLO WORLD"
morse_code = text_to_morse(text)
print(f"Morse: {morse_code}")
```

### Generate Audio from Text
```python
from morse_audio import text_to_audio

# Convert text directly to audio
morse_code, audio_file = text_to_audio("SOS", "sos_morse.wav")
print(f"Generated: {audio_file}")
```

### Generate Audio from Morse Code
```python
from morse_audio import morse_to_audio

# If you already have morse code
morse = "... --- ..."  # SOS
audio_file = morse_to_audio(morse, "custom_morse.wav")
```

### Interactive Mode
Run the audio generator interactively:
```bash
python morse_audio.py
```

### Test the Functionality
```bash
python test_morse.py
```

## Audio Parameters

- **Frequency**: 700 Hz (customizable)
- **Dot duration**: 200ms
- **Dash duration**: 600ms (3× dot)
- **Intra-character space**: 200ms
- **Inter-character space**: 600ms
- **Word space**: 1400ms

## Example Output

For the text "HELLO WORLD":
- **Morse Code**: `.... . .-.. .-.. --- / .-- --- .-. .-.. -..`
- **Audio**: WAV file with proper timing and 700Hz tone

## Troubleshooting

1. **Import errors**: Install pydub with `pip install pydub`
2. **Audio encoding issues**: Install ffmpeg
3. **Permission errors**: Check write permissions for output directory