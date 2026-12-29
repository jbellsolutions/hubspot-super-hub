# First sessions

Three runbooks for an agent's first real work in a HubSpot account. All three are read-only
until the account owner approves a written plan. `hshub` below means the CLI by its full path
(the path the installer printed, normally `~/hubspot-super-hub/hshub`, or `./hshub` inside the
repository). Pages that need the account number open once HubSpot is connected; before that,
`hshub open PAGE` gives the menu path to follow.

## 0. Connect the account

Follow [AGENTS.md](../AGENTS.md) section 4. In short: the owner creates a service key at
Development > Keys > Service keys with the read-only scopes listed there (contacts, companies,
deals, owners, notes, calls, emails, meetings, tasks, lists, communication preferences and
schemas), clicks Copy, and the agent runs `hshub connect --from-clipboard`. Confirm the Hub ID
it reports with the owner (if it says `account_details_readable: false`, confirm the contact
count and the Hub ID the owner reads in HubSpot, then `hshub connect --set-portal HUB_ID`).
Add write scopes later, one approved job at a time.

Several accounts (an agency with client portals): one file per account, for example
`hshub connect --from-clipboard --credentials-file ~/.config/hubspot-super-hub/clients/CLIENT.env`,
then `hshub --env-file ~/.config/hubspot-super-hub/clients/CLIENT.env whoami`. For accounts
outside the US data center, `whoami` reports the right app host and the clipboard connect
saves it, so dashboard links open the right data center.

## 1. Read-only health check (any account)

Goal: a plain-language report of what the account has, what is broken and what to fix first.
Nothing is changed.

1. Identity and plan: `hshub whoami`, then ask the owner which hubs, tiers and seats they
   have. The account details API reports type, currency, time zone, data hosting and UI host,
   but not tiers.
2. Model: `hshub crm schemas`, `hshub crm properties contacts`, `hshub crm properties deals`,
   `hshub crm pipelines deals`, `hshub crm pipelines tickets`, `hshub crm owners`.
3. Volume: `hshub crm search contacts --limit 1` (read `total`), and the same for companies,
   deals and tickets. For open deals with past close dates:
   `hshub crm search deals --filter closedate:LT:<now in epoch milliseconds> --filter hs_is_closed:EQ:false --limit 1`.
4. Governance: follow `hshub docs read playbook:crm-data-admin-reporting/governance-and-portal-audit`
   (sections A to J). Dashboard checks by computer use, read-only: `hshub open users_teams`,
   `hshub open connected_apps`, `hshub open audit_log`, `hshub open data_quality`,
   `hshub open duplicates`, `hshub open workflows`, `hshub open agent_hub_workflows`.
5. Report: counts, findings ranked by risk, and a fix plan with the approvals each fix needs.

Country notes:

- Australian accounts: HubSpot's native SMS doesn't work with Australian numbers, and HubSpot
  Payments isn't offered there (Stripe is the processor).
- Email to former customers needs a recorded consent basis under Australia's Spam Act. The
  same applies to Canada's CASL and to UK and EU rules
  (`hshub docs read playbook:marketing-automation-cms/marketing-contacts-and-compliance`).

## 2. Partial GoHighLevel migration audit

Goal: find out what history and texting can still be saved, measure what an earlier import
left behind, and write a backfill plan. Nothing is cancelled, deleted or imported.

1. **First, this week:** confirm with the owner that the GoHighLevel agency account, its
   sub-accounts and its LC Phone numbers still exist, and that nobody cancels or downgrades
   them.
   - A deleted LC Phone number can be restored only within 10 days.
   - GoHighLevel's CSV exports leave out SMS, call and email history and cut notes at 255
     characters. That history comes out only through the GoHighLevel API, and only while the
     account exists.
   - Read it read-only, for example with the companion toolkit
     [ghl-super-hub](https://github.com/jbellsolutions/ghl-super-hub).
2. HubSpot side, read-only:
   - `hshub whoami`, then the owner tells you the tier and seats.
   - Is there a unique `ghl_contact_id` (or similar) property? Run
     `hshub crm properties contacts` and look for one marked `hasUniqueValue`. Without one,
     backfills create duplicates for leads that have no email.
   - How records arrived: find the Record source property's internal name and values in
     `hshub crm properties contacts`, then count imported contacts with `hshub crm search`.
   - Duplicates: `hshub open duplicates`, and HubSpot's duplicate pairs through
     `data-quality@2027-03-beta:get-crm-data-quality-objects-duplicates-default`.
   - Owners and stages: `hshub crm owners`, `hshub crm pipelines deals`. Sample 20 imported
     deals and check owner, stage and amount.
   - Opt-outs: sample contacts who opted out in GoHighLevel and check their subscription
     status (`subscriptions@2026-09:get-communication-preferences-statuses-subscriberidstring`).
   - History: sample 20 contacts and check for notes, calls and communications with their
     original dates.
3. Texting: lay out the routes in
   `hshub docs read playbook:ghl-to-hubspot-migration/migration-playbook` section 6.
   - HubSpot's SMS add-on needs Sales or Service Hub Professional plus $75 a month. It is US
     only, allows 3 numbers on Professional and needs a new A2P registration.
   - Carrier and Twilio rules restrict lending messages on every platform.
   - The owner decides.
4. Deliverable: a gap report (what is missing, with counts) and a backfill plan in the
   playbook's import order, with a 50 to 100 record test batch first and the owner's approval
   for each batch.

## After any session

Tell the owner, in plain words, what you checked, the counts, what you changed (if anything,
with their approval) and anything that contradicted the playbooks. Keep a short dated record
of it wherever they keep project notes.
