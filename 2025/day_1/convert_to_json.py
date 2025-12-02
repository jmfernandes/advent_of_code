#!/usr/bin/env python3
"""
Convert data.txt to input.json

Reads spin commands from data.txt (one per line) and converts them
to a JSON array format for use with spin_dial.py
"""

import json
from pathlib import Path


def convert_txt_to_json(input_file, output_file):
    """
    Convert text file with one command per line to JSON array.

    Args:
        input_file (str or Path): Path to input text file
        output_file (str or Path): Path to output JSON file
    """
    # Read all lines from the text file
    with open(input_file, 'r') as f:
        commands = [line.strip() for line in f if line.strip()]

    # Write as JSON array
    with open(output_file, 'w') as f:
        json.dump(commands, f, indent=2)

    print(f"Converted {len(commands)} commands from {input_file} to {output_file}")


def main():
    # File paths
    script_dir = Path(__file__).parent
    input_file = script_dir / 'data.txt'
    output_file = script_dir / 'input.json'

    # Convert
    convert_txt_to_json(input_file, output_file)


if __name__ == "__main__":
    main()
