---
title: "Users, teams and permissions: seats, permission sets, teams, record access, brands, agent users"
area: crm-data-admin-reporting
topics:
  - seats
  - users
  - permission-sets
  - teams
  - record-access
  - partitioning
  - brands
  - agent-users
  - connected-apps
tiers:
  - "Any paid tier: seats (View-only free and unlimited), users, teams, per-user permissions"
  - "Enterprise: permission sets (per the current teams KB), most asset partitioning, property audit and field-level controls"
  - "Marketing Hub Enterprise: Brands (multi-brand in one account, replacing business units)"
  - "Flexible seats-and-credits accounts: GTM Seat and Ops Seat (Ops Seat on Professional and Enterprise only)"
sources:
  - https://knowledge.hubspot.com/account-management/manage-seats
  - https://knowledge.hubspot.com/account-management/use-your-hubspot-subscription
  - https://knowledge.hubspot.com/account-management/add-hubspot-users
  - https://knowledge.hubspot.com/user-management/hubspot-user-permissions-guide
  - https://knowledge.hubspot.com/user-management/create-permission-sets
  - https://knowledge.hubspot.com/user-management/create-and-manage-teams
  - https://knowledge.hubspot.com/branding/manage-your-brands-with-hubspot-brands
  - https://www.hubspot.com/flex-seats-and-credits-migration-faq
  - https://legal.hubspot.com/hubspot-product-and-services-catalog
  - https://www.youtube.com/watch?v=i6-C1EmkU9s
  - https://www.youtube.com/watch?v=smUE1r8F_CQ
  - https://www.youtube.com/watch?v=_xsGDuBqfec
  - https://www.youtube.com/watch?v=jjbylNd_ePk
updated: 2026-12-28
---

# Users, teams and permissions

Access design answers three questions: what each person pays for (seat), what they can do (permissions), and whose records and assets they see (teams, partitioning, brands). With AI agents acting in the portal, a fourth matters: which identity the agent acts as.

## What good looks like

1. **Know which pricing model the account is on before talking about seats.** Hub-based accounts (seats-based pricing since 5 March 2024) have View-only, Core, Sales, Service and Revenue seats, plus free Partner seats for the client's Solutions Partner (HubSpot KB: https://knowledge.hubspot.com/account-management/manage-seats; https://knowledge.hubspot.com/account-management/add-hubspot-users). Accounts on flexible seats-and-credits pricing bought from 1 Oct 2026 have GTM Seats (every account needs at least one, Super Admins must have one) and Ops Seats (Professional and Enterprise only, for automation, reporting and governance users), plus View-only; earlier flexible-pricing accounts may show Core Seats and Front Office Seats instead (HubSpot KB: https://knowledge.hubspot.com/account-management/use-your-hubspot-subscription, 2026-10-19). HubSpot's migration FAQ describes a single paid "HubSpot Seat" (https://www.hubspot.com/flex-seats-and-credits-migration-faq). Naming is in flux: read the account's own seat list.
2. **Give the cheapest seat that does the job.** View-only seats are free and unlimited and can view records, dashboards and reports and filter reports (HubSpot KB: https://knowledge.hubspot.com/account-management/manage-seats). Core seats "can do just about anything... except they don't have access to the advanced" hub tools, which need Sales or Service seats (Consultant view, The Gist, https://www.youtube.com/watch?v=i6-C1EmkU9s at 1:36). Owners and lenders who only read dashboards get View-only.
3. **Few Super Admins.** Two named humans, ideally. Super Admin can manage all users, tools and settings (HubSpot KB: https://knowledge.hubspot.com/user-management/create-permission-sets), creates association labels, configures the sales workspace and controls connected apps. Why: every Super Admin is a full-account risk, and so is every AI tool connected as one.
4. **Build role-based permission sets and assign them, do not hand-tune users.** Super Admins create permission sets (up to 100 per account); users with Add and edit users permission assign them; copying permissions does not assign paid seats (HubSpot KB: https://knowledge.hubspot.com/user-management/create-permission-sets). The current teams KB lists an Enterprise subscription for permission sets; accounts without them can edit permissions for several users at once (HubSpot KB: https://knowledge.hubspot.com/user-management/create-and-manage-teams). The Gist's advice: think the rep role through once, save it as a permission set, reuse it for every new rep (https://www.youtube.com/watch?v=i6-C1EmkU9s at 3:38).
5. **Lock the dangerous permissions.** Bulk delete, export, import, workflow edit, property settings and user management should sit with ops or admin roles only. Deleting records in bulk from an index page needs the bulk delete permission (HubSpot KB: https://knowledge.hubspot.com/user-management/hubspot-user-permissions-guide). Note that "View" permissions are not the same as a View-only seat (same KB).
6. **Use teams for record visibility, team record layouts, workspace tabs and navigation.** Each user has a main team and can have additional teams (HubSpot KB: https://knowledge.hubspot.com/user-management/create-and-manage-teams). Teams unlock team-specific record views, sales workspace tab exclusions, dashboards assigned to teams and navigation assigned to teams (see views-and-workspaces.md; https://www.youtube.com/watch?v=_xsGDuBqfec at 9:02).
7. **Use Brands for separate brands, not separate portals.** Brands lets one Marketing Hub Enterprise account run distinct brands, each with its own visual identity, assets, contacts, tracking code and email subscription preferences; an opt-out applies only to the brand the contact interacted with (HubSpot KB: https://knowledge.hubspot.com/branding/manage-your-brands-with-hubspot-brands). Brands replaced the older Business Units add-on.
8. **Offboard by reassigning first, deactivating second.** Consultants routinely find "deactivated users still being assigned to active client records to active deals" and fix "assignment issues from deactivated users" (MergeYourData, https://www.youtube.com/watch?v=jjbylNd_ePk at 1:56 and 6:51). Reassign owned contacts, deals, tasks and sequences, then deactivate.
9. **Give AI agents their own least-privilege identity.** The HubSpot connector for Claude "can only see the permissions you have": two people connecting the same tool see different data based on their own permissions, and actions are traceable in audit logs, attributable to the user and the connector (Anthropic and HubSpot presenters, Admin HUG, https://www.youtube.com/watch?v=smUE1r8F_CQ at 12:01 to 13:00). Admins manage what each connected app can access under Settings > Integrations > Connected apps > Manage access, a list of per-scope toggles (same video at 18:00 to 19:00). Recommendation (our practice): connect agents through a dedicated user such as "Agent - Claude" with a permission set limited to the objects and actions the agent's job needs, never as a Super Admin.

## Use cases

**Funding/loans.**
- Teams: Setters, Closers, Sales managers, Operations. Setters see and edit owned leads and contacts, team-only visibility on deals, no export, no bulk delete. Closers own deals; can view team leads. Managers: view everything, edit team, reports and dashboards. Operations: import, export, workflows, properties. Super Admin: owner plus one ops lead.
- Seats: closers and setters need Sales Hub seats if they use the sales workspace, sequences or forecasting; the business owner gets View-only for dashboards. Lenders and brokers are records, never users.
- Agent user: one dedicated user for the AI agent with setter-level edit rights on leads and contacts plus deal read, so it can triage and update stages without touching settings.

**Solar installer (Australia).**
- Teams: Sales consultants, Operations and install, Service, Marketing. Installers in the field get Core seats if they update jobs in the mobile app; subcontract electricians do not get logins (share job sheets instead). Marketing team has Marketing Hub access only; Partner seat for the agency.
- Record access: sales consultants see owned deals and team sites; operations sees all installs; service sees all tickets and sites.
- If the installer runs a second brand (for example a separate battery or electrical brand) on Marketing Hub Enterprise, use Brands instead of a second portal.

## How to do it in HubSpot

**Users and seats.** Settings > Users & Teams > Create user (or select a user) > assign seat > set permissions or a permission set > send invite. Deactivate or reinvite from the same screen (HubSpot KB: https://knowledge.hubspot.com/account-management/add-hubspot-users; The Gist, https://www.youtube.com/watch?v=i6-C1EmkU9s at 8:25).

**Permission sets.** Settings > Users & Teams > Permission Sets tab > Create Permission Set > name it on the Access tab > choose Make Super Admin or set access per tool and object (HubSpot KB: https://knowledge.hubspot.com/user-management/create-permission-sets).

**Teams.** Settings > Users & Teams > Teams tab > Create team > add users; set each user's main team (HubSpot KB: https://knowledge.hubspot.com/user-management/create-and-manage-teams).

**Brands.** Settings > Brands > Multi-Brand > Create new Brand (Super Admin, Marketing Hub Enterprise) (HubSpot KB: https://knowledge.hubspot.com/branding/manage-your-brands-with-hubspot-brands).

**Connected apps and AI connectors.** Settings > Integrations > Connected apps > select the app > Manage access (https://www.youtube.com/watch?v=smUE1r8F_CQ at 18:00).

**API route.**
- Users: legacy `/settings/v3/users` (list, create, update, deactivate), teams at `/settings/v3/users/teams`, permission sets exposed as roles at `/settings/v3/users/roles`. Owners for record assignment: the owners API (`hshub crm owners`, or legacy `/crm/v3/owners`, unsupported from Sept 2027).
- Service Keys (beta) and project-based apps act with the scopes granted; MCP acts as the connecting user. Map each to a clear identity.

**MCP and Agent CLI.** Agents should read users, teams and owners (to assign records correctly) but not create users, change seats or edit permissions; those are billing and security decisions for a human Super Admin.

## Pitfalls

- **Seats cost money the moment they are assigned.** Assigning a paid seat can raise the invoice; seat swaps and credits are billing actions.
- **Changing a user to View-only turns off email logging** for that user (HubSpot KB: https://knowledge.hubspot.com/account-management/manage-seats).
- **"View" permission confusion.** A Core seat user with view-only object permissions is not a View-only seat user; check both settings when access looks wrong.
- **Shared logins** break audit trails and violate HubSpot's terms; every human and every agent gets its own user.
- **Teams built from the org chart** rather than access needs create odd visibility. Build teams around who should see which records.
- **Super Admin cannot be given a custom navigation** and always sees everything (https://www.youtube.com/watch?v=_xsGDuBqfec at 9:02 to 10:00), one more reason to keep Super Admins few.
- **Pre-2024 permission guides** predate seats-based pricing and the 2026 flexible seat names; their seat advice is wrong for current accounts.

## Agent notes

- Identify the agent's HubSpot identity at session start (user, connected app or service key) and its permissions; if an action fails with a permissions error, report it, do not look for another account to use.
- Never grant yourself or any integration Super Admin, never create users or assign paid seats, never change permission sets without written approval from the account owner.
- When assigning owners in bulk, read the owners list first (`hshub crm owners`) and assign only active users; flag records owned by deactivated users.
- Check the user's seat before automating a feature for them (for example, sales workspace or sequences need Sales Hub Professional or Enterprise seats).
- Remind the client to require two-factor authentication for every user in security settings; agents should never handle 2FA codes for other users.

## Sources

- HubSpot KB, Assign and manage seats (2025-09-03): https://knowledge.hubspot.com/account-management/manage-seats
- HubSpot KB, Use your HubSpot subscription, flexible seats-and-credits pricing (2026-10-19): https://knowledge.hubspot.com/account-management/use-your-hubspot-subscription
- HubSpot KB, Add and update users: https://knowledge.hubspot.com/account-management/add-hubspot-users
- HubSpot KB, User permissions guide: https://knowledge.hubspot.com/user-management/hubspot-user-permissions-guide
- HubSpot KB, Create and assign permission sets: https://knowledge.hubspot.com/user-management/create-permission-sets
- HubSpot KB, Create and manage teams: https://knowledge.hubspot.com/user-management/create-and-manage-teams
- HubSpot KB, Brands: https://knowledge.hubspot.com/branding/manage-your-brands-with-hubspot-brands
- HubSpot, Flexible seats-and-credits migration FAQ: https://www.hubspot.com/flex-seats-and-credits-migration-faq
- HubSpot Products and Services Catalog (seat prices): https://legal.hubspot.com/hubspot-product-and-services-catalog
- The Gist, How to Manage Users and Teams in HubSpot, 2025-10-27: https://www.youtube.com/watch?v=i6-C1EmkU9s
- HubSpot Admin HUG, HubSpot Connector for Claude, 2026-10-26: https://www.youtube.com/watch?v=smUE1r8F_CQ
- HubSpot Admin HUG, Personalized Navigation and Admin Controls, 2026-08-06: https://www.youtube.com/watch?v=_xsGDuBqfec
- MergeYourData, 30-day cleanup, 2026-02-05: https://www.youtube.com/watch?v=jjbylNd_ePk
