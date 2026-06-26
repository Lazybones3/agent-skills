#!/usr/bin/env python3
import argparse
import re
from pathlib import Path


def process_srt_to_txt(input_path: Path):
    # Step 1: Read SRT
    srt_content = input_path.read_text()
    lines = srt_content.splitlines()

    # Step 2: Extract text lines (skip numbers, timestamps, empty lines)
    text_parts = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if re.match(r'^\d+$', stripped):  # Skip line numbers
            continue
        if re.match(r'^\d{2}:\d{2}:\d{2},\d{3} --> \d{2}:\d{2}:\d{2},\d{3}$', stripped):  # Skip timestamps
            continue
        # Step 3: Remove artifacts: [text], (text), speaker:
        cleaned_line = stripped
        # Remove speaker tags (like JOHN:)
        cleaned_line = re.sub(r'^[A-Z][a-zA-Z0-9_]*:', '', cleaned_line)
        # Remove [text] and (text)
        cleaned_line = re.sub(r'\[.*?\]', '', cleaned_line)
        cleaned_line = re.sub(r'\(.*?\)', '', cleaned_line)
        cleaned_line = cleaned_line.strip()
        if cleaned_line:
            text_parts.append(cleaned_line)

    # Step 4: Merge into a single text block with single spaces
    merged_text = ' '.join(text_parts)

    # Step 5: Normalize whitespace
    merged_text = re.sub(r'\s+', ' ', merged_text).strip()

    # Step 6: Split into sentences (keep one per line)
    # Regex to split at sentence endings (. ! ?) but keep the punctuation
    sentences = []
    # Split on (?<=[.!?])\s+
    parts = re.split(r'(?<=[.!?])\s+', merged_text)
    for part in parts:
        if part:
            # Fix casing: convert to lowercase first, then capitalize first letter of each sentence
            lower_part = part.lower()
            # Capitalize first letter
            capitalized = lower_part[0].upper() + lower_part[1:]
            # Ensure single space after punctuation
            capitalized = re.sub(r'([.!?])([^\s])', r'\1 \2', capitalized)
            sentences.append(capitalized)

    # Step 7: Capitalize "I" anywhere it appears
    final_sentences = []
    for sent in sentences:
        # Replace "i" with "I"
        fixed = re.sub(r'\bi\b', 'I', sent)
        final_sentences.append(fixed)

    # Step 8: Create output directory if not exists
    output_dir = Path("./output")
    output_dir.mkdir(exist_ok=True)

    # Step 9: Generate output file name
    output_file = output_dir / f"{input_path.stem}.txt"
    output_file.write_text('\n'.join(final_sentences) + '\n')
    print(f"Processed text saved to {output_file}")
    return output_file


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process SRT files to text.")
    parser.add_argument("input", type=str, help="Path to the SRT file.")
    args = parser.parse_args()
    input_path = Path(args.input)
    process_srt_to_txt(input_path)
