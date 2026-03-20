import json
import os
import argparse
import sys

# File path for the dictionary
DICT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dictionary.json")

class TextSiEncoder:
    def __init__(self, dict_path=DICT_FILE):
        self.dict_path = dict_path
        self.word_to_code = {}
        self.code_to_word = {}
        self.next_id = 1
        self.load_dictionary()

    def load_dictionary(self):
        if os.path.exists(self.dict_path):
            try:
                with open(self.dict_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.word_to_code = data.get("word_to_code", {})
                    self.code_to_word = data.get("code_to_word", {})
                    self.next_id = data.get("next_id", 1)
            except json.JSONDecodeError:
                print(f"Error reading {self.dict_path}, starting fresh.")

    def save_dictionary(self):
        data = {
            "word_to_code": self.word_to_code,
            "code_to_word": self.code_to_word,
            "next_id": self.next_id
        }
        with open(self.dict_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)

    def _generate_code(self, id_num):
        # Convert integer ID to a compact base-36 representation (0-9, A-Z)
        # or just a simple hex code for now to look like "assembly"
        # Let's use a custom prefix like '$' or just hex.
        # User asked for "bunch of numbers and symbols".
        # Let's try Base36: 0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ
        chars = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        
        if id_num == 0:
            return chars[0]
        
        code = ''
        target = id_num
        while target > 0:
            target, rem = divmod(target, 36)
            code = chars[rem] + code
            
        return f"#{code}"

    def encode(self, text):
        words = text.split()
        encoded_words = []
        
        for word in words:
            # simple normalization (lowercase, strip punctuation could affect meaning)
            # keeping exact words for now
            clean_word = word 
            
            if clean_word not in self.word_to_code:
                # Add new word to dictionary
                new_code = self._generate_code(self.next_id)
                self.word_to_code[clean_word] = new_code
                self.code_to_word[new_code] = clean_word
                self.next_id += 1
                self.save_dictionary()
            
            encoded_words.append(self.word_to_code[clean_word])
            
        return " ".join(encoded_words)

    def decode(self, code_string):
        codes = code_string.split()
        decoded_words = []
        
        for code in codes:
            if code in self.code_to_word:
                decoded_words.append(self.code_to_word[code])
            else:
                decoded_words.append(f"[UNKNOWN:{code}]")
                
        return " ".join(decoded_words)

def main():
    parser = argparse.ArgumentParser(description="Text-SI: Text to Symbol/Code Converter")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Encode command
    encode_parser = subparsers.add_parser("encode", help="Convert text to codes")
    encode_parser.add_argument("text", help="Text to encode")

    # Decode command
    decode_parser = subparsers.add_parser("decode", help="Convert codes back to text")
    decode_parser.add_argument("code", help="Code string to decode")

    # Stats command
    stats_parser = subparsers.add_parser("stats", help="Show dictionary stats")

    args = parser.parse_args()
    
    encoder = TextSiEncoder()

    if args.command == "encode":
        result = encoder.encode(args.text)
        print(f"Encoded: {result}")
        
    elif args.command == "decode":
        result = encoder.decode(args.code)
        print(f"Decoded: {result}")

    elif args.command == "stats":
        print(f"Total words in dictionary: {len(encoder.word_to_code)}")
        print(f"Next ID: {encoder.next_id}")
        
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
