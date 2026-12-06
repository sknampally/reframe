# Implementation plan: Reload the customer master from the customer flat file (MDLBM-C03)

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

- MDLBM-BR-005: A scheduled reload job empties or recreates the customer table, keyed on the 9-character customer ID, and bulk-inserts every record from the customer source file.
- MDLBM-BR-006: Before the load, the job switches online customer access to maintenance (or takes an exclusive lock). It switches access back on after the load, and the online application must handle the unavailable state.

## Decision tables

None.
