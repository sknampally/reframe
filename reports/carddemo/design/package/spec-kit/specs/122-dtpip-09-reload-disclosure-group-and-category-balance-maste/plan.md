# Implementation plan: Reload disclosure group and category balance masters (DTPIP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of DTPIP-C06 Calculate monthly interest per category balance.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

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

- DTPIP-BR-055: Clear the disclosure group rates (an already-empty store is not an error) and keep them keyed by group, transaction type and category.
- DTPIP-BR-056: Bulk-load all disclosure group rates from the source extract in one transaction, with no other writer during the load.
- DTPIP-BR-057: Clear the category balances (an already-empty store is not an error) and keep them keyed by account, transaction type and category.
- DTPIP-BR-058: Bulk-load all category balances from the source extract in one transaction, with no other writer during the load.

## Decision tables

None.
