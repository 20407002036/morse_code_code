#!/usr/bin/env python3

from flask import Flask, request, jsonify, send_file, after_this_request
from flask_cors import CORS
import os
import tempfile
import uuid
from datetime import datetime
from morse_audio import text_to_audio, check_dependencies
import threading
import time

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Store temporary files to clean up later
temp_files = {}

def cleanup_old_files():
    """Background task to clean up old temporary files"""
    while True:
        current_time = time.time()
        files_to_remove = []
        
        for file_id, file_info in temp_files.items():
            # Remove files older than 10 minutes
            if current_time - file_info['created'] > 600:
                try:
                    if os.path.exists(file_info['path']):
                        os.remove(file_info['path'])
                    files_to_remove.append(file_id)
                except Exception as e:
                    print(f"Error removing file {file_info['path']}: {e}")
        
        for file_id in files_to_remove:
            del temp_files[file_id]
        
        time.sleep(60)  # Check every minute

# Start cleanup thread
cleanup_thread = threading.Thread(target=cleanup_old_files, daemon=True)
cleanup_thread.start()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'dependencies': check_dependencies(),
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/convert', methods=['POST'])
def convert_text_to_morse_audio():
    """Convert text to morse code and generate audio file"""
    try:
        # Get text from request
        data = request.get_json()
        if not data or 'text' not in data:
            return jsonify({'error': 'Text field is required'}), 400
        
        text = data['text'].strip()
        print("="*40)
        print(text)
        print("="*40)
        if not text:
            return jsonify({'error': 'Text cannot be empty'}), 400
        
        # Get optional parameters
        frequency = data.get('frequency', 700)
        if not isinstance(frequency, int) or frequency < 100 or frequency > 2000:
            frequency = 700
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        # temp_dir = tempfile.gettempdir()
        temp_dir = '/home/kyo/Developer/morse_code_code/temp/'
        print("@"*40)
        print(temp_dir)
        print("@"*40)
        audio_filename = f"morse_{file_id}.wav"
        print("&"*40)
        print(audio_filename)
        print("&"*40)
        audio_path = os.path.join(temp_dir, audio_filename)
        print("^"*40)
        print(audio_path)
        print("^"*40)
        
        # Convert text to morse audio
        morse_code, generated_path = text_to_audio(text, audio_path, frequency)
        
        # Store file info for cleanup
        temp_files[file_id] = {
            'path': generated_path,
            'created': time.time(),
            'filename': audio_filename
        }
        
        return jsonify({
            'success': True,
            'text': text,
            'morse_code': morse_code,
            'file_id': file_id,
            'audio_url': f'/api/audio/{file_id}',
            'frequency': frequency
        })
        
    except Exception as e:
        return jsonify({'error': f'Failed to generate audio: {str(e)}'}), 500

@app.route('/api/audio/<file_id>', methods=['GET'])
def get_audio_file(file_id):
    """Serve audio file and delete it after sending"""
    if file_id not in temp_files:
        return jsonify({'error': 'Audio file not found or expired'}), 404
    
    file_info = temp_files[file_id]
    file_path = file_info['path']
    
    if not os.path.exists(file_path):
        # Clean up the record if file doesn't exist
        del temp_files[file_id]
        return jsonify({'error': 'Audio file not found'}), 404
    
    # @after_this_request
    # def remove_file(response):
    #     """Delete the file after sending it"""
    #     try:
    #         if os.path.exists(file_path):
    #             os.remove(file_path)
    #         if file_id in temp_files:
    #             del temp_files[file_id]
    #     except Exception as e:
    #         print(f"Error removing file {file_path}: {e}")
    #     return response
    
    return send_file(
        file_path,
        mimetype='audio/wav',
        as_attachment=False,
        download_name=file_info['filename']
    )

@app.route('/api/morse', methods=['POST'])
def convert_text_to_morse():
    """Convert text to morse code only (no audio)"""
    try:
        from morse import text_to_morse
        
        data = request.get_json()
        if not data or 'text' not in data:
            return jsonify({'error': 'Text field is required'}), 400
        
        text = data['text'].strip()
        print("+"*40)
        print(text)
        print("+"*40)
        if not text:
            return jsonify({'error': 'Text cannot be empty'}), 400
        
        morse_code = text_to_morse(text)
        
        return jsonify({
            'success': True,
            'text': text,
            'morse_code': morse_code
        })
        
    except Exception as e:
        return jsonify({'error': f'Failed to convert text: {str(e)}'}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Check dependencies on startup
    if not check_dependencies():
        print("Warning: Audio dependencies not available. Some features may not work.")
    
    print("Morse Code API Server")
    print("=" * 30)
    print("Endpoints:")
    print("  GET  /api/health")
    print("  POST /api/convert (text -> morse + audio)")
    print("  POST /api/morse (text -> morse only)")
    print("  GET  /api/audio/<file_id>")
    print()
    print("Starting server on http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)