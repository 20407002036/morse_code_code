#!/usr/bin/python3

# Morse code dictionary
MORSE_CODE_DICT = {
    'A': '.-',    'B': '-...',  'C': '-.-.',  'D': '-..',
    'E': '.',     'F': '..-.',  'G': '--.',   'H': '....',
    'I': '..',    'J': '.---',  'K': '-.-',   'L': '.-..',
    'M': '--',    'N': '-.',    'O': '---',   'P': '.--.',
    'Q': '--.-',  'R': '.-.',   'S': '...',   'T': '-',
    'U': '..-',   'V': '...-',  'W': '.--',   'X': '-..-',
    'Y': '-.--',  'Z': '--..',
    '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..',
    '9': '----.', '0': '-----',
    ',': '--..--', '.': '.-.-.-', '?': '..--..', '/': '-..-.',
    '-': '-....-', '(': '-.--.',  ')': '-.--.-', ' ': '/'
}

def text_to_morse(text):
    text = text.upper()
    morse_list = []
    for char in text:
        if char in MORSE_CODE_DICT:
            morse_list.append(MORSE_CODE_DICT[char])
        else:
            morse_list.append('<?>')  # skip unknown characters
    return ' '.join(morse_list)

# Example usage
sentence = "HELLO WORLD @"
morse_result = text_to_morse(sentence)
print("Text:", sentence)
print("Morse Code:", morse_result)
