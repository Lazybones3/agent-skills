---
name: subtitle-to-text
description: Use when users want to transform raw SRT subtitle files into clean, continuous prose optimized for Text-to-Speech (TTS) engines or human reading.
---

# Capabilities

- Timestamp Stripping: Identifies and removes all sequential index numbers and time codes (`00:00:00,000 --> 00:00:00,000`).
- Line Merger: Joins broken subtitle fragments into continuous paragraphs. But Keep only one complete sentence per line, don't have multiple sentences on the same line
- Casing Correction: Normalizes shouting (all-caps), fixes broken capitalization caused by line breaks, and enforces standard sentence-case formatting.
- Artifact Cleanup: Strips out sound effects in brackets (e.g., `[LAUGHTER]`, `(music playing)`) and speaker tags (e.g., `JOHN:`).

# Available Scripts
- **`scripts/subtitle_to_text.py`** — Processes input subtitle file into text.

# Script Usage
```bash
python3 scripts/subtitle_to_text.py user_data.srt
```

# Execution Steps

## 1. Extraction and Cleanup

- Scan the raw input text file.
- Delete all standalone line numbers.
- Delete all timeline indicators matching the `HH:MM:SS,mmm --> HH:MM:SS,mmm` format.
- Remove any atmospheric tags contained within brackets `[]` or parentheses `()`.
- Remove speaker identification tags preceding a colon.

## 2. Text Consolidation

- Merge text split across multiple lines into unified, single-space sentences.
- Condense multiple consecutive line breaks into standard sentence breaks based on logical pauses or topic shifts. Keep only one sentence per line.

## 3. Case and Grammar Rectification

- Convert text to lowercase.
- Capitalize the first letter of every new sentence.
- Capitalize proper nouns, acronyms, and the pronoun "I".
- Ensure a single space follows punctuation marks (periods, question marks, exclamation points).

## 4. File Management and Saving

- Verify the existence of an `./output` directory.
- Create the `./output` folder automatically if it does not exist.
- Generate a text file using the original SRT filename but with a `.txt` extension (e.g., `video_transcript.txt`).
- Save the cleaned, processed spoken text into the designated `./output` folder.

# Examples

## Example 1: Standard SRT Input

```
1
00:00:01,400 --> 00:00:03,500
WELCOME BACK EVERYONE.
TODAY WE ARE

2
00:00:03,600 --> 00:00:05,800
TALKING ABOUT QUANTUM
COMPUTING.

3
00:00:06,000 --> 00:00:07,200
[unintelligible]
```

## Example 1: Spoken Text Output

- File Location: `./output/lesson_one.txt`
- File Content:

```
Welcome back everyone. Today we are talking about quantum computing.
```

## Example 2: Complex Input with Speaker Tags

```
104
00:12:31,120 --> 00:12:34,000
SARAH: (laughs)
i think it's a disaster.

105
00:12:34,100 --> 00:12:35,900
MARK: Really? I disagree completely.
```

## Example 2: Spoken Text Output

- File Location: `./output/interview.txt`
- File Content:

```
I think it's a disaster. Really? I disagree completely.
```