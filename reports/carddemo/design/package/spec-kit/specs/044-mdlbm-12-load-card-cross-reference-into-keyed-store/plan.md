# Implementation plan: Load card cross-reference into keyed store (MDLBM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds MDLBM-C04 Index the card cross-reference by account**, which only move or prepare data for this capability: their business needs are built here.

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

- MDLBM-BR-061: A scheduled reload job drops or truncates the cross-reference table and its account index, carrying on if they are absent, and recreates the table keyed on the 16-character card number.
- MDLBM-BR-062: Bulk-insert every record of the cross-reference source file into the new table, using shared (non-exclusive) reads of the source.

## Decision tables

None.
