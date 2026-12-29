---
title: "Tasks, task queues, playbooks and the daily rep routine"
area: sales-service-commerce-ai
topics:
  - tasks (manual, record, workflow-created)
  - task queues and shared queues
  - Start tasks flow
  - sequence tasks
  - playbooks (call and meeting guides)
  - Sales Workspace daily routine
  - Breeze Assistant meeting prep
tiers:
  - "Task queues: Sales Hub and Service Hub Starter, Professional, Enterprise (HubSpot KB)"
  - "Playbooks: Sales Hub or Service Hub Professional or Enterprise; an assigned Sales or Service seat to create, edit or view (HubSpot KB)"
  - "Sales Workspace: Sales Hub Professional or Enterprise seat (HubSpot Hacks, 2026)"
  - "Workflow-created tasks: Professional or Enterprise workflows; Starter can trigger tasks when deals change stage (pricing page)"
  - "Breeze Assistant: included in HubSpot subscriptions (HubSpot Academy)"
sources:
  - https://knowledge.hubspot.com/tasks/use-task-queues
  - https://knowledge.hubspot.com/playbooks/use-playbooks
  - https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows
  - https://www.hubspot.com/pricing/sales
  - https://www.youtube.com/watch?v=cvWLI15ITAU
  - https://www.youtube.com/watch?v=nlz3AtAw45A
  - https://www.youtube.com/watch?v=dRAc_YMGDPw
  - https://www.youtube.com/watch?v=-HFAvWMJGUQ
  - https://www.youtube.com/watch?v=oUbr1a3uFqg
  - https://www.youtube.com/watch?v=tviPV3qgHYo
updated: 2026-12-28
---

# Tasks, task queues, playbooks and the daily rep routine

Labels: **[Official]** = HubSpot KB, developer docs, pricing or HubSpot-run sessions. **[Consultant]** = partner or creator opinion.

## What good looks like

1. **Every open deal and every active lead has a dated next task.** [Consultant] HubSpot Hacks' daily routine treats "every open deal should have a next task" as the rule, and the Sales Workspace Summary shows tasks due, sequence tasks, AI-suggested tasks, meetings needing outcomes and recently stalled deals (https://www.youtube.com/watch?v=dRAc_YMGDPw at 01:30 and 04:30). Why: a task is the only thing that reliably pulls a rep back to a deal.

2. **Create tasks automatically on high-intent events, with context.** [Consultant] Workflow-created tasks on forms such as "request a quote", with tokens and the form answers in the task notes, so the rep can act without opening five tabs (The Gist, https://www.youtube.com/watch?v=cvWLI15ITAU at 01:30). Why: speed and context on the first touch.

3. **Fill in every task field.** [Consultant] Type (call, email, to-do), due date, reminder, priority, queue and owner on every task (The Gist, same video at 03:00). Why: queues, priority sorting and reports only work when the fields are set.

4. **One queue per motion, shared queues for coverage.** [Official] Task queues exist on Sales Hub and Service Hub Starter and up, and shared queues let several users work the same tasks (HubSpot KB: https://knowledge.hubspot.com/tasks/use-task-queues). [Consultant] Queues per motion (prospecting, onboarding) let managers see load and let teammates cover (The Gist, same video at 03:00). Why: a single giant task list hides urgent work.

5. **Work queues with Start tasks and never leave tasks overdue.** [Consultant] "Start tasks" walks a queue in order, opening the email composer or dialer for each task; reschedule or skip instead of letting tasks go overdue, and block calendar time to work the queue (The Gist, same video at 04:30 and 06:00). Why: overdue piles train reps to ignore the system.

6. **Put sequence tasks in queues and gate the sequence on them.** [Consultant] Turn on "pause sequence until task is completed" and assign sequence tasks to a queue; manual email tasks pre-fill the template only when worked from a queue (Hubjoy, https://www.youtube.com/watch?v=-HFAvWMJGUQ at 03:30). Sequence outreach tasks block the next step until done (HubSpot Hacks, https://www.youtube.com/watch?v=dRAc_YMGDPw at 01:30).

7. **Playbooks are guardrails, not scripts.** [Official] Playbooks are interactive cards on contact, company, deal and ticket records used during calls and meetings to create standardized notes (HubSpot KB: https://knowledge.hubspot.com/playbooks/use-playbooks). [Consultant] Define call and meeting types first and build one playbook per type; mark only must-have questions as required; map questions to properties so answers land on the record and pre-fill when known; set the playbook to log as a specific call or meeting type; recommend playbooks by filter, such as deal stage or "company is a client" for QBRs (The Gist, https://www.youtube.com/watch?v=nlz3AtAw45A at 01:30 to 07:30). Why: consistent discovery data without reps reading from a script.

8. **Give reps a fixed daily routine in Sales Workspace.** [Consultant] Summary tab, then schedule and meeting prep (deal score, activity, Breeze research), then Start all tasks, then the deal board stall check, then the lead board (HubSpot Hacks, https://www.youtube.com/watch?v=dRAc_YMGDPw). [Official] Breeze Assistant builds meeting prep from contact history, emails, deal stage and open items with clickable citations, remembers output preferences and supports a shared team prompt library (HubSpot Academy, https://www.youtube.com/watch?v=tviPV3qgHYo at 01:00 and 01:45). Why: routine beats motivation, and citations let reps check what the AI says.

## Use cases

**Funding and loans, setter-closer.**
- Queues: "New applications, call now" (setters, high priority, due immediately), "Documents chase" (setters), "Offer follow-up" (closers), "Funded client check-in" (account manager).
- Playbook "Funding qualification call" on the contact record, logged as call type "Qualification": required questions are monthly revenue, time in business, amount needed and use of funds; optional questions cover existing advances and credit range. Each answer maps to a contact or deal property so the closer sees it.
- Playbook "Offer presentation" on the deal, recommended when the deal is in "Offer presented".
- Routine: setters start the day on Start tasks for "New applications"; closers start on meeting prep, then "Offer follow-up".
- Note: playbooks show on contact, company, deal and ticket records, so put the setter's qualification playbook on the contact, not the lead.

**Solar installer in Australia.**
- Queues per region: "Bought leads, first call (North)", "(South)" and so on, so a rep covering for a colleague can pick up the region's queue.
- Playbook "Site assessment checklist" on the deal, logged as meeting type "Site assessment": roof type and orientation, shading, switchboard condition, meter details, average quarterly bill, battery interest, finance interest. Answers map to deal properties used in the proposal.
- Reps without Sales Hub Professional seats cannot use playbooks; buy seats for the reps who run assessments or keep the checklist in a task template.

## How to do it in HubSpot

**Tasks and queues (UI).** CRM > Tasks lists all tasks (The Gist, https://www.youtube.com/watch?v=cvWLI15ITAU at 00:00). Create or manage queues from the Tasks area and share them with the users who should work them (HubSpot KB: https://knowledge.hubspot.com/tasks/use-task-queues). Use "Start tasks" from a queue or from Sales Workspace.

**Workflow-created tasks.** Agents > Agent Hub > Workflows tab (current HubSpot KB path; older accounts and videos show Automation > Workflows) > action "Create task": set title with tokens, notes with form answers, type, priority, queue, owner (for example the contact owner) and due date (The Gist, same video at 01:30).

**Playbooks (UI).** Open the Playbooks tool (Sales menu), create a playbook, add questions mapped to properties, mark only key questions required, set logging as a call or meeting type, and set recommendation filters by record properties (The Gist, https://www.youtube.com/watch?v=nlz3AtAw45A). Users need Playbooks edit and publish permissions to create them (HubSpot KB: https://knowledge.hubspot.com/playbooks/use-playbooks).

**API route.** Tasks are CRM objects on the date-based API (pattern `/crm/objects/2026-09/tasks`), created with an owner, due date, type, priority and associations to the contact, deal or ticket. Queue membership is a task property; read the task property list before writing it. No public playbooks API was found; build playbooks in the UI.

**MCP.** The remote MCP server can create and update tasks (activities) on records, which suits an agent that prepares follow-up tasks for reps.

## Pitfalls

- Workflows that create duplicate tasks on every re-enrollment, flooding queues.
- Tasks owned by users without seats or by deactivated users, which nobody sees.
- Overdue tasks left to pile up; reschedule or close them.
- Playbooks with ten required questions, which reps abandon.
- Playbooks recommended to everyone on every record, which becomes noise.
- Older content: task queue videos from 2023 and earlier show the old Tasks layout; the 2025 The Gist video above matches the current UI.

## Agent notes

- **Before creating tasks:** check for an existing open task with the same subject on the same record and owner, to avoid duplicates. Confirm the owner is active and has a seat.
- **Notifications:** tasks send reminders to reps; bulk-creating tasks is visible to the team. Create a small batch first.
- **Do not complete or delete reps' tasks** on their behalf; that falsifies activity reports. Rescheduling in bulk needs approval with the list.
- **Playbooks and queue sharing are UI settings:** use computer use and then verify by opening a record and checking the playbook card appears where expected.
- **Rate limits:** batch task creation; CRM search is 5 requests per second per account.

## Sources

- HubSpot KB, Use task queues: https://knowledge.hubspot.com/tasks/use-task-queues
- HubSpot KB, Use playbooks (updated 2026-09-30): https://knowledge.hubspot.com/playbooks/use-playbooks
- HubSpot KB, Assign and rotate record owners using workflows (workflow menu path, updated 2026-08-14): https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows
- HubSpot pricing, Sales Hub: https://www.hubspot.com/pricing/sales
- The Gist, How to Use Tasks and Task Queues (2025-09-29): https://www.youtube.com/watch?v=cvWLI15ITAU
- The Gist, How to Use HubSpot Playbooks (2025-10-06): https://www.youtube.com/watch?v=nlz3AtAw45A
- HubSpot Hacks, A Day in the Life: Sales Workspace (2026-05-04): https://www.youtube.com/watch?v=dRAc_YMGDPw
- Hubjoy, How to Automate Sales Follow-Up with Sequences (2026-11-16): https://www.youtube.com/watch?v=-HFAvWMJGUQ
- HubSpot Hacks, Sequences Setup Guide (2026-08-21): https://www.youtube.com/watch?v=oUbr1a3uFqg
- HubSpot Academy, Breeze Assistant: Run Your Full Sales Day (2026-06-18): https://www.youtube.com/watch?v=tviPV3qgHYo
