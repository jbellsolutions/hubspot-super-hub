# Install HubSpot Super Hub for me

Follow [AGENTS.md](AGENTS.md). In short:

1. Clone `https://github.com/jbellsolutions/hubspot-super-hub.git` into `~/hubspot-super-hub`
   (or pull if that folder is already a copy of it; if it holds anything else, use another folder) and run `bash install.sh` (Windows: `py -3 install.py`).
   It needs only Python 3.9+, makes no network calls, shows no prompts, installs the skills and
   registers the MCP server with Claude Code.
2. Check that the report says `Self-test: passed`, then tell me in plain words that it is ready.
3. Connect my HubSpot account only when a task needs it, the way AGENTS.md section 4
   describes. Never ask me to paste a key into the chat.
4. Do not install HubSpot's Agent CLI, run `npx` installers or use sudo without my yes.
