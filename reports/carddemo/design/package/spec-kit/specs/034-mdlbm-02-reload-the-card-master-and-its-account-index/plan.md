# Implementation plan: Reload the card master and its account index (MDLBM-C02)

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

- MDLBM-BR-003: A scheduled job puts card access in the online application into maintenance (or takes a lock) and empties or recreates the card table, keyed on the 16-character card number. It then bulk-loads every record from the card source file and re-enables online card access.
- MDLBM-BR-004: Give the card table a non-unique secondary index on account ID, built or refreshed after the load, so that cards can be listed by account.

## Decision tables

None.
