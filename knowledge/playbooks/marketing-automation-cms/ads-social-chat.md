---
title: "Ads, social and chat: ads tool and audiences, social publishing, chatflows, customer agent and inbound agent"
area: marketing-automation-cms
topics:
  - connecting ad accounts, auto-tracking, pixels and lead syncing
  - ads audiences (website visitors, contact segments, suppression)
  - ads reporting gotchas
  - social tool
  - rule-based chatflows and live chat routing
  - customer agent (support) and inbound agent (sales qualification, beta)
  - SMS and messaging limits for Australia
tiers:
  - "Connect ad accounts and create ad campaigns in HubSpot: all products and plans"
  - "Contact segment audiences: Marketing Hub Starter, Professional or Enterprise; only marketing contacts sync"
  - "Ads automation (workflow ad audience actions): Marketing Hub Starter+ (KB from 2022, verify)"
  - "Social tool: Marketing Hub Professional or Enterprise"
  - "Rule-based chatbots: all plans; if/then branches need Professional or Enterprise; knowledge base lookup needs Service Hub Professional+"
  - "Customer agent: Professional or Enterprise (per consultant, confirm in KB); uses HubSpot Credits per resolved conversation"
  - "Inbound agent: public beta from 1 Dec 2026 (trade press says Starter and above); needs the Customer agent editor permission (paid seat); 14 days free from publishing, then HubSpot Credits per qualified or partially qualified lead"
  - "Native marketing SMS: US and Canada numbers only"
sources:
  - http://hubspot.com/pricing/sales
  - https://knowledge.hubspot.com/ads/connect-and-set-up-your-ad-accounts-in-hubspot
  - https://knowledge.hubspot.com/ads/create-ad-campaigns-in-hubspot
  - https://knowledge.hubspot.com/ads/create-ads-audiences-in-hubspot
  - https://knowledge.hubspot.com/ads/ads-automation
  - https://knowledge.hubspot.com/ads/ads-attribution-in-hubspot
  - https://knowledge.hubspot.com/ads/troubleshoot-ad-tracking-issues
  - https://knowledge.hubspot.com/records/marketing-contacts
  - https://knowledge.hubspot.com/social/connect-your-social-media-accounts-to-hubspot
  - https://knowledge.hubspot.com/social/create-and-publish-social-posts
  - https://knowledge.hubspot.com/chatflows/create-a-bot
  - https://knowledge.hubspot.com/chatflows/a-guide-to-bot-actions
  - https://knowledge.hubspot.com/customer-agent/understand-the-customer-agent
  - https://knowledge.hubspot.com/account-management/understand-hubspot-credits-and-billing
  - https://knowledge.hubspot.com/ai/create-and-set-up-inbound-agent
  - https://community.hubspot.com/t/inbound-agent-is-now-in-public-beta/166309
  - https://www.martechnotes.com/hubspot-puts-inbound-agent-into-public-beta-with-credit-based-lead-qualification
  - http://knowledge.hubspot.com/sms/register-phone-numbers-for-sms-messaging
  - https://www.youtube.com/watch?v=EWOb_F8SYDQ
  - https://www.youtube.com/watch?v=z9CM5CrwbD8
  - https://www.youtube.com/watch?v=I2HLZGDrjdU
  - https://www.youtube.com/watch?v=shC-N3SneHo
updated: 2026-12-28
---

# Ads, social and chat

## What good looks like

### Ads

1. **Connect every ad account and keep auto-tracking on.** Official: you can connect Meta, Google, LinkedIn, Microsoft and TikTok ad accounts on any plan, and auto-tracking "is turned on by default", appending UTM parameters so HubSpot can attribute contacts and deals to ad campaigns (HubSpot KB: https://knowledge.hubspot.com/ads/connect-and-set-up-your-ad-accounts-in-hubspot). Tracking is not retroactive and only applies to active or in-review ads (HubSpot KB: https://knowledge.hubspot.com/ads/ads-attribution-in-hubspot). **Conflict:** On The Fuze calls auto-tracking "the most important toggle in the entire setup, and it's off by default" (https://www.youtube.com/watch?v=z9CM5CrwbD8 at 4:20). Agents must check the toggle in each connected account rather than assume either default. Why: without tracking HubSpot cannot tie leads and deals to ads.
2. **Turn on lead syncing and pixels.** Official: for Meta and LinkedIn lead form ads, turn on lead syncing to pull submissions into HubSpot as contacts (HubSpot KB connect-and-set-up). Consultant (HubShots): pixels and lead syncing are the steps most often missed (https://www.youtube.com/watch?v=EWOb_F8SYDQ at 6:12 to 6:41). Why: instant-form leads that stay inside Meta never get speed-to-lead follow-up.
3. **Trust CRM conversions over platform conversions.** Consultant (HubShots, Ian Jacob and Craig Bailey): ad platforms can double count conversions, while HubSpot shows exactly which person converted and whether they became a deal (EWOb_F8SYDQ at 1:38 to 3:18); the ads tool is mainly for reporting and attribution (5:45). Why: budget should follow deals, not platform-reported leads.
4. **Use audiences in both directions: target and suppress.** Consultant (On The Fuze): push CRM segments to Meta as custom audiences and, to save budget immediately, suppression audiences (for example existing customers or open deals) (z9CM5CrwbD8 at 7:41 to 8:14). Official: audiences can come from website visitors (needs the ad network pixel), contact segments (Marketing Hub Starter+) or LinkedIn company segments, and sync both ways (HubSpot KB: https://knowledge.hubspot.com/ads/create-ads-audiences-in-hubspot, dated 2019 with later edits). Only marketing contacts are used in contact segment audiences (HubSpot KB: https://knowledge.hubspot.com/records/marketing-contacts). Why: suppression stops paying to advertise to people who already bought.
5. **Plan audience sizes and lead time.** Consultant (On The Fuze at 8:54 to 9:13): Meta needs at least 20 matched users, LinkedIn 300 and Google Search 1,000, and new audiences take 24 to 48 hours to go live. Official: matched size is usually much lower than the segment size (HubSpot KB ads audiences). Why: a 500-contact list may match only part of it; build audiences days before launch.
6. **Do not hand-edit UTMs on auto-tracked ads.** Consultant (On The Fuze at 9:54): when auto-tracking is on, HubSpot controls the tracking parameters, so manual UTMs on Meta ad URLs conflict. Test by clicking a live ad, checking the UTMs on the landing URL, submitting a test form and checking the contact (9:13 to 9:54). Why: duplicated or broken parameters corrupt attribution.
7. **Know the reporting gotchas.** Consultant (HubShots): the ads tool's Customers column counts only the default Customer lifecycle stage; after renaming Customer to Partner it showed zero, with no way to choose other stages, so they used custom reports (EWOb_F8SYDQ at 33:01 to 34:01); boosted organic posts are paid but can show up as organic in HubSpot, making top campaigns look like zero ROI (34:28 to 34:47). Why: misread reports lead to cutting the campaigns that work.

### Social

8. **Use the social tool for scheduling and CRM-linked engagement.** Official: the social tool needs Marketing Hub Professional or Enterprise; the composer drafts one post, customizes it per network and schedules it (HubSpot KB: https://knowledge.hubspot.com/social/create-and-publish-social-posts, updated 18 Dec 2026; https://knowledge.hubspot.com/social/connect-your-social-media-accounts-to-hubspot). Associate posts with the campaign so they show in campaign reporting (see `campaigns-and-attribution.md`). Why: social activity tied to contacts is more useful than likes in a separate tool.

### Chat and agents

9. **Sketch the conversation before building the chatflow.** Consultant (On The Fuze): sketch the opening line, the questions and when to hand off to a human; keep consent settings on for GDPR or CCPA visitors; when running several chatflows, drag the most specific one to the top of the priority list; read transcripts monthly to find dead ends (https://www.youtube.com/watch?v=I2HLZGDrjdU at 10:09 to 11:07). Official: rule-based bots are on all plans, but if/then branches need Professional or Enterprise, and knowledge base lookup needs Service Hub Pro+ (HubSpot KB: https://knowledge.hubspot.com/chatflows/a-guide-to-bot-actions). Why: bots built straight in the editor end in loops and dead ends.
10. **Run three chatflows, not one.** Consultant (On The Fuze): a lead capture and qualification bot on the pricing page, an after-hours bot that captures details with a promise to reply in business hours, and a support FAQ bot that hands urgent issues to a person (I2HLZGDrjdU at 3:23 to 4:33). Why: each page and time of day needs a different job.
11. **Use AI agents with clear knowledge sources and handoffs, and watch credits.** Consultant (HubSpot Hacks): the customer agent answers on chat, email and phone, learns from knowledge base articles, website pages and landing pages, and should be defined, trained and tested before deploying; it consumes HubSpot Credits only when it resolves a conversation without a human (https://www.youtube.com/watch?v=shC-N3SneHo at 0:12, 1:09 to 1:25, 2:21 to 3:47). Official: credits are billed per resolution (HubSpot KB: https://knowledge.hubspot.com/customer-agent/understand-the-customer-agent; credits: https://knowledge.hubspot.com/account-management/understand-hubspot-credits-and-billing). For sales, the **Inbound Agent** (public beta since 1 Dec 2026) chats with website visitors, qualifies them against your criteria using CRM context, and offers a meeting link; routing and embedded calendars are on the roadmap (HubSpot Community: https://community.hubspot.com/t/inbound-agent-is-now-in-public-beta/166309; HubSpot KB: https://knowledge.hubspot.com/ai/create-and-set-up-inbound-agent). A trade summary of the setup KB says contacts it creates are unassigned by default, so an assignment workflow is needed (Martech Notes, 2 Dec 2026, verify in the KB). Why: an agent with thin content or no handoff rules frustrates customers and burns credits.

## Use cases

- **Funding business, Meta and Google lead ads:** connect both ad accounts, confirm auto-tracking is on, turn on Meta lead syncing for the instant form, then trigger recipe 1 (speed-to-lead) on "Original source is Paid social" or the synced lead form. Suppression audiences: funded customers and open deals. Retargeting audience: "Application started, not submitted" segment. Report on deals and funded amounts per campaign, not platform leads.
- **Funding business, after-hours qualification:** inbound agent (beta) or a rule-based bot on the application and rates pages asking funding type, amount and time in business, then offering the advisor's meetings link to qualified visitors. Add an assignment workflow for new chat-created contacts, since the inbound agent leaves them unassigned (HubSpot KB above). Suggestion, not tested: many small-business owners apply from personal Gmail addresses, so decide deliberately whether to turn on "Accept personal email addresses", and budget for repeat charges, because a visitor who qualifies again in a new conversation can use credits again (same KB).
- **Solar installer, local Meta campaigns:** website visitor audience from the battery page (pixel installed), contact segment audience of past customers for upgrade offers, and a suppression audience of customers who installed in the last 12 months. Remember the 20-match minimum on Meta and that only marketing contacts sync.
- **Australian solar installer, chat:** support FAQ bot (inverter error codes, warranty, booking a service) during the day, after-hours capture bot at night. Avoid promising SMS replies: HubSpot's native marketing SMS works with US and Canada numbers only (HubSpot KB: http://knowledge.hubspot.com/sms/register-phone-numbers-for-sms-messaging), so Australian SMS needs a marketplace integration.
- **Social for both:** one post per week per network, scheduled in the social tool (Marketing Hub Pro), tied to the active campaign; boosted posts tracked as paid in a custom report, because of the boosted-post gotcha above.

## How to do it in HubSpot

- **Connect ads:** Marketing > Ads > connect account; select accounts, keep or turn on auto-tracking, then "Next: Sync Leads" and pick the lead ad pages or accounts; install pixels (HubSpot KB: https://knowledge.hubspot.com/ads/connect-and-set-up-your-ad-accounts-in-hubspot). Fix tracking errors on the Manage tab; HubSpot retries the tracking template within 15 minutes (HubSpot KB: https://knowledge.hubspot.com/ads/troubleshoot-ad-tracking-issues).
- **Create ad campaigns in HubSpot:** supported for Facebook, Google, LinkedIn, ChatGPT, Microsoft, Reddit and TikTok as of Oct 2026 (HubSpot KB: https://knowledge.hubspot.com/ads/create-ad-campaigns-in-hubspot). Most teams still build ads in the native platforms and use HubSpot for audiences, tracking and reporting.
- **Audiences:** Marketing > Ads > Audiences > Create audience > Website visitors, Contact segment or LinkedIn company segment; confirm data sharing, choose ad accounts, name, create (HubSpot KB ads audiences). Workflow actions can add or remove contacts from ads audiences (HubSpot KB: https://knowledge.hubspot.com/ads/ads-automation).
- **Social:** Settings > connect social accounts (Marketing Hub Pro+), then Marketing > Social > Create post (HubSpot KB social).
- **Chatflows:** Automation > Chatflows (or Conversations > Chatflows) > Create chatflow > Website > choose live chat or bot; on targeting, exclude pages such as the privacy policy; on display, trigger after a few seconds or on exit intent and show quick replies; on options, keep consent toggles on and set availability (On The Fuze, I2HLZGDrjdU at 9:00 to 9:21). Confirm the tracking code is installed, since an ad blocker or missing code is the usual reason a bot does not appear (12:20).
- **Customer agent:** Service > Customer agent, name it, add knowledge sources, set channels, handoff rules and tone, test, then deploy (HubSpot Hacks, shC-N3SneHo at 1:25 to 3:47).
- **Inbound agent (beta):** a Super Admin opts the account into the beta, then More > Sales > Inbound Agent > Set up your agent (name, personality or brand voice, public URL, optional crawl of up to 5,000 related URLs). Under Set Up > Qualification write the goal, add sales opportunities with ordered questions (tick the required ones and describe which answers qualify), the contact properties to collect and the meeting link, and add non-sales inquiries (for example existing customers sent to support). Under CRM Updates decide whether personal email addresses are accepted and review each property's overwrite rule; the agent creates a contact when a visitor gives an email, updates the existing contact if the email matches, logs the full transcript on the timeline, and leaves new contacts unassigned, so add an owner-assignment workflow. Test as an unknown visitor, a CRM contact or a segment (email or live chat), then Deploy > Channels. You get 14 days free from publishing; after that it uses credits only for qualified or partially qualified leads, charged once per conversation at the highest outcome (the KB example says 1,000 credits, not 1,100, when a partial lead becomes qualified), and setup, testing and publishing are free (HubSpot KB: https://knowledge.hubspot.com/ai/create-and-set-up-inbound-agent). Trade press reads the rate sheet as 1,000 credits per qualified lead and 100 per partially qualified one, with disqualified leads free (Martech Notes, 2 Dec 2026, link in Sources).
- **API and MCP route:** the remote MCP server can write social posts (verified capability). Ads audiences and chatflows are mainly UI tasks; agents should use computer use for them and verify with screenshots.

## Pitfalls

- Assuming auto-tracking is on (or off) without checking.
- Renaming the Customer lifecycle stage and then trusting the ads tool's Customers column.
- Boosted posts counted as organic, making ROI look worse.
- Audiences built from segments full of non-marketing contacts, so they are tiny or empty.
- Bots that collect email without consent text for EU visitors.
- A single generic bot on every page.
- Deploying an AI agent trained on thin or outdated pages, or without a human handoff.
- Planning Australian SMS on HubSpot's native SMS tool.

## Agent notes

- Ads changes spend real money. Never launch, change budgets or publish ad campaigns without explicit approval; prefer read-only reporting and audience preparation.
- Audience syncs send personal data to ad networks. Confirm the client's privacy policy and consent basis cover it before creating contact segment audiences.
- Social posts and chatflows are public. Draft social posts through MCP, but schedule only after approval; turn on chatflows only after a preview test.
- Before enabling the customer agent or inbound agent, check the HubSpot Credits balance and estimate monthly use; tell the operator what consumes credits. Pricing check: HubSpot's Sales Hub pricing page lists the customer agent at 50 HubSpot Credits per conversation on Professional and Enterprise (http://hubspot.com/pricing/sales, read 28 Dec 2026), while the KB and HubSpot Hacks tie usage to resolved conversations; confirm on the credits rate sheet before quoting a cost.
- Verify the connected ad account user has admin rights on the ad account; permission errors stop tracking (HubSpot KB troubleshoot).
- Inbound agent is beta: avoid building critical processes that depend on features listed as roadmap.

## Sources

- HubSpot KB: Connect and set up ad accounts (auto-tracking default), https://knowledge.hubspot.com/ads/connect-and-set-up-your-ad-accounts-in-hubspot
- HubSpot KB: Create ad campaigns in HubSpot (Oct 2026), https://knowledge.hubspot.com/ads/create-ad-campaigns-in-hubspot
- HubSpot KB: Create ads audiences (2019, updated), https://knowledge.hubspot.com/ads/create-ads-audiences-in-hubspot
- HubSpot KB: Ads automation (2022), https://knowledge.hubspot.com/ads/ads-automation
- HubSpot KB: Ads attribution, https://knowledge.hubspot.com/ads/ads-attribution-in-hubspot
- HubSpot KB: Troubleshoot ad tracking, https://knowledge.hubspot.com/ads/troubleshoot-ad-tracking-issues
- HubSpot KB: Understand marketing contacts, https://knowledge.hubspot.com/records/marketing-contacts
- HubSpot KB: Connect social accounts, https://knowledge.hubspot.com/social/connect-your-social-media-accounts-to-hubspot
- HubSpot KB: Create and publish social posts (Dec 2026), https://knowledge.hubspot.com/social/create-and-publish-social-posts
- HubSpot KB: Create a rule-based chatbot (Nov 2026), https://knowledge.hubspot.com/chatflows/create-a-bot
- HubSpot KB: Chatbot actions, https://knowledge.hubspot.com/chatflows/a-guide-to-bot-actions
- HubSpot KB: Customer agent, https://knowledge.hubspot.com/customer-agent/understand-the-customer-agent
- HubSpot KB: HubSpot Credits, https://knowledge.hubspot.com/account-management/understand-hubspot-credits-and-billing
- HubSpot KB: Create and set up inbound agent (Dec 2026), https://knowledge.hubspot.com/ai/create-and-set-up-inbound-agent
- HubSpot Community: Inbound Agent public beta, https://community.hubspot.com/t/inbound-agent-is-now-in-public-beta/166309
- HubSpot KB: Register phone numbers for SMS, http://knowledge.hubspot.com/sms/register-phone-numbers-for-sms-messaging
- Martech Notes (trade press): Inbound Agent public beta summary, https://www.martechnotes.com/hubspot-puts-inbound-agent-into-public-beta-with-credit-based-lead-qualification
- Video: HubShots, Episode 313: Mastering the HubSpot Ads Tool (Jul 2025), https://www.youtube.com/watch?v=EWOb_F8SYDQ
- Video: On The Fuze, Setting Up HubSpot CRM For Ads (Jun 2026), https://www.youtube.com/watch?v=z9CM5CrwbD8
- Video: On The Fuze, How to design a chatbot chatflow in HubSpot (Jul 2026), https://www.youtube.com/watch?v=I2HLZGDrjdU
- Video: HubSpot Hacks, Customer Agent Tutorial (Oct 2026), https://www.youtube.com/watch?v=shC-N3SneHo
