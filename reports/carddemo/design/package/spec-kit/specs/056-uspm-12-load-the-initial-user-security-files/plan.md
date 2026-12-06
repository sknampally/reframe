# Implementation plan: Load the initial user security files (USPM-C12)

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

- USPM-BR-102: Keep the ten seed users as versioned seed data (a migration or seed script) for the user store, not as a fixed-length staging file.
- USPM-BR-105: Model the user store as a table keyed by the 8-character User ID. The seed job truncates or recreates it before loading, run on demand per environment.
- USPM-BR-108: Make the seed job idempotent and transactional: remove anything left by an earlier run, then load in one transaction that commits on success and rolls back on failure.

## Decision tables

None.
