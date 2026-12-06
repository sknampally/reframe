# Implementation plan: Back up the pending authorization database (CAPAM-C16)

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

- CAPAM-BR-154: A scheduled backup job that replaces the previous backup of the pending authorization store. It should write the new backup under a new name and swap it in only when the run succeeds, so that a good backup is always there.
- CAPAM-BR-155: A full backup of the whole pending authorization store (summaries and their authorizations) taken while online work continues, for example a consistent database snapshot or export, using the store's own backup tooling.

## Decision tables

None.
