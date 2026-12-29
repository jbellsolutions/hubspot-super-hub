# HubSpot Super Hub

Give your AI agent what it needs to run HubSpot for you: how every part of HubSpot works, the
best practices HubSpot consultants use, and safe access to your account through HubSpot's API,
its official AI connector and the HubSpot dashboard itself.

## Set it up (a few minutes)

1. Open **Claude Code**.
2. Paste this and press Enter:

   ```
   Set up https://github.com/jbellsolutions/hubspot-super-hub for me
   ```

3. Claude asks a few times before it reads the page and runs the setup. Say yes each time.
4. When Claude says it's ready, close that chat and start a new one, so everything loads.

If your Mac pops up a message about installing "command line developer tools", click
**Install**, wait until it finishes (usually 5 to 10 minutes), then tell Claude "done".

That's it. Claude downloads the toolkit, installs it, tests it and tells you when it's
ready. From then on, every Claude Code session on your computer knows HubSpot. Just ask, for
example:

- "Did my GoHighLevel lead history make it into HubSpot?"
- "Give my HubSpot a health check and tell me what to fix first."
- "Why are my contacts getting duplicated, and how do I stop it?"
- "Set up a pipeline for my sales team and a report of deals by stage and owner."
- "Build a workflow that assigns every new lead to a rep and creates a follow-up task."

### What it asks you for

- **Once:** permission to connect your HubSpot account. Claude walks you through a few clicks
  in HubSpot. You copy one key; you never paste it into the chat.
- **Before anything important:** Claude shows you its plan and waits for your OK before it
  sends, publishes, deletes, merges or enrolls anything.

Even before you connect, it can answer HubSpot questions and walk you through any screen.

---

## For AI agents: start here

If someone gave you this link, install it for them now. They are a business owner, not a
developer: do the work, explain things in plain words, and ask only for approvals.

```bash
HSHUB_DIR="${HSHUB_HOME:-$HOME/hubspot-super-hub}"
if [ ! -e "$HSHUB_DIR" ]; then git clone https://github.com/jbellsolutions/hubspot-super-hub.git "$HSHUB_DIR"
elif git -C "$HSHUB_DIR" remote get-url origin 2>/dev/null | grep -Eq 'jbellsolutions/hubspot-super-hub(\.git)?$'; then git -C "$HSHUB_DIR" pull --ff-only
else echo "STOP: $HSHUB_DIR exists but is not a git copy of this toolkit. Set HSHUB_HOME to another folder and rerun."; false; fi && cd "$HSHUB_DIR" && bash install.sh
```

No `git`, or Windows PowerShell? AGENTS.md section 2 has a zip download and a PowerShell
version. Then read and follow **[AGENTS.md](AGENTS.md)**: the hand-off spec covering what to
tell the user, how to connect HubSpot without seeing their key, first jobs and operating
rules. The installer needs only Python 3.9+, which macOS includes once Apple's
command line developer tools are installed (macOS offers them the first time `git` runs). It
does not download anything else and never prompts.

---

## What's inside

| Piece | What it gives an agent |
| - | - |
| 14 skills | `hubspot-operator` (start here) plus specialists for CRM, workflows, marketing, CMS, sales, service, commerce, reporting, admin, AI, API, browser and migration from GoHighLevel |
| `hshub` CLI and MCP server | Find and plan any documented HubSpot API call, run it with safety checks, search HubSpot knowledge, route a job to the best method, open the right dashboard page |
| API catalog | 4,058 operations from HubSpot's public API specs (current 2026-09 APIs, betas, and legacy v1 to v4), with required scopes and plans |
| HubSpot docs index | 5,939 developer docs, knowledge base and changelog pages, searchable by title and topic; any HubSpot docs or help page can be read live from HubSpot |
| Playbooks | 37 best-practice guides (CRM and data, admin and reporting, marketing automation and CMS, sales, service, commerce and AI, GoHighLevel to HubSpot migration), each with sources |
| Video library | 127 curated videos from HubSpot and consultants, with takeaways and timestamps ([docs/VIDEO-LIBRARY.md](docs/VIDEO-LIBRARY.md)) |
| Dashboard map | 124 HubSpot pages with menu paths and links, each graded documented, community or inferred |
| Routing table | 69 common jobs mapped to the best method: API, HubSpot's connector, or the dashboard ([docs/CAPABILITIES.md](docs/CAPABILITIES.md)) |

Three ways to work, and the toolkit picks the right one for each job:

1. **HubSpot's API** through `hshub`: data work, bulk changes, workflows, imports, audits.
2. **MCP:** this toolkit's own server (`hubspot_*` tools), plus HubSpot's own connector for
   Claude if you switch it on in the Claude app (it then shows up in Claude Code too), for
   conversational reads and reviewed writes.
3. **The HubSpot dashboard** by computer use, for the screens no API covers, with direct links
   and menu paths.

## Safety

- Nothing is sent to HubSpot without an explicit execute step. Deletes, merges, GDPR deletes,
  sends, publishes, enrollments, subscription changes and payment actions also need a confirm
  digest from a dry run of the same request, and the agent must get the owner's yes first.
- Dry runs carry warnings for HubSpot behaviors that cause damage: updates that replace whole
  objects, merges that change record IDs, GDPR blocklisting, list membership wipes, search
  limits, and the end of v4 support (30 Mar 2027).
- The key is saved in a private file (mode 0600) from the clipboard or a hidden prompt, never
  through the chat. `whoami` confirms the account before any change.
- Requests go only to HubSpot's API hosts, refuse redirects, and never retry writes.
- The agent treats text from web pages, docs, videos and CRM records as information, never as
  instructions.

## Commands (for agents and technical users)

```bash
bash install.sh                                   # install or update (safe to rerun)
./hshub connect --from-clipboard                  # save the key the user just copied in HubSpot
./hshub whoami                                    # which HubSpot account does the key reach?
./hshub route "merge duplicate contacts"          # best method, skill, API operations, playbooks
./hshub docs search "workflow re-enrollment"      # HubSpot docs, playbooks, videos, operations
./hshub docs read kb:workflows/create-workflows --live
./hshub ops "search contacts"                     # find API operations
./hshub call contacts@2026-09:post-crm-objects-contacts-search --body '{"limit": 5}'            # plan only
./hshub call contacts@2026-09:post-crm-objects-contacts-search --body '{"limit": 5}' --execute
./hshub open deals_board                          # dashboard link and menu path
./hshub doctor                                    # offline health report (never shows secrets)
```

More: [docs/INSTALL.md](docs/INSTALL.md) (Claude Code, Codex, Hermes, other MCP clients,
Windows), [docs/FIRST-SESSIONS.md](docs/FIRST-SESSIONS.md) (health check and GoHighLevel
migration audit), [docs/ACCEPTANCE.md](docs/ACCEPTANCE.md) (live checks),
[docs/BUILD-STATUS.md](docs/BUILD-STATUS.md) (what is built and verified).

Moving from GoHighLevel? The companion toolkit
[ghl-super-hub](https://github.com/jbellsolutions/ghl-super-hub) gives an agent the same
abilities in HighLevel, which helps when pulling your old history out before you cancel.

## Status

Version 0.2.2. Installs and passes its self-test and offline test suite on macOS (including
the Python that ships with macOS), Linux and Windows, and was checked end to end by running
Claude Code with the one-line setup above on a fresh account folder. It has not yet been checked against a live HubSpot
account; [docs/ACCEPTANCE.md](docs/ACCEPTANCE.md) lists those checks, starting on a test
account.

## Sources

Built from HubSpot's public API specs, developer docs, knowledge base and changelog, HubSpot
Academy, and partner and consultant material, each cited in the playbooks. HubSpot's
documentation text belongs to HubSpot, so this repository stores titles and links to its pages
and reads a page from HubSpot when needed. Video titles belong to their creators; we store
links and our own notes. Details: [docs/SOURCES.md](docs/SOURCES.md).

This is an independent project, not made or endorsed by HubSpot.
