---
title: "Forecasting and sales analytics"
area: sales-service-commerce-ai
topics:
  - forecast tool and forecast categories
  - multiple forecast types
  - forecast submissions and history
  - goals and quota attainment
  - sales dashboards and reports
  - speed-to-lead and rep scorecards
  - MRR and ARR reporting
  - AI forecast projections and Breeze-built reports
tiers:
  - "Forecast tool: Sales Hub or Service Hub Professional or Enterprise; assigned Sales or Service seat to use it and to create goals; Super Admin to set it up (HubSpot KB)"
  - "Breeze forecast projections: beta, Sales Hub or Service Hub Professional or Enterprise (HubSpot KB)"
  - "Revenue Hub MRR and ARR reports: Revenue Hub (formerly Commerce Hub)"
sources:
  - https://knowledge.hubspot.com/forecast/set-up-the-forecast-tool
  - https://knowledge.hubspot.com/forecast/use-the-forecast-tool
  - https://knowledge.hubspot.com/forecast/create-a-forecast-to-view-multiple-outcomes
  - https://knowledge.hubspot.com/forecast/improve-forecasting-with-ai-projections
  - https://www.youtube.com/watch?v=DUwEovgjDA8
  - https://www.youtube.com/watch?v=AQRJb6rv5Vc
  - https://www.youtube.com/watch?v=MWEBE9rg_NA
  - https://www.youtube.com/watch?v=QmdCysmqbfc
  - https://www.youtube.com/watch?v=hd1ANqJ0z8I
  - https://www.youtube.com/watch?v=REIbp2iH9wI
  - https://www.youtube.com/watch?v=8CUPXe-q7G4
  - https://www.youtube.com/watch?v=8-ePBepOQsE
updated: 2026-12-28
---

# Forecasting and sales analytics

Labels: **[Official]** = HubSpot KB, developer docs, pricing or HubSpot-run sessions. **[Consultant]** = partner or creator opinion.

## What good looks like

1. **Fix the pipeline before you trust the forecast.** [Official] The forecast tool uses deal stages (or forecast categories) and their probabilities to weigh deals; weighting comes from stage probabilities in pipeline settings (HubSpot KB: https://knowledge.hubspot.com/forecast/use-the-forecast-tool; HubSpot Academy, https://www.youtube.com/watch?v=DUwEovgjDA8 at 06:00). [Consultant] Dirty pipelines (overdue close dates, stalled and orphan deals) distort both the AI deal score and the forecast (HubSpot Excellence, https://www.youtube.com/watch?v=MWEBE9rg_NA at 07:30). Why: the forecast can only be as honest as close dates, amounts and stages.

2. **Submit forecasts on a rhythm and study your own history.** [Official] Check forecast submission history before submitting to see whether you chronically over- or under-call; drill into a rep and select the deals included so misses can be explained deal by deal; use deal score to favor likely deals (HubSpot Academy, same video at 01:30). Why: calibration improves only when you compare calls with outcomes.

3. **Add forecast types when finance needs a different lens.** [Official] The default forecast uses deal amount and close date; Super Admins can add forecasts using other date and currency amount properties, such as recognized revenue or commission (HubSpot KB: https://knowledge.hubspot.com/forecast/create-a-forecast-to-view-multiple-outcomes). HubSpot Academy cites up to five forecast types (same video at 00:00).

4. **Set goals on leading indicators by role, not only revenue.** [Official] Goals can target deals created, calls and meetings booked by role, with templates, notifications, deal splits and team contributions (HubSpot Academy, same video at 03:00 and 04:30). Why: a setter controls meetings booked, not revenue closed.

5. **Plan the dashboard as a list of questions first.** [Consultant] Write the reports a sales leader needs (in a text box on the dashboard) before building; start with closed deals and revenue, average deal size, and deal creation versus target gauges, then breakdowns by source, owner and deal type (The Gist, https://www.youtube.com/watch?v=AQRJb6rv5Vc at 01:00 to 03:00). Why: dashboards built from available charts answer nobody's question.

6. **Capture the fields your reports need at the stage where they are known.** [Consultant] You can only report on what you capture; required stage properties (source, deal type, pain points) make breakdowns possible (The Gist, same video at 03:00; The Gist, https://www.youtube.com/watch?v=8-ePBepOQsE at 04:30). Stamp source on the lead at creation and require disqualification reasons (Nuwar Logic, https://www.youtube.com/watch?v=QmdCysmqbfc at 11:00).

7. **Report speed to lead and rep scorecards.** [Consultant] Nuwar Logic's maturity model ends in speed-to-lead and rep scorecard reports that show SLA performance by owner (same HubSpot Live session at 15:00). Why: what managers review weekly gets fixed.

8. **Agree one definition of MRR and ARR with finance first.** [Official] HubSpot's Revenue Hub team recommends agreeing a single MRR and ARR definition with finance before reporting, and auditing 25 recently closed deals for time from close to first payment (HubSpot, https://www.youtube.com/watch?v=hd1ANqJ0z8I at 07:00 and 10:00). Revenue Hub added canned MRR and ARR waterfall reports in June 2026, with custom report builder support as a follow-up (HubSpot Admin HUG, https://www.youtube.com/watch?v=REIbp2iH9wI at 36:00).

9. **Use AI forecasts as a second opinion.** [Official] The Breeze forecast projects future sales from the last three months of closed-won deals and is in beta (HubSpot KB: https://knowledge.hubspot.com/forecast/improve-forecasting-with-ai-projections). [Consultant] SmartBug reports reusable metrics and Breeze-built custom reports (beta) in December 2026 (https://www.youtube.com/watch?v=8CUPXe-q7G4 at 21:00 and 24:00); check every AI-built report's filters before sharing it.

## Use cases

**Funding and loans, setter-closer.**
- Default forecast on deal amount (funded amount) plus a second forecast type on a custom currency property "Expected commission", which is what the business actually earns.
- Setter goals: meetings booked and meetings held per week. Closer goals: funded deals and funded amount per month. Report show rate by setter and close rate by closer.
- Dashboard questions: Which lead sources produce funded deals, not just applications? How long from application to funding? Which lenders approve which profiles? Speed to lead by setter.

**Solar installer in Australia.**
- Forecast type on a custom date property "Expected install month" so operations sees install capacity, alongside the default close-date forecast for sales.
- Lead vendor ROI report: lead cost (from the "Lead cost" property) versus closed-won revenue by "Lead vendor", plus contact rate and time to first call per vendor. This decides which vendors to keep buying from.
- Rep goals on site assessments booked and proposals sent, not only signed contracts.
- Tier note: the forecast tool and goals need Sales Hub Professional seats; with CRM plus Marketing Hub only, build pipeline reports from deal data instead.

## How to do it in HubSpot

**Forecast (UI).** Sales > Forecast (HubSpot Academy, https://www.youtube.com/watch?v=DUwEovgjDA8 at 00:00). A Super Admin sets the forecast deal amount, forecast categories per pipeline (or uses stages), revenue goals and visible columns (HubSpot KB: https://knowledge.hubspot.com/forecast/set-up-the-forecast-tool). Users need Forecast permissions and a Sales or Service seat (HubSpot KB: https://knowledge.hubspot.com/forecast/use-the-forecast-tool).

**Goals and reports (UI).** Create goals from templates by role; build reports in the report builder and group them on dashboards; use the weighted forecast category, weighted pipeline forecast and quota attainment reports as a starting set (HubSpot Academy, same video at 04:30 to 07:30).

**API route.** There is no documented public API for forecast submissions or for building dashboards. Pull the underlying data instead: deals via `/crm/objects/2026-09/deals` and the CRM search endpoint (5 requests per second per account), plus stage history properties, then compute win rates and cycle times outside HubSpot if needed. Goals are a CRM object type (`0-74` in the object type list); check the 2026-09 reference for which operations are supported before writing goals.

**MCP.** Use the remote MCP server for read-heavy analysis (pull deals, owners, activities) and summarize outside HubSpot. Reports that leaders use daily should still live in HubSpot dashboards so everyone sees the same numbers.

## Pitfalls

- Open deals with past close dates and amounts left at zero.
- Stage probabilities never checked against actual win rates per stage.
- Comparing pipelines whose stages mean different things.
- Deal splits or team contributions counted twice in custom reports.
- Multi-currency portals reporting without the company currency conversion.
- MRR built on deals without billing frequency on line items, which leaves MRR blank (see quotes-products-commerce.md).
- Older content: forecast tool screenshots from before 2024 show an older layout and fewer forecast options.

## Agent notes

- **Read-only analysis is safe;** changing stage probabilities, forecast categories, goals or submitted forecasts affects commission and board reporting. Ask first and record the before and after values.
- **When computing metrics,** exclude test and duplicate deals, use the closed-won date for revenue timing, and state the filters you used in the output.
- **Big data pulls:** page through CRM search slowly (5 requests per second) or use exports for full history.
- **AI-built reports:** verify filters, date ranges and pipelines before anyone relies on them.

## Sources

- HubSpot KB, Set up the forecast tool (updated 2026-09-09): https://knowledge.hubspot.com/forecast/set-up-the-forecast-tool
- HubSpot KB, Use the forecast tool (updated 2026-08-07): https://knowledge.hubspot.com/forecast/use-the-forecast-tool
- HubSpot KB, Create a forecast to view multiple outcomes: https://knowledge.hubspot.com/forecast/create-a-forecast-to-view-multiple-outcomes
- HubSpot KB, Improve forecasting with AI projections (beta): https://knowledge.hubspot.com/forecast/improve-forecasting-with-ai-projections
- HubSpot Academy, Why Most Sales Forecasts Fail (2025-09-16): https://www.youtube.com/watch?v=DUwEovgjDA8
- The Gist, Build Sales Dashboards That Track Growth (2025-07-28): https://www.youtube.com/watch?v=AQRJb6rv5Vc
- HubSpot Excellence, How to Clean Up Your HubSpot Pipeline in 2026: https://www.youtube.com/watch?v=MWEBE9rg_NA
- HubSpot Live, Lead Management Mastery, UNBOUND 2026: https://www.youtube.com/watch?v=QmdCysmqbfc
- HubSpot, Contract to Cash, UNBOUND 2026 (2026-11-02): https://www.youtube.com/watch?v=hd1ANqJ0z8I
- HubSpot Admin HUG, Commerce Hub Became Revenue Hub (2026-06-25): https://www.youtube.com/watch?v=REIbp2iH9wI
- SmartBug, What's New in HubSpot, December 2026: https://www.youtube.com/watch?v=8CUPXe-q7G4
- The Gist, Optimize Your Sales Pipeline Configuration: https://www.youtube.com/watch?v=8-ePBepOQsE
