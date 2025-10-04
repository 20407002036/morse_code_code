#!/usr/bin/python3

from pydub import AudioSegment
from pydub.generators import Sine
import os
from morse import text_to_morse

def morse_to_audio(morse_code, output_path="morse_output.wav", frequency=700):
    """
    Convert Morse code string to audio file.
    
    Args:
        morse_code (str): Morse code string with dots, dashes, spaces, and slashes
        output_path (str): Path where the audio file will be saved
        frequency (int): Frequency of the tone in Hz (default: 700)
    
    Returns:
        str: Path to the generated audio file
    """
    
    # Morse timing (milliseconds) - following standard ratios
    dot_duration = 200  # ms
    dash_duration = dot_duration * 3  # 600ms
    intra_char_space = dot_duration  # 200ms between dots/dashes within same letter
    inter_char_space = dot_duration * 3  # 600ms between letters
    word_space = dot_duration * 7  # 1400ms between words
    
    # Start with empty audio segment
    audio = AudioSegment.silent(duration=0)
    
    # Process each symbol in the morse code
    for i, symbol in enumerate(morse_code):
        if symbol == ".":
            # Add dot tone
            audio += Sine(frequency).to_audio_segment(duration=dot_duration)
            # Add intra-character space (except at end of string)
            if i < len(morse_code) - 1 and morse_code[i + 1] not in [" ", "/"]:
                audio += AudioSegment.silent(duration=intra_char_space)
        
        elif symbol == "-":
            # Add dash tone
            audio += Sine(frequency).to_audio_segment(duration=dash_duration)
            # Add intra-character space (except at end of string)
            if i < len(morse_code) - 1 and morse_code[i + 1] not in [" ", "/"]:
                audio += AudioSegment.silent(duration=intra_char_space)
        
        elif symbol == " ":
            # Add inter-character space (between letters)
            audio += AudioSegment.silent(duration=inter_char_space)
        
        elif symbol == "/":
            # Add word space (between words)
            audio += AudioSegment.silent(duration=word_space)
    
    # Export to audio file
    audio.export(output_path, format="wav")
    return output_path

def text_to_audio(text, output_path="text_morse_output.wav", frequency=700):
    """
    Convert text directly to Morse code audio file.
    
    Args:
        text (str): Text to convert to Morse code audio
        output_path (str): Path where the audio file will be saved
        frequency (int): Frequency of the tone in Hz (default: 700)
    
    Returns:
        tuple: (morse_code_string, audio_file_path)
    """
    
    # Convert text to morse code using the existing function
    morse_code = text_to_morse(text)
    
    # Generate audio from morse code
    audio_file = morse_to_audio(morse_code, output_path, frequency)
    
    return morse_code, audio_file

def check_dependencies():
    """
    Check if required dependencies are installed.
    
    Returns:
        bool: True if all dependencies are available, False otherwise
    """
    try:
        import pydub
        from pydub.generators import Sine
        return True
    except ImportError as e:
        print(f"Missing dependency: {e}")
        print("Please install pydub: pip install pydub")
        print("Note: You may also need to install ffmpeg for audio processing")
        return False

if __name__ == "__main__":
    # Check dependencies first
    if not check_dependencies():
        exit(1)
    
    # Example usage
    print("Morse Code Audio Generator")
    print("-" * 30)
    
    # Get text input from user
    text_input = input("Enter text to convert to Morse audio (or press Enter for 'HELLO WORLD'): ").strip()
    if not text_input:
        text_input = "HELLO WORLD"
    
    # Get output filename
    output_file = input("Enter output filename (or press Enter for 'output.wav'): ").strip()
    if not output_file:
        output_file = "output.wav"
    
    # Ensure output directory exists
    output_dir = os.path.dirname(output_file) if os.path.dirname(output_file) else "."
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    try:
        # Convert text to morse audio
        morse_code, audio_path = text_to_audio(text_input, output_file)
        
        print(f"\nText: {text_input}")
        print(f"Morse Code: {morse_code}")
        print(f"Audio file created: {audio_path}")
        print(f"File size: {os.path.getsize(audio_path)} bytes")
        
    except Exception as e:
        print(f"Error generating audio: {e}")