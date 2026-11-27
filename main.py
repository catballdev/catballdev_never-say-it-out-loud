#!/usr/bin/env python3
"""Entry script for the make.fun "Never Say It Out Loud" competition.

Reads line.txt and writes its contents to entry.txt in the output directory.
The output directory is determined by the MAKEFUN_OUTPUT_DIR environment
variable, defaulting to /output. Created files are set to mode 0644.
"""
import os
from pathlib import Path

# Resolve line.txt relative to this script's own location
script_dir = Path(__file__).resolve().parent
line_path = script_dir / "line.txt"

with open(line_path, "rb") as f:
    content = f.read()

# Resolve output directory from environment, with sensible default
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Ensure the output directory exists (create parent dirs as needed)
os.makedirs(output_dir, exist_ok=True)

# Write to entry.txt with world-readable permissions (mode 0644)
output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "wb") as f:
    f.write(content)
os.chmod(output_path, 0o644)