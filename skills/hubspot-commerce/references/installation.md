# Package location

`hshub` is this toolkit's CLI and MCP server. The installer (`bash install.sh`, or
`py -3 install.py` on Windows) rewrites this file in each installed skill with the exact
full path on this computer. Without that, find it in this order:

1. `~/hubspot-super-hub/hshub` (the default install folder; Windows:
   `py -3 ~/hubspot-super-hub/hshub.py`).
2. `hshub` on PATH (`bash install.sh --link` puts it at `~/.local/bin/hshub`).
3. Installed as a Claude plugin: the plugin root is two directories above this skill folder;
   run `<plugin-root>/hshub`.
4. A source checkout: `./hshub` at the repository root.

The MCP server is the same program with the argument `mcp`; the installer registers it with
Claude Code as `hubspot-super-hub`. Its tools are named `hubspot_*` (`hubspot_operations`,
`hubspot_schema`, `hubspot_call`, `hubspot_docs_search`, `hubspot_dashboard`, `hubspot_route`
and so on). HubSpot's own remote MCP server is a different server with different tool names
(`search_crm_objects`, `manage_crm_objects` ...); see the hubspot-operator skill's surfaces
reference.

Credentials: the user creates a service key (Development > Keys > Service keys), clicks Copy,
and `hshub connect --from-clipboard` saves it to `~/.config/hubspot-super-hub/credentials.env`
(mode 0600), clears the clipboard and checks the account. In a terminal, `hshub connect` uses a
hidden prompt instead. `HSHUB_TOKEN` and `HSHUB_PORTAL_ID` in the environment also work, and
`--env-file /secure/client.env` (or `HSHUB_ENV_FILE`) selects one client per file; a client
file never inherits the parent environment's token. Never ask for a token in chat and never
pass one as a command argument.

Installing proves nothing about an account: `hshub doctor` checks configuration offline,
`hshub whoami` proves which portal the token reaches. For setup and first-run steps follow
`AGENTS.md` at the repository root. HubSpot's own Agent CLI (`hubspot`) and any `npx` skill
installer are outside code: install them only after the account owner says yes.
