---
title: "Reporting and dashboards: report builders, datasets and Data Studio, dashboards, attribution, forecasting, report hygiene"
area: crm-data-admin-reporting
topics:
  - custom-report-builder
  - unified-report-builder
  - datasets
  - data-studio
  - dashboards
  - attribution
  - forecasting
  - reusable-metrics
  - report-hygiene
tiers:
  - "Any tier: standard reports and dashboards (dashboard and report counts differ by edition; see the catalog)"
  - "Professional or Enterprise: custom report builder, reports from saved views"
  - "Sales Hub Professional or Enterprise: forecast tool and forecast categories"
  - "Marketing Hub (and Content Hub) Enterprise: contacts created and deal created attribution reports; new attribution models released to Enterprise first"
  - "Data Hub (formerly Operations Hub): datasets and Data Studio; warehouse sources such as Snowflake and BigQuery on higher tiers"
sources:
  - https://knowledge.hubspot.com/reports/create-reports-with-the-custom-report-builder
  - https://knowledge.hubspot.com/reports/create-custom-reports
  - https://knowledge.hubspot.com/data-management/build-and-activate-datasets-in-data-studio
  - https://knowledge.hubspot.com/data-management/create-and-use-datasets
  - https://knowledge.hubspot.com/reports/create-attribution-reports
  - https://knowledge.hubspot.com/reports/understand-attribution-reporting
  - https://knowledge.hubspot.com/object-settings/create-and-use-association-labels
  - https://knowledge.hubspot.com/object-settings/set-default-index-page-views
  - https://knowledge.hubspot.com/prospecting/add-multiple-dashboards-in-the-sales-workspace
  - https://legal.hubspot.com/hubspot-product-and-services-catalog
  - https://www.youtube.com/watch?v=wR4oF1KzYaw
  - https://www.youtube.com/watch?v=yRGtODimby0
  - https://www.youtube.com/watch?v=stHi2AXQUH0
  - https://www.youtube.com/watch?v=3DnsnvzQlfY
  - https://www.youtube.com/watch?v=tfUuanqMFq4
  - https://www.youtube.com/watch?v=-4o0PgZMQ28
  - https://www.youtube.com/watch?v=AQRJb6rv5Vc
  - https://www.youtube.com/watch?v=cQ2DYQH5HdI
  - https://www.youtube.com/watch?v=8CUPXe-q7G4
  - https://www.youtube.com/watch?v=-cKqb4CVzyE
updated: 2026-12-28
---

# Reporting and dashboards

Reports are where bad data becomes visible, which is why reporting is the last topic in this folder and depends on all the others. A report is only as trustworthy as the lifecycle definitions, pipeline stages and properties underneath it.

## What good looks like

1. **Start from the decisions, not the builder.** The Gist's rule: the person building reports is often not the person using them, so agree what each audience needs first (Consultant view, https://www.youtube.com/watch?v=AQRJb6rv5Vc at 0:52 to 1:12). Write each KPI's definition (numerator, denominator, date property, filters) before building it.
2. **Use the simplest builder that answers the question.** In order: a report view on an index page (turn a saved table into a chart without rebuilding filters) (Kyle Jepson, https://www.youtube.com/watch?v=-cKqb4CVzyE at 8:01); a single-object report; the custom report builder for multiple data sources and association labels (HubSpot KB: https://knowledge.hubspot.com/reports/create-reports-with-the-custom-report-builder); datasets when you need reusable, governed fields or cross-object formulas. Creating a report from a saved view needs Professional or Enterprise (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-default-index-page-views).
3. **Expect one report builder.** HubSpot's reporting team is merging the single object builder, custom report builder and AI report creation into a "unified report builder" with "one front door", entering private beta the week after the session (video published 28 Aug 2026), with work on formulas, data bucketing and performance in the custom report builder, "our most used" builder (Sarib Haroon, HubSpot product manager, Admin HUG, https://www.youtube.com/watch?v=wR4oF1KzYaw at 0:48, 1:33, 3:33 and 9:15). Click paths may change through 2027.
4. **Build datasets for governed metrics.** Datasets let you pre-build the fields people should report on and use row and summary functions that reach across record types, taking calculated properties "to the next level" (David Benson, Traction AI, at the HubSpot Admin HUG, https://www.youtube.com/watch?v=yRGtODimby0 at 0:46, 2:25 and 3:50). The presenters' advice: get comfortable with single-object reports first, then move to datasets for cross-object comparisons (same video at 47:59). Why: a dataset is a single definition of "funded volume" that every report reuses.
5. **Use Data Studio when the numbers live outside HubSpot.** Data Studio builds datasets from external sources such as Google Sheets, Snowflake and data sync apps and activates them in segments, workflows and reports (HubSpot KB: https://knowledge.hubspot.com/data-management/build-and-activate-datasets-in-data-studio). Spreadsheets in Google Sheets and Excel 365 can update datasets automatically, and combined data can sync back into the CRM (HubSpot Spotlight, https://www.youtube.com/watch?v=stHi2AXQUH0 at 0:00 to 0:40). Warehouses supported: Snowflake, BigQuery and S3 (HubSpot product team, https://www.youtube.com/watch?v=3DnsnvzQlfY at 9:38).
6. **Put key metrics where people already work.** HubSpot added reusable metrics in the CRM and on dashboards in late 2026; SmartBug recommends placing the key metrics at the top of index pages and dashboards for managers who do not live in HubSpot (Consultant view, SmartBug, https://www.youtube.com/watch?v=8CUPXe-q7G4 at 21:36 to 22:15). Sales workspace can also show dashboards assigned by team (HubSpot KB: https://knowledge.hubspot.com/prospecting/add-multiple-dashboards-in-the-sales-workspace).
7. **One dashboard per audience and cadence.** Daily rep dashboard, weekly manager pipeline review, monthly leadership revenue. Each has an owner, a description, and shared access by team. The Gist starts sales dashboards with a closed deal overview (count and revenue) and revenue versus goal (https://www.youtube.com/watch?v=AQRJb6rv5Vc at 2:25 and 4:00).
8. **Set goals before building goal reports.** Goal attainment reports need goals set in HubSpot, "otherwise this goal attainment report just isn't going to be giving you the oomph" (HubSpot, How to Create Accurate Sales Forecasts, 2024, https://www.youtube.com/watch?v=-4o0PgZMQ28 at 2:54).
9. **Forecast with categories or calibrated probabilities, and track submissions.** The forecast tool supports forecast categories as an alternative to stage probability, shows rep and team submitted forecasts, and a weighted pipeline view (https://www.youtube.com/watch?v=-4o0PgZMQ28 at 1:58, 3:56 and 7:07). The forecast tool works only on deals, so revenue must stay on deals (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-custom-objects).
10. **Choose attribution reports by question.** HubSpot now offers contacts created attribution (formerly called contact attribution, the top-of-funnel lens), deal created attribution and revenue attribution, with nine attribution models built on interaction positions, plus a data-driven model custom to the portal's data (Justin Kim, HubSpot product manager, Admin HUG, https://www.youtube.com/watch?v=tfUuanqMFq4 at 7:38, 10:01 and 25:50). New attribution models were going to Enterprise first while credits-based pricing is piloted (same video at 48:44). The KB lists contact attribution for Marketing Hub and Content Hub Enterprise and deal create attribution for Marketing Hub Enterprise (HubSpot KB: https://knowledge.hubspot.com/reports/create-custom-reports).
11. **Use association labels to slice relationships.** In custom reports you can pick which association labels to include and use the label as an axis, breakdown or filter (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-and-use-association-labels).

## Use cases

**Funding/loans (setters and closers).**
- Setter dashboard (daily): leads worked, connect rate, appointments booked, show rate, qualified rate, by setter (Lead object reports, owner = setter).
- Closer dashboard (weekly): deals created, stage conversion, funded volume and count, average days to fund (stage calculated properties), win rate by product type, by closer.
- Lender dashboard (monthly): custom report with deals as primary source and lender companies as secondary, filtered by association labels "Submitted to" and "Funded by"; approval rate and average offer by lender. If per-submission terms live on a custom Lender submission object, report from that object instead.
- Revenue: funded volume versus goal, commission totals (calculation property), renewals pipeline.
- Data hygiene widget: deals in Funded without Funded amount; leads disqualified without reason.

**Solar installer (Marketing Hub + CRM).**
- Marketing: leads by source and campaign, contacts created attribution (Enterprise only), cost per lead when ads are connected, form conversion rates. HubSpot Academy builds a custom marketing dashboard from Reporting > Reports > Marketing analytics, with form conversion rate reports and UTM parameters for traffic sources (https://www.youtube.com/watch?v=cQ2DYQH5HdI at 0:52, 1:20 and 5:37).
- Sales: assessments booked, quote rate, close rate by consultant, average system size, price per watt, lost reasons.
- Operations: installs by stage, average days from contract to install, grid approval lag, installs scheduled next 14 days (calendar view plus report).
- Service: tickets by type, warranty claims by inverter brand (association from ticket to Site to deal line items).

## How to do it in HubSpot

**Custom report (UI).** Reporting > Reports > Create report > Custom report builder > choose primary and secondary data sources (optionally association labels) > drag fields to axes, breakdowns and filters > save to a dashboard (HubSpot KB: https://knowledge.hubspot.com/reports/create-reports-with-the-custom-report-builder). Custom reports refresh on a schedule rather than instantly (the older KB says about every two hours: https://knowledge.hubspot.com/reports/create-custom-reports).

**Datasets.** Data Management > Data Studio > Create dataset (or Datasets in older navigation) > choose sources > add fields and formulas > name and describe > build reports from it (HubSpot KB: https://knowledge.hubspot.com/data-management/build-and-activate-datasets-in-data-studio; https://knowledge.hubspot.com/data-management/create-and-use-datasets).

**Dashboards.** Reporting > Dashboards > Create dashboard (from template or blank) > add reports > set dashboard filters > Share with users or teams > optionally schedule email delivery. The catalog sets dashboard and report limits by edition (https://legal.hubspot.com/hubspot-product-and-services-catalog).

**Forecasting.** Sales > Forecast; configure in Settings > Forecast (forecast categories, goals, pipelines) (https://www.youtube.com/watch?v=-4o0PgZMQ28).

**Attribution.** Reporting > Reports > Create report > Attribution; pick report type and model (HubSpot KB: https://knowledge.hubspot.com/reports/create-attribution-reports; definitions: https://knowledge.hubspot.com/reports/understand-attribution-reporting). The attribution KB dates from 2022 with later renames; check names in the live UI.

**AI assistance.** Breeze can build reports from a prompt (Consultant view, SmartBug: "you just need to know how to prompt Breeze", https://www.youtube.com/watch?v=8CUPXe-q7G4 at 11:25), and the Breeze data agent (beta) helps draw insights from CRM and external data; test for inaccuracies (Consultant view, Neighbourhood, https://www.youtube.com/watch?v=-k2_K01R6Zo at 0:50).

**API, MCP and Agent CLI.** There is no general public API for creating custom reports or dashboards; agents build them through computer use in app.hubspot.com, or compute numbers directly from CRM data (CRM search at up to 5 requests per second, exports, or MCP reads) and report them outside HubSpot. When an agent's number disagrees with a dashboard, compare filters, date property and association scope before assuming either is wrong.

## Pitfalls

- **Date property mismatches.** "Deals closed this month" by close date versus by date entered Closed won give different answers. Write the date property into every report description.
- **Association double counting.** A deal with three associated contacts appears three times in a contact-based report. Choose the primary source deliberately and use association labels (for example, Primary borrower) to scope.
- **Reports on unreliable properties.** Report only on fields with high fill rates; otherwise fix data first (see imports-exports-data-quality.md).
- **Dashboard sprawl.** Dashboards nobody opens still confuse people and count toward limits; review quarterly (account cleanup can also target reports on Enterprise).
- **Attribution tier traps.** Contacts created and deal created attribution need Enterprise; Professional accounts see simpler source reports.
- **Pre-2024 report tutorials** (for example HubSpot's own "Reports and Dashboards Tutorial (2024)" published in November 2023) show older builder screens; logic carries over, clicks do not.

## Agent notes

- Before building or changing a report, read its data sources, filters, date property and owner; never edit a shared leadership dashboard without approval, clone it instead.
- Record every KPI definition in the client's knowledge file, and use the same definition when computing numbers via API.
- For computed answers, state the filters used ("funded deals, close date in December 2026, pipeline New funding, excludes renewals").
- Report creation through computer use: snapshot before and after, and leave the report in a folder named "Agent drafts" for human review until approved.
- Mind the CRM search limits when computing metrics: 5 requests per second per account and at most 10,000 results per query; use exports for large historical pulls.

## Sources

- HubSpot KB, Custom report builder (2024-11-05): https://knowledge.hubspot.com/reports/create-reports-with-the-custom-report-builder
- HubSpot KB, Create custom reports (older overview with attribution tiers): https://knowledge.hubspot.com/reports/create-custom-reports
- HubSpot KB, Build and activate datasets in Data Studio (2025-09-03): https://knowledge.hubspot.com/data-management/build-and-activate-datasets-in-data-studio
- HubSpot KB, Create and use datasets: https://knowledge.hubspot.com/data-management/create-and-use-datasets
- HubSpot KB, Attribution reports (2022, renamed types): https://knowledge.hubspot.com/reports/create-attribution-reports
- HubSpot KB, Association labels in reports: https://knowledge.hubspot.com/object-settings/create-and-use-association-labels
- HubSpot Products and Services Catalog: https://legal.hubspot.com/hubspot-product-and-services-catalog
- Sarib Haroon (HubSpot), Reporting Overhaul, Admin HUG, 2026-08-28: https://www.youtube.com/watch?v=wR4oF1KzYaw
- HubSpot Admin HUG, Supercharge Your Reporting with Datasets, 2025-01-21: https://www.youtube.com/watch?v=yRGtODimby0
- HubSpot Spotlight, Data Studio, Fall 2025: https://www.youtube.com/watch?v=stHi2AXQUH0
- HubSpot, Inside Data Hub, INBOUND 2025: https://www.youtube.com/watch?v=3DnsnvzQlfY
- Justin Kim (HubSpot), Attribution Reporting, Admin HUG, 2026-09-03: https://www.youtube.com/watch?v=tfUuanqMFq4
- HubSpot, How to Create Accurate Sales Forecasts, 2024-07-29: https://www.youtube.com/watch?v=-4o0PgZMQ28
- The Gist, Build Sales Dashboards That Track Growth, 2025-07-28: https://www.youtube.com/watch?v=AQRJb6rv5Vc
- HubSpot Academy, How to Build a Custom Marketing Dashboard, 2025-07-15: https://www.youtube.com/watch?v=cQ2DYQH5HdI
- SmartBug, SmartTake December 2026: https://www.youtube.com/watch?v=8CUPXe-q7G4
- Kyle Jepson (HubSpot), Admin Essentials, INBOUND 2025: https://www.youtube.com/watch?v=-cKqb4CVzyE
- Neighbourhood, How to Use HubSpot's Breeze Data Agent, 2025-11-18: https://www.youtube.com/watch?v=-k2_K01R6Zo
