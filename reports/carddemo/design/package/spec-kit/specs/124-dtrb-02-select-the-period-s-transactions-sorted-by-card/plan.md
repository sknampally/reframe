# Implementation plan: Select the period's transactions sorted by card (DTRB-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of DTRB-C04 Print transaction details with page, account and grand totals.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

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

- DTRB-BR-005: The report needs its input in ascending card number order. A query against the latest backup, filtered on processing date and ordered by card number, is enough. The selected transactions keep the same fields as the backup, and no separate stored copy is needed unless it is wanted for re-runs.
- DTRB-BR-007: The report step runs only after the selection succeeds, as the next step of the same scheduled job. It needs keyed lookups to the card-to-account cross-reference, the transaction types and the transaction categories, and it reads the reporting start and end dates from the date parameter.
- DTRB-BR-008: Store each run's report as a new, retained report version in a fixed-width printable layout of 133-character lines. Publish it only when the run succeeds and discard it when the run fails, so readers never see a partial report.

## Decision tables

None.
