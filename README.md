# Morse Code Audio Generator

A full-stack application that converts text to Morse code and generates audio files.

## Architecture

- **Frontend**: React application with modern UI
- **Backend**: Flask REST API
- **Audio Processing**: Python with pydub
- **File Management**: Temporary files, auto-deleted after use

## Setup

### Backend Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the Flask server:**
   ```bash
   python app.py
   ```
   Server will run on http://localhost:5000

### Frontend Setup

1. **Navigate to UI directory:**
   ```bash
   cd UI
   ```

2. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

3. **Start the React development server:**
   ```bash
   npm start
   ```
   Frontend will run on http://localhost:3000

## Usage

1. Open http://localhost:3000 in your browser
2. Enter text in the input field
3. Optionally adjust the audio frequency (100-2000 Hz)
4. Click "Convert to Morse" to see the Morse code
5. Click "Generate Audio" to create and play the audio file
6. Use the built-in audio player to listen to your Morse code

## API Endpoints

- `GET /api/health` - Health check
- `POST /api/morse` - Convert text to Morse code only
- `POST /api/convert` - Convert text to Morse code and generate audio
- `GET /api/audio/<file_id>` - Download audio file (auto-deleted after download)

## Features

- ✅ Modern React UI with responsive design
- ✅ Real-time text to Morse code conversion
- ✅ Audio generation with customizable frequency
- ✅ Built-in audio player
- ✅ Automatic file cleanup for privacy
- ✅ Error handling and user feedback
- ✅ Cross-platform compatibility

## File Structure

```
morse_code_code/
├── app.py              # Flask backend server
├── morse.py            # Original Morse code converter
├── morse_audio.py      # Audio generation functions
├── requirements.txt    # Python dependencies
├── UI/                 # React frontend
│   ├── package.json    # Node.js dependencies
│   ├── public/         # Static files
│   └── src/            # React source code
└── README.md          # This file
```

## Legacy Command Line Usage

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

- **Frequency**: 700 Hz (customizable via UI)
- **Dot duration**: 200ms
- **Dash duration**: 600ms (3× dot)
- **Intra-character space**: 200ms
- **Inter-character space**: 600ms
- **Word space**: 1400ms

## Security Notes

- Audio files are stored temporarily and deleted immediately after serving
- Background cleanup removes any orphaned files after 10 minutes
- CORS is enabled for local development (configure for production)
- No persistent storage of user data

## Troubleshooting

1. **Import errors**: Install dependencies with `pip install -r requirements.txt`
2. **Audio encoding issues**: Install ffmpeg
3. **CORS errors**: Make sure both frontend and backend are running
4. **File not found**: Audio files are deleted after download - this is normal