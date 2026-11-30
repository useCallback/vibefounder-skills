# Install

Pack names: `ideas-validation`, `product-launch`, `growth-pricing`, `sales`, `fundraising`, `team`, `operating`, `us-legal`.

Skills are plain Markdown with no executable code. You do not need Python. Optional [calculators](CALCULATORS.md) are separate and never installed with the skills.

| Agent | Easiest way | Folder |
|---|---|---|
| Claude Code | Plugin or `npx skills add useCallback/vibefounder-skills -a claude-code -g` | `~/.claude/skills/` |
| Claude (web, desktop) | Upload ZIP | Skills settings |
| ChatGPT | Upload ZIP | Skills page |
| Codex | `npx skills add useCallback/vibefounder-skills -a codex -g` | `~/.agents/skills/` |
| Hermes Agent | `npx skills add useCallback/vibefounder-skills -a hermes-agent -g` | `~/.hermes/skills/` |
| OpenClaw | `npx skills add useCallback/vibefounder-skills -a openclaw -g` | `~/.openclaw/skills/` |
| Cursor | `npx skills add useCallback/vibefounder-skills -a cursor -g` | `~/.cursor/skills/` |
| Gemini CLI | `npx skills add useCallback/vibefounder-skills -a gemini-cli -g` | `~/.gemini/skills/` |
| OpenCode | `npx skills add useCallback/vibefounder-skills -a opencode -g` | `~/.config/opencode/skills/` |
| Others | `npx skills add useCallback/vibefounder-skills` and choose | see [skills CLI agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) |

`-g` installs for your user. Leave it out to install in the current project. Add `--copy` if symbolic links are a problem, which is common on Windows. Install one skill with `--skill modeling-runway`. The skills CLI is a third-party tool by Vercel.

## Claude Code plugin

```
/plugin marketplace add useCallback/vibefounder-skills
/plugin install vibefounder-ideas-validation@vibefounder
/plugin install vibefounder-product-launch@vibefounder
/plugin install vibefounder-growth-pricing@vibefounder
/plugin install vibefounder-sales@vibefounder
/plugin install vibefounder-fundraising@vibefounder
/plugin install vibefounder-team@vibefounder
/plugin install vibefounder-operating@vibefounder
/plugin install vibefounder-us-legal@vibefounder
```

Choose only the packs you need. On Claude Code 2.1.275 or later, one step also works: `/plugin install vibefounder-sales --marketplace useCallback/vibefounder-skills`. Update with `/plugin marketplace update vibefounder`.

## Claude web and desktop

1. Download a ZIP for one skill from the [latest release](https://github.com/useCallback/vibefounder-skills/releases/latest). Each pack's download contains individual skill ZIPs.
2. Open Settings and find Skills. Menu names vary by plan and version.
3. Upload the ZIP and switch the skill on.

## ChatGPT

1. Download a skill ZIP as above.
2. Open **Skills**, then **Create**, then **Upload from your computer**.
3. Wait for ChatGPT's scan to finish, then start a new chat.

Availability depends on your plan and workspace settings. See [OpenAI's guide](https://help.openai.com/en/articles/20001066).

**No Skills option?** Open the skill's `SKILL.md`, paste it into a chat or a project's instructions, and ask your question.

## Python installer

```bash
git clone https://github.com/useCallback/vibefounder-skills
cd vibefounder-skills
python install.py --list
python install.py --agent openclaw                  # everything
python install.py --agent hermes --pack sales       # one pack
python install.py --dir ./my-agent/skills --skill running-customer-discovery
python install.py --agent openclaw --uninstall
```

Agents: `claude`, `codex`, `hermes`, `openclaw`, `cursor`, `gemini`, `opencode`. The installer itself is an optional Python script; copying folders by hand does the same. It never replaces a folder it did not create unless you use `--force`. On Windows, use `py` if `python` is not found.

## Manual

Copy any folder from `skills/` into your agent's skills folder. Keep the folder name and its contents together.

## Check it worked

Start a new session and ask: "Which founder skills do you have?" Then try: "My startup has $400k, spends $45k a month and makes $6k growing 8%. Are we default alive?"

## Troubleshooting

| Problem | Try |
|---|---|
| Skill not found | New session; check that `SKILL.md` is directly inside the skill folder |
| Wrong skill used | Name it, or install fewer packs |
| Calculation looks wrong | Ask for every step and a second method, or use a spreadsheet |
| Windows link error | Add `--copy`, or use `install.py` |
