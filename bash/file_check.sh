#!/bin/bash
set -euo pipefail

if [[ $# -eq 0 ]]; then
    echo "Usage: $0 <filename>"
    exit 1
fi

file=$1

if [[ ! -f "$file" ]]; then
    echo "Error: File does not exist."
    exit 1
fi

size=$(stat -c%s -- "$file")
echo "File exists. Size: $size bytes."
