# Text-SI: Text Symbol Indexer

A lightweight CLI tool that converts text into compact symbol codes and back, simulating an assembly-like lookup table for natural language.

## Features

- **Encode**: Converts words to unique, short alphanumeric codes (Base36).
- **Decode**: Reconstructs the original text from codes.
- **Persistent Dictionary**: Automatically builds and saves a local dictionary (`dictionary.json`) of word-to-code mappings.
- **Offline Capable**: Works entirely locally without internet.

## Usage

### 1. Encode Text

Convert a sentence into codes. New words are automatically added to the dictionary.

```bash
python3 text_si.py encode "hello world this is a test"
# Output: #1 #2 #3 #4 #5 #6
```

### 2. Decode Text

Convert codes back to the original text.

```bash
python3 text_si.py decode "#1 #6 #2"
# Output: hello test world
```

### 3. Check Stats

See how many words are in your dictionary.

```bash
python3 text_si.py stats
# Output:
# Total words in dictionary: 6
# Next ID: 7
```

## How it Works

- The tool maintains a `dictionary.json` file.
- Each unique word is assigned a sequential ID.
- IDs are converted to Base36 (0-9, A-Z) to keep them short.
- The `dictionary.json` file can be shared between devices to allow offline communication using only the short codes.

## Requirements

- Python 3.x
