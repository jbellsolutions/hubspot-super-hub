---
name: hubspot-sales
description: Run HubSpot sales work - deals and deal pipelines day to day, leads and prospecting, lead routing and speed to lead, setter-to-closer handoffs, sequences and one-to-one sales email, meetings and scheduling links, calls and phone numbers, tasks, queues and playbooks, sales templates and snippets, and forecast hygiene. Use for rep workflows and sales data in HubSpot.
---

# hubspot-sales

Read the [sales rules](references/guide.md) first, then the [field notes](references/field-notes.md). Package location: [installation](references/installation.md). Videos: `hshub videos --area sales-service-commerce-ai`.

Before writing, read the pipeline (stage IDs, probabilities, closed won and lost stages), the active owners and their seats, and the workflows that fire on deal stage or lead creation. Moving a deal stage, closing a deal, enrolling a sequence or booking a meeting reaches customers or changes revenue: get the owner's yes on the exact list.

HubSpot documents the sequences API for user-level apps only, so a service key cannot enroll contacts through REST, and the user needs a Sales or Service Hub Professional or Enterprise seat; with a rep signed in, HubSpot's remote MCP (`manage_sequence_enrollments`) acts as that rep. There is no unenroll endpoint.
