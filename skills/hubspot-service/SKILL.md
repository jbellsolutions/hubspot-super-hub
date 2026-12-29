---
name: hubspot-service
description: Run HubSpot customer service - tickets and ticket pipelines, help desk and inbox conversations, knowledge base articles, feedback surveys, chatflows, the support portal (formerly customer portal), SLAs, routing and operating hours, and the Customer Agent. Use for support operations, ticket hygiene and customer-facing help content.
---

# hubspot-service

Read the [service rules](references/guide.md) first, then the [field notes](references/field-notes.md). Package location: [installation](references/installation.md).

Customer-facing by default: replying, closing tickets (which can send surveys), status changes that send email, publishing knowledge base articles and portal changes all reach customers. Draft replies and articles; a human sends and publishes. `hshub` asks for the dry-run digest on message and publish calls.

Bulk ticket changes need a reviewed list and approval, because SLA, survey and notification workflows fire on status changes. Safety issues always go to a human.
