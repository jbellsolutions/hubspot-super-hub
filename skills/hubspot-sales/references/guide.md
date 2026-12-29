# Sales rules

Sources: the `sales-service-commerce-ai` playbooks (deals, leads, sequences, meetings and
calling, tasks and queues, forecasting), HubSpot's docs in `hshub docs`, and
`docs/research/api-gotchas.md`.

## 1. Deals

- Deals are for real opportunities only; earlier work belongs on the Lead object. Every open
  deal has an owner (active, with a seat), an amount, a close date and a next task.
- Read the pipeline before setting `dealstage` (`hshub crm pipelines deals`). API moves skip
  the UI's required stage properties, so fill them yourself.
- Moving a deal to a stage or to closed won can fire workflows that email customers, create
  tickets, notify delivery or create invoices. Before any bulk stage change, list the active
  workflows with deal-stage triggers and get approval on the exact deals.
- Weekly hygiene views: overdue close dates, stalled 30 or more days, no next step, time in
  stage. Fix in bulk in table view or by batch update with a batch tag.

## 2. Leads and routing

- Lead object (0-136; check with `hshub crm schemas`) needs Sales Hub Professional or
  Enterprise, and leads need an owner to show in Sales Workspace. One lead per sales
  attempt; keep disqualification reasons.
- Qualify through the API in this order, checking each step: create the deal, associate it
  to the contact, company and lead, then set the lead stage to Qualified.
- Routing: rotate only leads with no owner, skip contacts with an open deal, branch by region,
  fall back to a manager, and measure speed to lead against an SLA.
- Setter to closer: one lead record per attempt; the setter books the closers' round robin
  meeting link live on the call; required fields carry over; the closer owns the deal.
- Bulk lead creation fires routing and notifications: dedupe on email and phone, run a small
  batch, check owners and notifications, then continue.
- Bought leads: before any email, confirm a consent source property is filled and that the
  vendor's consent covers this business; otherwise create call tasks only.

## 3. Sequences and sales email

- API: `sequences@2026-09` (list, read, create, update, enroll, enrollment status). HubSpot
  documents it for user-level apps only, so a service key cannot enroll contacts through
  REST; the user needs a Sales or Service Hub Professional or Enterprise seat. With a rep
  signed in, use HubSpot's remote MCP or the UI as that rep.
- Enrollment sends real email that cannot be recalled. Prepare a list with reasons and get
  approval; never enroll on your own initiative. `hshub` asks for the digest.
- Per contact before enrolling: consent source (mandatory for bought leads), not a customer
  unless the sequence is for customers, no open deal owned by another rep, not already
  enrolled (`...-enrollments-contact-contactid`), a valid email, and the sender's remaining
  daily limit (500 sends per user per day on Professional, 1,000 on Enterprise, rolling 24
  hours; 1,000 API enrollments per inbox per day).
- `senderEmail` is the owning rep's connected inbox, never the integration user's.
- Sequence `PUT` replaces the whole sequence: GET the definition first; prefer a new version
  over editing a live sequence with active enrollments.
- Unenroll: no documented endpoint. Plan a UI step or a workflow, and log it.
- Sequences for one-to-one follow-up; workflows for marketing email. Stop on reply or booking,
  including for the whole company.

## 4. Meetings and calls

- Meeting links: `scheduler-meetings@2026-09` (list links, booking info, book). Booking on a
  contact's behalf and sending scheduling links are external.
- Log every call and meeting with an outcome (`calls@2026-09`, `crm-meetings@2026-09`) and
  associate it; read it back.
- Recording and Notetaker settings are account-wide and recording laws differ by US and
  Australian state: never toggle them without an instruction and a note of the legal basis.
  Since 31 Aug 2026, Notetaker and video-call recordings create meeting records; HubSpot calls
  create call records.
- HubSpot phone numbers: Starter 1, Professional up to 3, Enterprise up to 5, not in every
  country (Sales Hub pricing page, Dec 2026). The native SMS add-on is US only; see
  hubspot-migration for texting and A2P questions.

## 5. Tasks, queues, playbooks, templates

- Before creating tasks, check for an open task with the same subject, record and owner.
  Tasks notify reps: create a small batch first (`tasks@2026-09:post-crm-objects-tasks-batch-create`).
- Never complete or delete reps' tasks for them (it falsifies activity reports); bulk
  rescheduling needs approval with the list.
- Task queues, playbooks and queue sharing are UI settings: use computer use, then open a
  record and check the playbook card appears.
- Sales templates and snippets have no REST API in the catalog: HubSpot's remote MCP has
  `get_sales_templates` and `manage_sales_templates`.

## 6. Forecasting

Read-only analysis is safe. Stage probabilities, forecast categories, goals and submitted
forecasts drive commission and board reporting: ask first and record before and after
values. See hubspot-reporting for computing metrics.

## 7. Done means

Records read back by ID, associations checked, the exact list approved for anything that
reached a customer, and counts reported.
