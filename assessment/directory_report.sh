#!/bin/bash

set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 <directory>"
    exit 1
fi

TARGET_DIR=$1

if [[ ! -d "$TARGET_DIR" ]]; then
    echo "Error: Directory does not exist."
    exit 1
fi

FILE_COUNT=$(find "$TARGET_DIR" -maxdepth 1 -type f | wc -l)

REPORT="directory_report.txt"

{
    echo "===== Directory Report ====="
    echo "Directory: $TARGET_DIR"
    echo "Total files: $FILE_COUNT"
    echo "Report generated successfully."
} > "$REPORT"

echo "Report created: $REPORT"
cat "$REPORT"
