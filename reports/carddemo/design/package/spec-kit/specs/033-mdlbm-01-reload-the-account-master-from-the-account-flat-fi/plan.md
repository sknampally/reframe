# Implementation plan: Reload the account master from the account flat file (MDLBM-C01)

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

- MDLBM-BR-001: A scheduled reload job first empties or recreates the account table, keyed on the 11-character account number. If no previous table or data exists, the job carries on without treating that as an error.
- MDLBM-BR-002: Bulk-insert every record of the account source file into the emptied account table, without blocking other readers of the source file.

## Decision tables

None.
