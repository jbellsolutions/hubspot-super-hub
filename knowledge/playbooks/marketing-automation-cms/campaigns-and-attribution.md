---
title: "Campaigns and attribution: Marketing Studio, UTMs, asset association and attribution reports"
area: marketing-automation-cms
topics:
  - campaigns tool sunset (1 Feb 2027) and Marketing Studio
  - campaign agent
  - campaign properties, budgets, notes
  - UTMs and tracking URLs
  - asset association
  - attribution reports and models (Empirical replaces U/W/J shapes)
  - campaigns API
tiers:
  - "Campaigns and Marketing Studio: Marketing Hub Professional or Enterprise (Super Admin or Campaign permissions)"
  - "Contact create attribution: Marketing Hub, Content Hub or Revenue Hub Professional or Enterprise"
  - "Deal create and deal revenue attribution, model selector in campaign analysis: Marketing Hub Enterprise"
  - "Order revenue attribution: Revenue Hub Professional or Enterprise, or Marketing Hub Enterprise"
  - "Campaign revenue report (even spread, no model choice): Marketing Hub Professional"
sources:
  - https://knowledge.hubspot.com/campaigns/campaigns-faq
  - https://knowledge.hubspot.com/campaigns/create-campaigns
  - https://knowledge.hubspot.com/campaigns/create-campaigns-using-marketing-studio
  - https://knowledge.hubspot.com/campaigns/manage-campaigns-in-marketing-studio
  - https://knowledge.hubspot.com/campaigns/use-campaign-agent-in-marketing-studio
  - https://knowledge.hubspot.com/campaigns/analyze-campaign-performance
  - https://knowledge.hubspot.com/campaigns/analyze-campaigns
  - https://knowledge.hubspot.com/campaigns/understand-campaigns
  - https://knowledge.hubspot.com/campaigns/associate-assets-and-content-with-a-campaign
  - https://knowledge.hubspot.com/campaigns/manage-your-campaign-utm-values
  - https://knowledge.hubspot.com/campaigns/use-campaign-attribution-reports
  - https://knowledge.hubspot.com/reports/create-attribution-reports
  - https://knowledge.hubspot.com/reports/understand-attribution-reporting
  - https://knowledge.hubspot.com/reports/select-interaction-types-for-your-attribution-reports
  - https://developers.hubspot.com/changelog/new-campaign-api-updates
  - https://www.nbh.co/learn/hubspot-campaigns-marketing-studio-1-february-2027
  - https://community.hubspot.com/t/hubspot-product-updates-for-november-2026/166292
  - https://www.youtube.com/watch?v=DUAxT7RNGZ4
  - https://www.youtube.com/watch?v=iIaB-6KkQYE
  - https://www.youtube.com/watch?v=IhC1jPyx9Vw
updated: 2026-12-28
---

# Campaigns and attribution

**Big change, official:** "from February 1st, 2027, the campaigns tool will be sunset. After that date, you'll no longer be able to use the campaigns tool to manage your campaigns. Existing campaigns will launch in Marketing Studio instead" (HubSpot KB: https://knowledge.hubspot.com/campaigns/campaigns-faq and https://knowledge.hubspot.com/campaigns/create-campaigns, updated 1 Dec 2026). Marketing Studio lives at **Marketing > Marketing Studio**, needs Marketing Hub Professional or Enterprise, and is still labeled BETA on the Understand Campaigns page (HubSpot KB: https://knowledge.hubspot.com/campaigns/create-campaigns-using-marketing-studio, updated 18 Dec 2026; https://knowledge.hubspot.com/campaigns/understand-campaigns). Campaigns are not deleted; screens, the reporting page and some settings move (consultant summary: Neighbourhood, 21 Dec 2026, https://www.nbh.co/learn/hubspot-campaigns-marketing-studio-1-february-2027). Partner reports of an early December rollout with an opt-out until 1 February are not confirmed on HubSpot's pages (same Neighbourhood article). Anything below about the old campaigns screens applies only until 1 Feb 2027.

## What good looks like

1. **One campaign per real initiative, with a goal, dates, budget and owner.** Consultant (CJ Mau, The Gist): campaign notes and details are internal documentation and do not change how assets are attributed, but they tell future you what the campaign was and why (https://www.youtube.com/watch?v=DUAxT7RNGZ4 at 3:11 to 3:38). Track budgets and activity on the campaign (6:58). Why: ROI is only as good as the spend and goal you record.
2. **Associate every asset when you create it.** Consultant (The Gist, at 5:07 to 6:23): when you create an email, landing page, form or workflow, associate it with the campaign right away; the campaign then shows forms, emails and workflows together. Official: assets and content can be associated from the campaign or from the asset (HubSpot KB: https://knowledge.hubspot.com/campaigns/associate-assets-and-content-with-a-campaign, dated 2023, legacy screens). Nov 2026: one CTA can be added to several campaigns without cloning (Marketing Hub Pro+) (HubSpot Community: https://community.hubspot.com/t/hubspot-product-updates-for-november-2026/166292). Why: unassociated assets disappear from campaign reporting.
3. **Use the campaign's UTM value consistently.** Official: each campaign has a UTM value you can manage, and tracked URLs that carry it attribute traffic to that campaign (HubSpot KB: https://knowledge.hubspot.com/campaigns/manage-your-campaign-utm-values, updated Jun 2025). Developer: the Campaigns API can read and write the campaign UTM (`hs_utm`) since the July 2025 update (https://developers.hubspot.com/changelog/new-campaign-api-updates). Use lowercase, hyphenated values, the same `utm_source` and `utm_medium` vocabulary everywhere (for example `facebook` / `paid-social`), and never put personal data in UTMs. Why: inconsistent UTMs split one campaign into many in reports.
4. **Pick the attribution model before building reports, and keep it.** Consultant (Neighbourhood Co., HubSpot User Group, Jan 2026): decide the model first; if unsure, start with linear, which gives every interaction an equal share (https://www.youtube.com/watch?v=IhC1jPyx9Vw at 3:41 to 5:41); time decay fits longer sales cycles (10:34). Official (updated 4 Dec 2026): attribution reports now offer First Touch, Last Touch, Linear, Time Decay and **Empirical**, and Empirical replaces the U-shaped, W-shaped, J-shaped and inverse J-shaped models (HubSpot KB: https://knowledge.hubspot.com/reports/create-attribution-reports). Why: switching models changes every number and confuses leadership. Note that the Neighbourhood talk (9:38) and the Admin HUG talk (https://www.youtube.com/watch?v=iIaB-6KkQYE at 16:14) still discuss U- and W-shaped models, which the Dec 2026 KB says are replaced.
5. **Treat attribution as correlation, sized to your resources.** Consultant (Ryan Gunn, HubSpot Admin HUG): a webinar being the last touch before sales does not mean it caused the purchase; build a simpler model if you lack resources to maintain a complex one (https://www.youtube.com/watch?v=iIaB-6KkQYE at 12:52 and 14:42). Why: over-precise models get trusted beyond what the data supports.
6. **Capture offline and sales touches as interactions.** Consultant (Admin HUG at 15:18): an interaction can be ads, social posts, sales touches, even watching a video. Official: attribution reports include interaction types that are turned on in settings; some must be turned on manually (HubSpot KB: https://knowledge.hubspot.com/reports/select-interaction-types-for-your-attribution-reports). Why: for funding and solar businesses most closes happen on the phone; missing sales activity makes marketing look like everything or nothing.
7. **Know which reports your tier has.** Official: contact create attribution on Marketing, Content or Revenue Hub Pro+; deal create and deal revenue attribution on Marketing Hub Enterprise; order revenue attribution on Revenue Hub Pro+ or Marketing Hub Enterprise; report names changed (Contact Attribution became Contact Create Attribution, Revenue Attribution became Deal Revenue Attribution) (HubSpot KB: https://knowledge.hubspot.com/reports/create-attribution-reports). In Marketing Studio's Analyze tab, the attribution model filter is Marketing Hub Enterprise only (HubSpot KB: https://knowledge.hubspot.com/campaigns/analyze-campaign-performance). Why: promising revenue attribution to a Pro client sets up a failure.

## Use cases

- **Solar installer, "Winter battery check" campaign (Marketing Hub Pro):** campaign with start and end dates, budget for Meta ads, UTM value `winter-battery-check-2027`; associated assets: landing page, quote form, three reactivation emails (recipe 12), Meta lead ad, social posts. Report: contacts created and influenced, plus the campaign revenue report (even spread on Pro). Without Enterprise, track "deals created from campaign contacts" with a custom report on deals whose associated contact's first or latest source matches the campaign.
- **Funding business, "Equipment finance Q1" campaign:** UTMs on every Google and Meta ad; landing page and multi-step application form associated; funding nurture emails associated; a sales "Discovery call" interaction captured via meetings. Leadership dashboard: contact create attribution (Pro) by source and campaign; if they upgrade to Enterprise, deal revenue attribution with Linear first, then compare Empirical after 90 days.
- **Migrating from GoHighLevel:** GHL "campaigns" are usually email or SMS sequences, not attribution containers. Map them to HubSpot workflows or sequences, and create Marketing Studio campaigns only for real initiatives.

## How to do it in HubSpot

**Marketing Studio (current, and the only option from 1 Feb 2027):**
1. **Marketing > Marketing Studio** > **Create**: "Generate campaign with AI" (fills name, goal, audience, budget and suggests assets and automations, which are not created in a published state), or "Create campaign" from scratch, from existing content, clone, or template (HubSpot KB: https://knowledge.hubspot.com/campaigns/create-campaigns-using-marketing-studio).
2. In the campaign canvas, add assets; use the "Ask anything" field with **Campaign agent** for planning help (HubSpot KB: https://knowledge.hubspot.com/campaigns/use-campaign-agent-in-marketing-studio).
3. From the campaign Overview tab you can export details, filter, clone a campaign with its assets, or delete it (HubSpot KB: https://knowledge.hubspot.com/campaigns/manage-campaigns-in-marketing-studio).
4. Review results on the **Analyze** tab: topline revenue, ROI, influenced contacts, leads, total spend, influenced deals and attributed revenue by campaign (HubSpot KB: https://knowledge.hubspot.com/campaigns/analyze-campaign-performance).

**Legacy campaigns tool (until 1 Feb 2027):** Marketing > Campaigns > campaign > Attribution tab > Contact create, Deal create (Enterprise) or Revenue (HubSpot KB: https://knowledge.hubspot.com/campaigns/use-campaign-attribution-reports).

**Attribution reports:** Reports > Create report > Attribution > Contact Create, Deal Create, Deal Revenue or Order Revenue; choose the model, interaction types and filters (HubSpot KB: https://knowledge.hubspot.com/reports/create-attribution-reports).

**API, MCP and agent route:**
- Remote HubSpot MCP server: create and update campaigns (verified capability). Prefer MCP for creating the campaign shell and associating assets an agent has drafted.
- Campaigns API (see https://developers.hubspot.com/docs/api-reference/latest/marketing/campaigns/guide): create campaigns, set properties including `hs_utm`, and manage asset associations (https://developers.hubspot.com/changelog/new-campaign-api-updates).
- Check after 1 Feb 2027 whether any campaign endpoints or property names changed with the Marketing Studio move; we found no developer changelog about it as of 28 Dec 2026.

## Pitfalls

- Building new process documentation around the legacy campaigns screens a month before they are sunset.
- Creating a campaign per email; reports become noise.
- UTMs typed by hand with different cases and spellings (`Facebook`, `facebook`, `fb`).
- Comparing first touch numbers from one report with linear numbers from another.
- Using Jan 2026 or older advice about U-shaped and W-shaped models without checking the model list in the account.
- Expecting AI-generated campaigns in Marketing Studio to be ready to publish; they are suggestions.
- Treating attribution as proof of cause.

## Agent notes

- Before 1 Feb 2027: inventory campaigns (names, dates, UTM values, associated assets) so nothing is lost if the move changes the UI. After that date, use Marketing Studio paths only.
- Creating a campaign is internal and safe; publishing the assets inside it (emails, pages, posts, ads) is externally visible and needs approval.
- Never change a live campaign's UTM value without telling the operator; existing tracked links keep the old value.
- Check the account tier before building attribution dashboards; do not promise deal or revenue attribution below Marketing Hub Enterprise.
- When AI in Marketing Studio suggests assets and automations, list them for the operator; do not publish them in bulk.

## Sources

- HubSpot KB: Campaigns FAQ (sunset notice), https://knowledge.hubspot.com/campaigns/campaigns-faq
- HubSpot KB: Create campaigns (updated 1 Dec 2026), https://knowledge.hubspot.com/campaigns/create-campaigns
- HubSpot KB: Create campaigns using Marketing Studio (updated 18 Dec 2026), https://knowledge.hubspot.com/campaigns/create-campaigns-using-marketing-studio
- HubSpot KB: Manage campaigns in Marketing Studio, https://knowledge.hubspot.com/campaigns/manage-campaigns-in-marketing-studio
- HubSpot KB: Campaign agent in Marketing Studio, https://knowledge.hubspot.com/campaigns/use-campaign-agent-in-marketing-studio
- HubSpot KB: Analyze performance across campaigns in Marketing Studio, https://knowledge.hubspot.com/campaigns/analyze-campaign-performance
- HubSpot KB: Analyze individual campaign performance, https://knowledge.hubspot.com/campaigns/analyze-campaigns
- HubSpot KB: Understand campaigns, https://knowledge.hubspot.com/campaigns/understand-campaigns
- HubSpot KB: Associate assets with a campaign (2023), https://knowledge.hubspot.com/campaigns/associate-assets-and-content-with-a-campaign
- HubSpot KB: Manage campaign UTM values, https://knowledge.hubspot.com/campaigns/manage-your-campaign-utm-values
- HubSpot KB: Campaign attribution reports, https://knowledge.hubspot.com/campaigns/use-campaign-attribution-reports
- HubSpot KB: Create attribution reports (updated 4 Dec 2026), https://knowledge.hubspot.com/reports/create-attribution-reports
- HubSpot KB: Understand attribution reporting, https://knowledge.hubspot.com/reports/understand-attribution-reporting
- HubSpot KB: Interaction types for attribution, https://knowledge.hubspot.com/reports/select-interaction-types-for-your-attribution-reports
- HubSpot Developers changelog: Campaign API updates (Jul 2025), https://developers.hubspot.com/changelog/new-campaign-api-updates
- Neighbourhood (consultant): Marketing Studio replaces Campaigns on 1 February (21 Dec 2026), https://www.nbh.co/learn/hubspot-campaigns-marketing-studio-1-february-2027
- HubSpot Community: Product updates for November 2026, https://community.hubspot.com/t/hubspot-product-updates-for-november-2026/166292
- Video: The Gist, Use HubSpot Marketing Campaigns to Track ROI (Oct 2025), https://www.youtube.com/watch?v=DUAxT7RNGZ4
- Video: HubSpot Admin HUG, Beyond First Touch: Multi-Touch Attribution (Ryan Gunn), https://www.youtube.com/watch?v=iIaB-6KkQYE
- Video: Neighbourhood Co., Q1 Attribution Reporting, HubSpot User Group 2026, https://www.youtube.com/watch?v=IhC1jPyx9Vw
