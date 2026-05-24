# Data Model

The baseline schema is expressed as SQL migration placeholders and JSON
fixtures. Tables:

- `investigations`
- `workspaces`
- `artifacts`
- `sources`
- `provenance_records`
- `entities`
- `relationships`
- `claims`
- `reviews`
- `redactions`
- `locations`
- `export_packages`
- `audit_events`

Seed fixture keys:

- `investigation`
- `artifacts`
- `entities`
- `claims`

Every future ingestion path must record source permission, provenance,
timestamp, synthetic/public/private classification, and retention rules.
