---
title: "Breeze AI: assistant, agents, enrichment, credits and safe rollout"
area: sales-service-commerce-ai
topics:
  - Breeze Assistant
  - Agent Hub and Agent Builder (formerly Breeze Studio)
  - Customer Agent
  - Prospecting Agent
  - Inbound Agent (beta)
  - Data Agent and smart properties
  - Revenue Agent, Deal Progression and Notetaker
  - data enrichment and buyer intent
  - HubSpot Credits
  - safe AI rollout
tiers:
  - "Breeze Assistant: included in HubSpot subscriptions (HubSpot Academy)"
  - "Agent Hub and Agent Builder: included in Starter, Professional and Enterprise; custom agents consume credits (HubSpot product page)"
  - "Customer Agent: Professional and up; 50 credits per resolved conversation since 14 Apr 2026 (HubSpot pricing, company news, KB)"
  - "Prospecting Agent: 100 credits per lead recommended for outreach since 14 Apr 2026; Starter and up per pricing page and Academy (June 2026)"
  - "Data Agent: 10 credits per smart property run, Starter and up (HubSpot pricing)"
  - "Inbound Agent: beta (Dec 2026); credits only for qualified or partially qualified conversations (HubSpot KB)"
  - "Data enrichment: no credits on Starter, Professional or Enterprise; buyer intent consumes credits and is not available on a Revenue Hub (Commerce Hub) only account (HubSpot KB)"
sources:
  - https://www.hubspot.com/products/artificial-intelligence/breeze-ai-agents
  - https://www.hubspot.com/pricing/sales
  - https://www.hubspot.com/company-news/hubspots-customer-agent-and-prospecting-agent-now-you-pay-when-the-task-is-complete
  - https://knowledge.hubspot.com/account-management/understand-hubspot-credits-and-billing
  - https://knowledge.hubspot.com/customer-agent/understand-the-customer-agent
  - https://knowledge.hubspot.com/customer-agent/deploy-the-customer-agent-to-channels
  - https://knowledge.hubspot.com/customer-agent/set-up-the-customer-agent
  - https://knowledge.hubspot.com/ai/create-and-set-up-inbound-agent
  - https://knowledge.hubspot.com/workflows/choose-your-workflow-actions-in-agent-hub
  - https://knowledge.hubspot.com/workflows/use-ai-to-manage-data-in-workflows
  - https://knowledge.hubspot.com/records/get-started-with-data-enrichment
  - https://knowledge.hubspot.com/reports/use-buyer-intent
  - https://knowledge.hubspot.com/reports/configure-buyer-intent
  - https://knowledge.hubspot.com/records/move-deals-forward-with-deal-progression
  - https://www.youtube.com/watch?v=fR6mqnUc-Uc
  - https://www.youtube.com/watch?v=n49-O_e3jj4
  - https://www.youtube.com/watch?v=shC-N3SneHo
  - https://www.youtube.com/watch?v=2KRhZyP--TY
  - https://www.youtube.com/watch?v=sORSi-1UnjQ
  - https://www.youtube.com/watch?v=8CUPXe-q7G4
  - https://www.youtube.com/watch?v=tviPV3qgHYo
  - https://www.youtube.com/watch?v=BP6YCHjqonQ
  - https://www.youtube.com/watch?v=9E1VgesaZ4c
  - https://www.youtube.com/watch?v=2KI8ewab4KQ
  - https://www.youtube.com/watch?v=hskg8VuRrBs
  - https://www.youtube.com/watch?v=J6mXpD0Ixpk
  - https://www.youtube.com/watch?v=gmAVoQyPAk0
  - https://www.youtube.com/watch?v=IVaq0cmKJBk
  - https://www.youtube.com/watch?v=XhA5s97RSwA
  - https://www.youtube.com/watch?v=pvrYix78mIo
  - https://www.youtube.com/watch?v=qa00IApzKOg
updated: 2026-12-28
---

# Breeze AI: assistant, agents, enrichment, credits and safe rollout

Labels: **[Official]** = HubSpot KB, developer docs, pricing, company news or HubSpot-run sessions. **[Consultant]** = partner or creator opinion. Performance numbers from HubSpot are vendor claims.

## Current names and what each thing does (as of 28 Dec 2026)

| Name | What it is | Where | Billing |
|---|---|---|---|
| Breeze Assistant | In-app AI helper: meeting prep with citations, drafts into the composer, remembered preferences, shared prompt library, desktop and mobile | Top-right Assistant button | Included (HubSpot Academy, https://www.youtube.com/watch?v=tviPV3qgHYo at 00:45) |
| Agent Hub | Home for HubSpot agents, custom agents and agentic workflows | Starter, Pro, Enterprise | Included; agents use credits (HubSpot product page) |
| Agent Builder | Build custom agents on one canvas; formerly "Breeze Studio" | Agent Hub; also by describing an agent to Breeze Assistant | Custom agents consume credits as "action units" (HubSpot product page; https://www.youtube.com/watch?v=9E1VgesaZ4c at 47:00) |
| Customer Agent | Answers questions and resolves support conversations on chat, email and phone (voice in public beta) | Service > Customer Agent | 50 credits per resolution |
| Prospecting Agent | Researches accounts, finds contacts, drafts outreach, runs plays | Sales Workspace | 100 credits per recommended lead |
| Inbound Agent (beta) | Qualifies website visitors and books meetings | Sales > Inbound Agent | Credits only for qualified or partially qualified conversations |
| Data Agent | Answers from CRM, calls and documents; fills smart properties; custom prompts in workflows | Records, workflows | 10 credits per smart property run |
| Revenue Agent | Prioritizes invoices, drafts collection reminders, pauses on disputes | Revenue Hub invoices | See rate sheet |
| Notetaker and Deal Progression | Meeting recording and AI-suggested CRM updates | Settings > Tools > Recording and transcription; deal records | Seats; custom data-capture properties use credits |

Other names seen in 2025 to 2026 material: Customer Handoff Agent (a Breeze Studio marketplace agent, HubSpot Hacks, https://www.youtube.com/watch?v=qa00IApzKOg), Content Agent and Nurture Agent (Marketing Hub). Older material calls enrichment and buyer intent "Breeze Intelligence".

## What good looks like

1. **Start with one narrow agent on a clear trigger.** [Consultant] Pick one simple use (call recap, customer handoff, closed-lost analysis) before building a fleet (The Gist, https://www.youtube.com/watch?v=fR6mqnUc-Uc at 01:30). [Official] HubSpot recommends service teams start with Customer Agent (HubSpot, https://www.youtube.com/watch?v=gmAVoQyPAk0 at 00:30). Why: you learn the credit burn, the failure modes and the review effort on one thing first.

2. **Fix the inputs before the AI.** [Consultant] Customer Agent quality depends on the knowledge base, website pages and resolved tickets you feed it (HubSpot Hacks, https://www.youtube.com/watch?v=shC-N3SneHo at 02:30). [Official] HubSpot names fear of overwrites as the main barrier to enrichment and added transparency and overwrite controls (HubSpot Academy, https://www.youtube.com/watch?v=BP6YCHjqonQ at 03:00). Why: agents repeat bad data confidently.

3. **Human in the loop first, autonomy by segment later.** [Official] Start Prospecting Agent plays in review mode and move only low-priority segments to autonomous sending (HubSpot Academy, https://www.youtube.com/watch?v=2KRhZyP--TY at 04:30). Start Customer Agent with reply recommendations a human approves, then automate low-risk ticket types (HubSpot Academy, https://www.youtube.com/watch?v=n49-O_e3jj4 at 06:00). Deal Progression suggestions are approved by reps unless an admin allows auto-update per property (HubSpot, https://www.youtube.com/watch?v=hskg8VuRrBs at 15:00). [Consultant] HubSpot's customer panel: train agents like new hires and never take hands fully off the wheel (HubSpot, https://www.youtube.com/watch?v=9E1VgesaZ4c at 1:22:00). Let AI draft, not send, until company knowledge, ideal customer profile and tone are loaded (The Gist, https://www.youtube.com/watch?v=fR6mqnUc-Uc at 04:30).

4. **Cap spend before you switch anything on.** [Consultant] Set a monthly credit maximum and keep overages off until you know an agent's burn rate (The Gist, same video at 03:00). [Official] Credits are used only when specific actions run, such as Customer Agent resolving a conversation; you can watch the credits meter in the top navigation, configure auto-upgrades and overage settings, and even check balance and action costs with the HubSpot connector for Claude (HubSpot KB: https://knowledge.hubspot.com/account-management/understand-hubspot-credits-and-billing). If credits run out, Customer Agent stops being assigned to new conversations until the reset date or a purchase (HubSpot KB: https://knowledge.hubspot.com/customer-agent/deploy-the-customer-agent-to-channels).

5. **Know exactly what triggers a charge.** [Official]
   - Customer Agent: 50 credits per resolution (HubSpot company news, 2026-04-13; pricing page). A conversation counts as resolved if the agent shared a content source or performed an action and there was no visitor-initiated handoff within 72 hours of the last visitor response, or if a lead was marked qualified, partially qualified or not qualified. Assigning the conversation to a human through a workflow is not a qualifying handoff. Multiple messages do not add credits, but an email reply after more than 72 hours reopens the window and can cost another resolution (HubSpot KB: https://knowledge.hubspot.com/customer-agent/understand-the-customer-agent).
   - Inbound Agent: charged only when it qualifies or partially qualifies a lead, once per conversation at the highest outcome; HubSpot's example ("charged 1,000 credits, not 1,100") implies 1,000 credits for qualified and 100 for partially qualified; set-up, testing and publishing are free; a new conversation can be charged again (HubSpot KB: https://knowledge.hubspot.com/ai/create-and-set-up-inbound-agent).
   - Prospecting Agent: 100 credits per lead recommended for outreach (company news; pricing page).
   - Data Agent: 10 credits per smart property run; each "Fill smart property" in a workflow consumes credits (pricing page; HubSpot KB: https://knowledge.hubspot.com/workflows/use-ai-to-manage-data-in-workflows).
   - Custom agents: credits per run, measured in action units (HubSpot product page). Plain workflows do not consume credits (same page).
   - Enrichment: no credits; buyer intent: adding companies and tracking their intent signals consume credits (HubSpot KB: https://knowledge.hubspot.com/records/get-started-with-data-enrichment and https://knowledge.hubspot.com/reports/use-buyer-intent).

6. **Stop paying for junk conversations.** [Official] Automated emails (out of office, no-reply, promotions) are ignored automatically; add vendor and internal domains to the ignore list and set working hours (HubSpot Academy, https://www.youtube.com/watch?v=n49-O_e3jj4 at 04:30). [Consultant] Roll Customer Agent out page by page, not site-wide, and ask for an email early enough to associate the conversation to a contact (Neighbourhood, https://www.youtube.com/watch?v=XhA5s97RSwA at 09:00 and 12:30; note this Feb 2026 video quotes the pre-April credit rate).

7. **Use the right agent for the job.** [Consultant] Customer Agent resolves support for existing customers; Inbound Agent qualifies new visitors and books meetings; do not reuse Customer Agent as a sales bot, though the two can hand off to each other (SmartBug, https://www.youtube.com/watch?v=8CUPXe-q7G4 at 11:00; Blend, https://www.youtube.com/watch?v=sORSi-1UnjQ at 05:00).

8. **Tell people they are talking to an AI.** [Consultant] Make it clear in the agent's name, avatar and welcome message (Blend, same video at 06:15 and 17:30). Why: trust and, in many markets, consumer-protection expectations.

9. **Govern agents like users.** [Consultant] SmartBug reports December 2026 "agent users" that give custom agents their own permission sets and audit logs, and advises setting AI governance before scaling (https://www.youtube.com/watch?v=8CUPXe-q7G4 at 18:30). Customer Agent CRM data access can be view-only or allowed to edit specific properties with email verification (Neighbourhood, https://www.youtube.com/watch?v=XhA5s97RSwA at 05:00). Segments let the agent behave differently by customer and send VIPs straight to humans (HubSpot, https://www.youtube.com/watch?v=2KI8ewab4KQ at 08:00).

10. **Measure answers, not activity.** [Official] Review Customer Agent performance and source performance to fix weak content (HubSpot Academy, https://www.youtube.com/watch?v=n49-O_e3jj4 at 07:30), and watch the CX score that rates every ticket 0 to 100 from the customer's view to catch an agent that is confidently wrong (HubSpot, https://www.youtube.com/watch?v=2KI8ewab4KQ at 13:00). Treat HubSpot's headline numbers (for example 82% more meetings with Prospecting Agent, 65% of conversations resolved) as vendor claims (HubSpot, https://www.youtube.com/watch?v=J6mXpD0Ixpk at 00:30; company news).

11. **Use enrichment and intent to time outreach, with overwrite controls on.** [Official] Automatic enrichment is off by default for contacts and companies; a Super Admin turns it on and controls who may enrich records, and continuous enrichment keeps previously enriched records updated (HubSpot KB: https://knowledge.hubspot.com/records/get-started-with-data-enrichment). Enrichment works from limited data (only an email or domain), EU coverage improved, and company records show news and intent signals such as funding and hiring (HubSpot Academy, https://www.youtube.com/watch?v=BP6YCHjqonQ at 01:30 and 02:30). Buyer intent needs target markets, intent criteria and a firing tracking code (HubSpot KB: https://knowledge.hubspot.com/reports/configure-buyer-intent). [Consultant] Job change signals need tracked companies in buyer intent plus associated contacts (SmartBug, https://www.youtube.com/watch?v=8CUPXe-q7G4 at 15:00).

## Safe rollout sequence (consultant consensus, with official guardrails)

1. **Foundations:** clean CRM data, a current knowledge base, brand voice in the brand kit, AI settings on, credit cap set, overages off (Neighbourhood, The Gist, HubSpot Academy above).
2. **Assist only:** Breeze Assistant for meeting prep and drafts, Notetaker with approve-mode data capture (The Gist, https://www.youtube.com/watch?v=IVaq0cmKJBk at 06:00). Nothing goes to customers without a human.
3. **Supervised agents:** Customer Agent reply recommendations or the credit-free trial (28 days per HubSpot company news in April 2026; the setup KB page offers 14 days of free access, so check which applies), Prospecting Agent review mode, batch testing on past tickets (HubSpot Hacks, https://www.youtube.com/watch?v=shC-N3SneHo at 06:15).
4. **Limited autonomy:** one channel, one page or one low-risk ticket type, working hours only, explicit handoff rules.
5. **Scale with governance:** agent users and audit logs, weekly source and CX score review, monthly credit review by feature.

## Use cases

**Funding and loans, setter-closer.**
- Inbound Agent on the funding application page: qualification questions on monthly revenue, time in business, amount needed and industry; qualified visitors get the closers' round robin link, partially qualified go to setters. Compare the credit cost per qualified conversation with the current cost per booked call before scaling.
- Breeze Assistant for setter call prep and closer follow-up drafts; Notetaker plus Deal Progression in approve mode on closer calls.
- Customer Agent for funded-client FAQs (statements, payoff letters), with any payment dispute handed to a human.
- Prospecting Agent is a poor fit for consumer or very small business funding outreach because of consent and reputation risk; keep it for B2B partner prospecting (for example brokers or accountants) if used at all.

**Solar installer in Australia.**
- Customer Agent on website chat and email for warranty and app questions from the knowledge base; handoff on any safety keyword; working hours aligned to the service team.
- Inbound Agent qualifying homeowners (service area postcode, owner or renter, roof type, quarterly bill, battery interest) and booking site assessments on the regional round robin page. Bought leads already cost money, so measure whether Inbound Agent leads close better per dollar.
- Data Agent smart property to classify bought-lead quality from form answers, run only on new leads to control credits.
- Tier reality: Customer Agent needs Professional or higher; the account's Marketing Hub tier decides what is available, and Sales Hub or Service Hub seats are needed for the sales and service features around it.

## How to do it in HubSpot

- **Breeze Assistant:** top-right Assistant button; managers publish team prompts in the shared prompt library (HubSpot Academy, https://www.youtube.com/watch?v=tviPV3qgHYo at 01:45).
- **Customer Agent:** Service > Customer Agent > set up: identity, segments, content sources (KB, pages, resolved tickets), actions, handoff, testing, then Deploy to channels and hours (HubSpot Hacks, https://www.youtube.com/watch?v=shC-N3SneHo at 01:15 to 10:00; HubSpot KB: https://knowledge.hubspot.com/customer-agent/deploy-the-customer-agent-to-channels). Channels must be connected to help desk for email and reply recommendations (HubSpot Academy, https://www.youtube.com/watch?v=n49-O_e3jj4 at 03:00).
- **Prospecting Agent:** Sales Workspace > Prospecting Agent > plays (HubSpot Academy, https://www.youtube.com/watch?v=2KRhZyP--TY).
- **Inbound Agent:** Sales > Inbound Agent (beta opt-in), set up with Breeze (Blend, https://www.youtube.com/watch?v=sORSi-1UnjQ at 05:30; HubSpot KB: https://knowledge.hubspot.com/ai/create-and-set-up-inbound-agent).
- **Agent Builder and AI workflow actions:** Agent Hub; workflow actions include Run custom agent, Data agent custom prompt and Fill smart property, all credit-consuming (HubSpot KB: https://knowledge.hubspot.com/workflows/choose-your-workflow-actions-in-agent-hub).
- **Credits:** credits meter in the top navigation and the HubSpot Credits page under the account menu (HubSpot KB credits page; HubSpot Hacks, https://www.youtube.com/watch?v=pvrYix78mIo at 00:00, whose Oct 2025 allowances of 500 Starter, 3,000 Professional and 5,000 Enterprise credits per month should be re-checked in the account).
- **API, MCP and outside agents:** agent configuration is UI work; no public configuration API was found. An outside AI agent (Claude Code, Hermes) works HubSpot through the remote MCP server (https://mcp.hubspot.com, OAuth) or REST with a Service Key or project app; that work is separate from Breeze, but any Breeze feature it triggers (for example a workflow with a Data Agent action) still consumes credits. SmartBug reads HubSpot's December 2026 direction as "headless": new features shipping with MCP access (https://www.youtube.com/watch?v=8CUPXe-q7G4 at 06:00).

## Pitfalls

- Turning on overages before measuring burn; unexpected bills.
- Credits running out silently stops Customer Agent assignment (HubSpot KB).
- Agents trained on old blogs and pages give outdated answers (Blend, https://www.youtube.com/watch?v=sORSi-1UnjQ at 16:15).
- Enrichment overwriting values a human set; turn on overwrite controls.
- Autonomous outreach before targeting is right; early mistakes are expected (HubSpot customer panel).
- Assuming routing a conversation to a human via workflow avoids the Customer Agent charge; it does not by itself (HubSpot KB).
- Outdated numbers: videos before 14 Apr 2026 quote Customer Agent at 100 credits per conversation and Prospecting Agent as a monthly per-contact charge; "Breeze Studio" is now Agent Builder; "Commerce Hub" is now Revenue Hub.
- Conflicting availability: HubSpot's April 2026 company news says Customer Agent and Prospecting Agent are for Pro and Enterprise, while the Sales Hub pricing page and HubSpot Academy (June 2026) list Prospecting Agent from Starter. Check the account.

## Agent notes

- **Deploying, publishing or switching an agent to autonomous mode is externally visible** and can spend money; only a human does it, after reviewing tests.
- **Before enabling anything that uses credits:** read the current credit balance, the monthly cap and overage setting, and estimate monthly use from expected volume times the rate above.
- **Editing agent guidelines, sources, segments or actions** changes what customers are told; draft changes, get review, then apply in the UI and re-run tests.
- **AI-written CRM values** (smart properties, data capture, Deal Progression) are writes you did not make; when auditing data, check which fields AI can write.
- **Never let an outside agent impersonate Breeze or a human** in customer channels; label AI outputs.

## Sources

- HubSpot product page, Breeze AI agents and Agent Builder: https://www.hubspot.com/products/artificial-intelligence/breeze-ai-agents
- HubSpot pricing, Sales Hub (agent credit rates): https://www.hubspot.com/pricing/sales
- HubSpot company news, outcome-based agent pricing from 14 Apr 2026: https://www.hubspot.com/company-news/hubspots-customer-agent-and-prospecting-agent-now-you-pay-when-the-task-is-complete
- HubSpot KB, Manage HubSpot Credits: https://knowledge.hubspot.com/account-management/understand-hubspot-credits-and-billing
- HubSpot KB, Understand the customer agent: https://knowledge.hubspot.com/customer-agent/understand-the-customer-agent
- HubSpot KB, Deploy the customer agent to channels: https://knowledge.hubspot.com/customer-agent/deploy-the-customer-agent-to-channels
- HubSpot KB, Set up the customer agent: https://knowledge.hubspot.com/customer-agent/set-up-the-customer-agent
- HubSpot KB, Create and set up inbound agent (2026-12-01): https://knowledge.hubspot.com/ai/create-and-set-up-inbound-agent
- HubSpot KB, Choose your workflow actions in Agent Hub: https://knowledge.hubspot.com/workflows/choose-your-workflow-actions-in-agent-hub
- HubSpot KB, Use Breeze to manage data in workflows: https://knowledge.hubspot.com/workflows/use-ai-to-manage-data-in-workflows
- HubSpot KB, Get started with data enrichment: https://knowledge.hubspot.com/records/get-started-with-data-enrichment
- HubSpot KB, Use buyer intent: https://knowledge.hubspot.com/reports/use-buyer-intent
- HubSpot KB, Configure buyer intent: https://knowledge.hubspot.com/reports/configure-buyer-intent
- HubSpot KB, Deal progression: https://knowledge.hubspot.com/records/move-deals-forward-with-deal-progression
- The Gist, HubSpot AI: Breeze, Agents, Agent Hub (2026-08-24): https://www.youtube.com/watch?v=fR6mqnUc-Uc
- HubSpot Academy, Customer Agent: Deploy with confidence (2026-02-23): https://www.youtube.com/watch?v=n49-O_e3jj4
- HubSpot Hacks, Customer Agent Tutorial (2026-10-30): https://www.youtube.com/watch?v=shC-N3SneHo
- HubSpot Academy, Prospecting Agent (2026-06-22): https://www.youtube.com/watch?v=2KRhZyP--TY
- Blend B2B, Inbound Agent walkthrough (2026-12-01): https://www.youtube.com/watch?v=sORSi-1UnjQ
- SmartBug, What's New in HubSpot, December 2026: https://www.youtube.com/watch?v=8CUPXe-q7G4
- HubSpot Academy, Breeze Assistant (2026-06-18): https://www.youtube.com/watch?v=tviPV3qgHYo
- HubSpot Academy, Data Enrichment and Buyer Intent (2026-03-03): https://www.youtube.com/watch?v=BP6YCHjqonQ
- HubSpot, Spotlight keynote, UNBOUND 2026 (2026-09-21): https://www.youtube.com/watch?v=9E1VgesaZ4c
- HubSpot, The Hybrid Service Team, UNBOUND 2026: https://www.youtube.com/watch?v=2KI8ewab4KQ
- HubSpot, What's New in Sales Hub, UNBOUND 2026: https://www.youtube.com/watch?v=hskg8VuRrBs
- HubSpot, Win deals with HubSpot, Fall 2026 Spotlight: https://www.youtube.com/watch?v=J6mXpD0Ixpk
- HubSpot, Delight customers with HubSpot, Fall 2026 Spotlight: https://www.youtube.com/watch?v=gmAVoQyPAk0
- The Gist, HubSpot AI Meetings Just Changed Everything: https://www.youtube.com/watch?v=IVaq0cmKJBk
- Neighbourhood, Customer Agent setup without overages (2026-02-13, pre-April pricing): https://www.youtube.com/watch?v=XhA5s97RSwA
- HubSpot Hacks, HubSpot Credits 101 (2025-10-17, dated rates): https://www.youtube.com/watch?v=pvrYix78mIo
- HubSpot Hacks, Customer Handoff Agent (2025-11-04, Breeze Studio era): https://www.youtube.com/watch?v=qa00IApzKOg
