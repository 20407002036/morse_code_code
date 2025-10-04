import React, { useState, useRef } from 'react';
import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000';

function App() {
  const [text, setText] = useState('');
  const [frequency, setFrequency] = useState(700);
  const [morseCode, setMorseCode] = useState('');
  const [audioUrl, setAudioUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState({ type: '', message: '' });
  
  const audioRef = useRef(null);

  const showStatus = (type, message) => {
    setStatus({ type, message });
    setTimeout(() => setStatus({ type: '', message: '' }), 5000);
  };

  const convertToMorse = async () => {
    if (!text.trim()) {
      showStatus('error', 'Please enter some text to convert');
      return;
    }

    setLoading(true);
    try {
      const response = await axios.post(`${API_BASE_URL}/api/morse`, {
        text: text.trim()
      });

      if (response.data.success) {
        setMorseCode(response.data.morse_code);
        showStatus('success', 'Text converted to Morse code!');
      } else {
        showStatus('error', response.data.error || 'Failed to convert text');
      }
    } catch (error) {
      console.error('Error converting to morse:', error);
      showStatus('error', 'Failed to connect to server. Make sure the Flask backend is running.');
    } finally {
      setLoading(false);
    }
  };

  const generateAudio = async () => {
    if (!text.trim()) {
      showStatus('error', 'Please enter some text to generate audio');
      return;
    }

    setLoading(true);
    try {
      const response = await axios.post(`${API_BASE_URL}/api/convert`, {
        text: text.trim(),
        frequency: frequency
      });

      if (response.data.success) {
        setMorseCode(response.data.morse_code);
        setAudioUrl(`${API_BASE_URL}${response.data.audio_url}`);
        showStatus('success', 'Audio generated successfully! Click play to listen.');
        
        // Auto-play the audio after a short delay
        setTimeout(() => {
          if (audioRef.current) {
            audioRef.current.load(); // Reload the audio element
          }
        }, 100);
      } else {
        showStatus('error', response.data.error || 'Failed to generate audio');
      }
    } catch (error) {
      console.error('Error generating audio:', error);
      if (error.response?.status === 500) {
        showStatus('error', 'Server error. Make sure pydub is installed and working.');
      } else {
        showStatus('error', 'Failed to connect to server. Make sure the Flask backend is running.');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleTextChange = (e) => {
    setText(e.target.value);
    // Clear previous results when text changes
    if (audioUrl) {
      setAudioUrl('');
    }
  };

  const handleFrequencyChange = (e) => {
    const value = parseInt(e.target.value);
    if (!isNaN(value) && value >= 100 && value <= 2000) {
      setFrequency(value);
    }
  };

  const clearAll = () => {
    setText('');
    setMorseCode('');
    setAudioUrl('');
    setStatus({ type: '', message: '' });
  };

  return (
    <div className="container">
      <div className="card">
        <h1>🔊 Morse Code Generator</h1>
        
        {status.message && (
          <div className={`status-message status-${status.type}`}>
            {status.type === 'loading' && <span className="loading-spinner"></span>}
            {status.message}
          </div>
        )}

        <div className="input-group">
          <label htmlFor="text-input">Enter Text:</label>
          <textarea
            id="text-input"
            className="text-input"
            value={text}
            onChange={handleTextChange}
            placeholder="Enter the text you want to convert to Morse code..."
            disabled={loading}
          />
        </div>

        <div className="input-group">
          <label htmlFor="frequency-input">Audio Frequency (Hz):</label>
          <input
            id="frequency-input"
            type="number"
            className="frequency-input"
            value={frequency}
            onChange={handleFrequencyChange}
            min="100"
            max="2000"
            step="50"
            disabled={loading}
          />
          <small style={{ marginLeft: '10px', color: '#666' }}>
            Range: 100-2000 Hz
          </small>
        </div>

        <div className="button-group">
          <button
            className="btn btn-secondary"
            onClick={convertToMorse}
            disabled={loading || !text.trim()}
          >
            {loading ? 'Converting...' : 'Convert to Morse'}
          </button>
          
          <button
            className="btn btn-primary"
            onClick={generateAudio}
            disabled={loading || !text.trim()}
          >
            {loading ? 'Generating...' : '🎵 Generate Audio'}
          </button>
          
          <button
            className="btn btn-secondary"
            onClick={clearAll}
            disabled={loading}
          >
            Clear
          </button>
        </div>

        {morseCode && (
          <div>
            <label>Morse Code:</label>
            <div className="morse-display">
              {morseCode || 'No morse code generated yet...'}
            </div>
          </div>
        )}

        {audioUrl && (
          <div className="audio-player">
            <label>Generated Audio:</label>
            <audio
              ref={audioRef}
              controls
              preload="auto"
              style={{ width: '100%', marginTop: '10px' }}
            >
              <source src={audioUrl} type="audio/wav" />
              Your browser does not support the audio element.
            </audio>
            <p style={{ fontSize: '14px', color: '#666', marginTop: '10px' }}>
              🎵 Audio file will be automatically deleted after download
            </p>
          </div>
        )}

        <div className="footer">
          <p>
            Enter text above and click "Generate Audio" to create Morse code sound files.
            <br />
            Audio files are temporarily created and automatically deleted for privacy.
          </p>
        </div>
      </div>
    </div>
  );
}

export default App;