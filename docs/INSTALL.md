# Install

The quick way: paste `Set up https://github.com/jbellsolutions/hubspot-super-hub for me` into
Claude Code. The agent follows [AGENTS.md](../AGENTS.md). Everything below is the manual
version.

Requirements: Git (or a zip download) and Python 3.9 or newer with SQLite FTS5. That's the
`python3` that ships with macOS, any current Linux, or python.org on Windows. There are no pip
packages, no virtual environment and no other downloads.

```bash
git clone https://github.com/jbellsolutions/hubspot-super-hub.git ~/hubspot-super-hub
cd ~/hubspot-super-hub
bash install.sh                 # Windows PowerShell: py -3 install.py
```

`install.py` (which `install.sh` runs) builds the search index, copies the 14 skills into
`~/.claude/skills`, registers the MCP server with Claude Code (user scope) if the `claude`
command is found, and runs a self-test. It's safe to rerun after `git pull`, and it replaces
only skill folders it installed itself.

| Option | Effect |
| - | - |
| `--agent codex` / `hermes` / `none` | Skills go to `~/.codex/skills`, `~/.hermes/skills`, or nowhere |
| `--skills-dir DIR` | Skills go to a folder you choose |
| `--hubspot-mcp` | Explains how to add HubSpot's own connector (it is switched on in the Claude app) |
| `--no-mcp` | Skip the Claude Code MCP registration |
| `--link` | Put an `hshub` command in `~/.local/bin` |
| `--json` | Print only the JSON report |

## Connect a HubSpot account

1. In HubSpot: **Development > Keys > Service keys > Create service key**, with read scopes
   only to start. You need Super Admin or Developer tools access.
2. Click **Copy** next to the key, then run `./hshub connect --from-clipboard`. The key is
   saved to `~/.config/hubspot-super-hub/credentials.env` (mode 0600) and the clipboard is
   cleared. Then it checks which account the key reaches and saves that account's Hub ID and
   data-center host. The key is never printed.
3. `./hshub whoami` reports which account the key reaches at any time.

In a terminal you can use `./hshub connect` instead (hidden prompt). Several accounts: one
file each, saved with `--credentials-file` and selected per command with
`./hshub --env-file FILE ...`, or per MCP server with `HSHUB_ENV_FILE`. A selected file never
inherits another account's key.

## Claude Code

The installer handles it. To do it by hand:

```bash
claude mcp add -s user hubspot-super-hub -- ~/hubspot-super-hub/hshub mcp
```

HubSpot's own connector (optional) acts as the signed-in user. Switch it on in the Claude app
at https://claude.ai/directory/hubspot (paid Claude plan; a HubSpot Super Admin or a user with
App Marketplace Access); Claude Code then lists it as `claude.ai HubSpot`. Don't add
`https://mcp.hubspot.com` with `claude mcp add`: as of 28 Dec 2026 HubSpot's sign-in server has
no dynamic client registration (no `registration_endpoint` in
`https://mcp.hubspot.com/.well-known/oauth-authorization-server`), so the entry can't
authenticate. Other MCP clients need a custom connector: a Super Admin creates it at
Development > MCP Connectors and the client connects to `https://mcp.hubspot.com/` with that
connector's client ID and secret (in Claude Code: `claude mcp add --transport http --client-id ID
--client-secret --callback-port PORT ...`, with the matching localhost redirect URL). The
connector has no workflow, delete, merge, import or export tools; use `hshub` for those.

The repository also has a Claude Code plugin manifest (`.claude-plugin/`), so it can be added
as a plugin marketplace. The installer route above is the one agents use.

## Codex, Hermes and other MCP clients

```bash
bash install.sh --agent codex        # or --agent hermes, or --skills-dir DIR
```

Register a stdio MCP server with the CLI path the installer printed (normally
`~/hubspot-super-hub/hshub`) and argument `mcp`
(Windows: command `py`, arguments `-3 -X utf8 C:\path\to\hubspot-super-hub\hshub.py mcp`).
See `mcp.json` (replace the placeholder path).

## HubSpot docs

The search index lists 5,939 HubSpot pages: the developer docs, knowledge base and changelog.
For each it stores the title, link and plan requirements. HubSpot's text isn't
redistributed, so to read a page use `./hshub docs read ID --live`. That fetches the one page
from HubSpot's site with an honest user agent and keeps a private copy for 14 days. If
HubSpot's site asks for a browser check, open the page in a browser instead.

## HubSpot Agent CLI (optional)

HubSpot's beta `hubspot` CLI installs by piping a script to a shell, and its skills install
with `npx`. This toolkit doesn't install or need it, and it uses `HSHUB_TOKEN`, so the CLI's
`HUBSPOT_ACCESS_TOKEN` admin mode is never switched on by accident. Install it only if the
account owner wants it, ideally on a test account first.
