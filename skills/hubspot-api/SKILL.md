---
name: hubspot-api
description: Call HubSpot's documented REST API safely through hshub (CLI) or the hubspot_* MCP tools. Use for request mechanics, auth and scopes, API versions and sunsets, rate and search limits, batch, associations, pagination and error handling.
---

# hubspot-api

Find the operation, inspect it, plan it, then send it:

```bash
hshub ops "search contacts"                     # latest track by default; --version beta|legacy|all
hshub schema contacts@2026-09:post-crm-objects-contacts-search
hshub call contacts@2026-09:post-crm-objects-contacts-search --body @/abs/search.json          # plan only
hshub call contacts@2026-09:post-crm-objects-contacts-search --body @/abs/search.json --execute
```

Operation IDs are `DOMAIN@VERSION:METHOD-PATH`. Search first; never guess an ID or a path. Destructive operations (delete, archive, merge, GDPR delete, purge) and external ones (send, publish, schedule, enroll, message a customer, change subscription status, contract and payment actions) also need `--confirm DIGEST` from the dry run of the identical request. Read the plan's `cautions` before executing. MCP `hubspot_call` takes the same fields with `execute: true`.

Read [API execution](references/guide.md) for auth, retries and errors, [limits and versions](references/limits-and-versions.md) before bulk work or anything on v1 to v4, and [recipes](references/recipes.md) for the common jobs (find by email, upsert, associate, log activity, page past 10,000 search results).
