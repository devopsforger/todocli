#!/bin/sh

DEFAULT_DIR="."
DEFAULT_OUTPUT="combined_sources.txt"

# CLI args
TARGET_DIR="${1:-$DEFAULT_DIR}"
OUTPUT_FILE="${2:-$DEFAULT_OUTPUT}"

# Validate directory
if [ ! -d "$TARGET_DIR" ]; then
  echo "Error: '$TARGET_DIR' is not a directory or does not exist."
  exit 1
fi

echo "Target directory: $TARGET_DIR"
echo "Output file: $OUTPUT_FILE"
echo ""

# Reset output file
rm -f "$OUTPUT_FILE"

# Find .py files cleanly
find "$TARGET_DIR" \
  -type f \
  \( -name "*.py" \) \
  ! -path "*/__pycache__/*" \
  ! -path "*/.venv/*" \
  | sort | while read -r file; do

  echo "==========================================" >> "$OUTPUT_FILE"
    echo "FILE: $file" >> "$OUTPUT_FILE"
    echo "==========================================" >> "$OUTPUT_FILE"
    echo "" >> "$OUTPUT_FILE"

    cat "$file" >> "$OUTPUT_FILE"

    echo "" >> "$OUTPUT_FILE"
    echo "" >> "$OUTPUT_FILE"
done

echo "Done. Combined sources written to $OUTPUT_FILE"