#!/usr/bin/env bash

set -euo pipefail

usage() {
    echo "Usage: $0 <problem-name>" >&2
}

if [[ $# -ne 1 || -z "$1" ]]; then
    usage
    exit 2
fi

problem_name=$1

# The argument is used as a single directory and filename component.
if [[ "$problem_name" == "." || "$problem_name" == ".." || "$problem_name" == */* ]]; then
    echo "Error: problem name must not contain a path separator or be '.'/'..'." >&2
    exit 2
fi

script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
problem_dir="$script_dir/problems/$problem_name"

if [[ -e "$problem_dir" ]]; then
    echo "Error: '$problem_dir' already exists; no files were changed." >&2
    exit 1
fi

mkdir -p -- "$problem_dir"
touch -- \
    "$problem_dir/$problem_name.md" \
    "$problem_dir/step1.py" \
    "$problem_dir/step2.py" \
    "$problem_dir/step3.py"

echo "Created $problem_dir"
