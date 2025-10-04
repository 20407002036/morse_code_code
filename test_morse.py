#!/usr/bin/python3

"""
Simple test script to demonstrate morse code audio generation
"""

def test_without_audio():
    """Test the morse code conversion without audio dependencies"""
    from morse import text_to_morse
    
    test_phrases = [
        "HELLO WORLD",
        "SOS",
        "PYTHON",
        "123 ABC"
    ]
    
    print("Testing Morse Code Conversion:")
    print("=" * 40)
    
    for phrase in test_phrases:
        morse = text_to_morse(phrase)
        print(f"Text: {phrase}")
        print(f"Morse: {morse}")
        print("-" * 40)

def test_with_audio():
    """Test the audio generation if dependencies are available"""
    try:
        from morse_audio import text_to_audio, check_dependencies
        
        if not check_dependencies():
            print("Audio dependencies not available. Install with:")
            print("pip install pydub")
            return False
        
        print("\nTesting Audio Generation:")
        print("=" * 40)
        
        # Generate audio for "SOS"
        morse_code, audio_file = text_to_audio("SOS", "test_sos.wav")
        print(f"Generated audio file: {audio_file}")
        print(f"Morse code: {morse_code}")
        
        return True
        
    except ImportError:
        print("morse_audio module not available")
        return False

if __name__ == "__main__":
    # Test morse code conversion (always works)
    test_without_audio()
    
    # Test audio generation (only if dependencies available)
    test_with_audio()