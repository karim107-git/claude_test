#!/usr/bin/env python3
import json
import re
import sys

STOP_WORDS = {
    "the", "a", "an", "and", "or", "of", "to", "in", "is", "it", "on",
    "for", "with", "as", "this", "that", "be", "are", "was", "were",
}


def main():
    if len(sys.argv) < 2:
        print("Usage: word_count.py <file>", file=sys.stderr)
        sys.exit(1)

    try:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error reading {sys.argv[1]}: {e}", file=sys.stderr)
        sys.exit(1)

    lines = text.splitlines()
    words = text.split()

    freq = {}
    for word in words:
        key = re.sub(r"[^a-z0-9']", "", word.lower())
        if not key or key in STOP_WORDS:
            continue
        freq[key] = freq.get(key, 0) + 1

    top_words = [
        {"word": word, "count": count}
        for word, count in sorted(freq.items(), key=lambda kv: kv[1], reverse=True)[:5]
    ]

    print(json.dumps({
        "lines": len(lines),
        "words": len(words),
        "characters": len(text),
        "topWords": top_words,
    }, indent=2))


if __name__ == "__main__":
    main()
