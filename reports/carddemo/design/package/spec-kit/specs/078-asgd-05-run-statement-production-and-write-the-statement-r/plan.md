# Implementation plan: Run statement production and write the statement reports (ASGD-C05)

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

- ASGD-BR-033: A scheduled job step that starts statement generation only after the preparation steps report success, reading transactions by card, card cross-references, accounts and customers.
- ASGD-BR-034: Write the text and HTML statement outputs to new files or objects per run, published atomically on success and removed on failure; the 80- and 100-byte record lengths need not be kept.

## Decision tables

None.
