# Implementation plan: Combine and reload the transaction master (DTPIP-C08)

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

- DTPIP-BR-049: A scheduled step that takes the latest backup of posted transactions and the latest system-generated (interest) transactions and merges them in transaction ID order. In a database this is an insert of the system transactions into the transaction table keyed by transaction ID.
- DTPIP-BR-051: Load every combined transaction into the transaction store keyed by transaction ID, as one transactional bulk load.
- DTPIP-BR-053: A one-off initial load (data migration) of the transaction store from the initial daily transaction data, keyed by transaction ID.
- DTPIP-BR-054: A non-unique secondary index on the transaction's processed timestamp, kept up to date by the database rather than rebuilt after each load.

## Decision tables

None.
