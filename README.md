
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

## GitHub Actions integration

`.github/workflows/claude.yml` and `.github/workflows/claude-code-review.yml` are set up so `@claude` can respond to issue/PR mentions and automatically review new PRs. This repo was configured manually (rather than via `/install-github-app`, which requires an interactive session and an authenticated `gh` CLI):

1. Install the [Claude GitHub App](https://github.com/apps/claude) on `karim107-git/claude_test`.
2. Add a repo secret named `ANTHROPIC_API_KEY` (Settings → Secrets and variables → Actions) with a valid Anthropic API key, or `CLAUDE_CODE_OAUTH_TOKEN` if using a long-lived OAuth token instead (update the workflow files' `anthropic_api_key` line to `claude_code_oauth_token` if so).
3. Push these workflow files to GitHub (they only take effect on the default branch or in a PR that modifies them).


