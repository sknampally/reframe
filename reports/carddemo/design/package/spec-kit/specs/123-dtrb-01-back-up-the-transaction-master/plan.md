# Implementation plan: Back up the transaction master (DTRB-C01)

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

- DTRB-BR-001: A scheduled backup job reads every transaction as a consistent snapshot without locking out other readers or writers. It writes the snapshot to a new, numbered backup version and leaves earlier versions in place. A plain bulk export or database snapshot is enough; the new application does not need to copy the old copy-command setup.
- DTRB-BR-002: Each backup version holds every transaction field for field, with nothing filtered or changed, and its record count matches the source. Publish it atomically: write to a staging location, then promote it to the current version on success or delete it on failure. Downstream jobs must only ever see complete backups.

## Decision tables

None.
