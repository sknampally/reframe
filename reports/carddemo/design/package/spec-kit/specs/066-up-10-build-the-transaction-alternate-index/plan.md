# Implementation plan: Build the transaction alternate index (UP-C10)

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

- UP-BR-057: A non-unique database index on the transaction processed-timestamp column, maintained automatically on insert and update.
- UP-BR-058: Programs query transactions through that index (ordered or ranged by processed timestamp); no separate access object is needed.
- UP-BR-059: Build the index over all existing transactions as part of the schema migration and record the outcome in the migration log.

## Decision tables

None.
