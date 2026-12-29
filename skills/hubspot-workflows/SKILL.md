---
name: hubspot-workflows
description: Audit, design, build, change, enroll records in and troubleshoot HubSpot workflows in both builders - the legacy workflows tool and the Agent Hub builder - through the v4 flows API, the 2027-03-beta Workflows and workflow runs APIs, and the dashboard. Use for automation design, speed-to-lead and nurture recipes, enrollment and workflow safety.
---

# hubspot-workflows

Read the [workflow rules](references/guide.md) first, then the [field notes](references/field-notes.md). Package location: [installation](references/installation.md). Recipes: `hshub docs read playbook:marketing-automation-cms/workflow-recipes`. API detail: `docs/research/workflows-v4.md` in the repository.

First find out which builder a workflow lives in. Legacy workflows (Automation > Workflows) are reachable through the v4 flows API, which becomes unsupported on 30 Mar 2027. Agent Hub workflows (Agents > Agent Hub > Workflows) use the 2027-03-beta Workflows API, which cannot see legacy workflows until they are migrated. The 2026-09 release has no workflow API.

Every workflow is created OFF, checked in the UI, tested on one record and turned on only with the owner's yes. Updates are full replaces: GET first, keep a JSON backup, send everything back with the newest `revisionId`, then GET and diff. Enrollment, publishing and turning on are external actions: they email, text, enroll in sequences and call webhooks for real.
