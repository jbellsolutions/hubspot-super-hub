# Sharing

This toolkit comes in two forms:

- **Public:** `github.com/jbellsolutions/hubspot-super-hub`. Anyone can install it. It holds
  the code, skills, playbooks, video notes, API catalog, dashboard map, and titles and links
  for HubSpot's documentation pages. It doesn't contain HubSpot's documentation text or any
  private notes. Agents read HubSpot pages live when needed.
- **Owner's private copy:** the full working copy, kept private. It also includes an archive of
  HubSpot's documentation text for internal reference, the crawler that built it, and client
  notes. It is never made public, because its history contains that archive.

The public copy is generated from the private one with `scripts/export_public.py`. That script
writes a fresh folder without the archive or private files, then scans every file for private
names and secrets, and stops if it finds any. To publish an update, the owner exports to a new
folder, copies it over a clone of the public repository (keeping that clone's `.git`), reviews
the diff, and commits and pushes.

Credentials are never shared through the repository, chat or task records. Each person keeps
their own credentials file per HubSpot account (`~/.config/hubspot-super-hub/credentials.env`
or a file chosen with `--env-file`).
