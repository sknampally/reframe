# Implementation plan: Print sorted transaction category balance report (ADER-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job.

## Data model

None found in the source.

## Design notes

- ADER-BR-016: A scheduled job that first takes a full, versioned snapshot of the category balances (a new backup generation each run, with earlier ones kept) and builds the report from that snapshot, replacing the previous report.

## Decision tables

None.
