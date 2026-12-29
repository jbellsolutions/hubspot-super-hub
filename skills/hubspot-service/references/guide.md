# Service rules

Sources: the `service-tickets-helpdesk` and `knowledge-base-surveys-portal` playbooks, the
Breeze playbook for the Customer Agent, and HubSpot's docs in `hshub docs`.

## 1. Tickets

- Tickets are object 0-5 (`tickets@2026-09`). Ticket stages carry `metadata.ticketState`
  `OPEN` or `CLOSED`; read the pipeline before writing `hs_pipeline_stage`, and confirm the
  stage ID belongs to that ticket's pipeline.
- Keep separate pipelines for onboarding or installs and for support.
- After writes, read the ticket back and check associations to the contact and company.
- Bulk reassigning, closing old tickets or moving pipelines: reviewed list plus approval,
  since SLA, survey and notification workflows fire on status changes.

## 2. Help desk and conversations

- Read: HubSpot's remote MCP `search_conversations` and `get_conversation_channel_metadata`,
  or `conversations@2026-09` (threads, messages, original content).
- Sending a message (`...-threads-threadid-messages`, POST) reaches the customer: draft the
  reply, a human approves, then send. `hshub` treats it as external.

## 3. Knowledge base

- API: `knowledge-base@2027-03-beta` (beta): create, update, draft and push live. Articles
  are public and are read by AI agents too: draft, human review, then publish.
- Knowledge bases moved to new tools in 2026; articles not republished there by 26 Feb 2026
  went offline. Check what is live before planning.
- AI translations need a native speaker's review before publishing.

## 4. Feedback surveys

Surveys email customers: confirm recipients, delay and frequency before activating. Survey
responses are the feedback submissions object (0-19, `feedback-submissions@2026-09`, read).
A common pattern: detractor responses open a ticket automatically.

## 5. Support portal, SLAs, routing, chatflows

- The customer portal is now the support portal (Support space, plus a Billing space for
  invoices); it needs Service Hub Professional or Enterprise and a connected domain. Access
  groups and domain changes can expose data: approval, then test with a dummy contact.
- SLA goals, operating hours, channel connections and assignment rules are UI settings that
  change reporting and customer experience: change only on explicit instruction and record
  before and after values. SLAs should run on business hours.
- Chatflows and bots are built in the dashboard; preview test before turning on.
- Customer Agent: 50 HubSpot credits per resolved conversation since 14 Apr 2026. Check the
  credit balance and cap first and start in a review mode (see hubspot-ai).

## 6. Verification

After publishing an article or portal change, open the live page as a logged-out visitor and
as a test contact. After ticket writes, read back by ID. Report counts.
