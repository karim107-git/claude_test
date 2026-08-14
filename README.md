
# PJ3

Claude Code plugin.

## Structure

- `.claude-plugin/plugin.json` — plugin manifest (required)
- `skills/text-stats/` — skill that computes word/line/char counts and top words for a file, backed by `scripts/word_count.py` (Python — verified working)
- `commands/summarize.md` — `/summarize` slash command
- `agents/code-reviewer.md` — subagent for reviewing code changes
- `hooks/hooks.json` — PostToolUse hook that logs every Write/Edit to `edit-log.txt` via `scripts/log_edit.py` (Python — verified working)
- `.mcp.json` — filesystem MCP server (via `@modelcontextprotocol/server-filesystem`), scoped to the plugin root. **Requires Node.js/npx on PATH** — not currently present on this machine, so this entry is untested here; remove it if you don't need filesystem MCP access
- `scripts/` — helper scripts referenced by hooks/agents
- `src/` — source (if a build step is used)
- `dist/` — build output (if a build step is used)
- `docs/` — project documentation

## Local testing

```
claude --plugin-dir .
```

Try `/summarize <some text>`, ask "how many words are in <file>" to trigger `text-stats`, or edit a file and check `edit-log.txt`.


