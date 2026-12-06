# Implementation plan: Run batch transaction type maintenance (TTRDM-C15)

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

- TTRDM-BR-154: A scheduled or on-demand batch job reads the request file and applies each request to the transaction type table in the application's database. It opens the request file read-only and shared, so other jobs can still read it.
- TTRDM-BR-155: The job needs a parser for the request file layout: an action code in position 1 (A, D, U or *), a 2-digit numeric type code in positions 2-3, and a description in positions 4-53. The layout can be replaced by a structured import format, as long as each request still carries the same three fields.

## Decision tables

None.
