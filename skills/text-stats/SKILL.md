---
name: text-stats
description: Compute word count, line count, character count, and most frequent words for a text or code file. Use when the user asks for stats/analysis about a file's content (word count, line count, most frequent words).
---

Given a target file path (ask the user if it's ambiguous which file they mean):

1. Run:
   ```
   python "${CLAUDE_PLUGIN_ROOT}/skills/text-stats/scripts/word_count.py" "<file>"
   ```
2. The script prints JSON with `lines`, `words`, `characters`, and `topWords` (the 5 most frequent non-stopword tokens with counts).
3. Report the results as a short readable summary, not raw JSON.
