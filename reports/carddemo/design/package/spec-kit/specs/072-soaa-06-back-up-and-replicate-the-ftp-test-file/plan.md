# Implementation plan: Back up and replicate the FTP test file (SOAA-C06)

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

- SOAA-BR-061: A scheduled copy of the FTP test data into its existing backup location (for example an object-storage copy or a snapshot). It must read without exclusive locks, so other jobs can keep reading and writing both.
- SOAA-BR-062: A scheduled step that runs after the backup and copies it into the existing internal-reader copy location, also without exclusive locks.

## Decision tables

None.
