# Implementation plan: Load transaction types and categories into keyed files (TTRDM-C17)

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

- TTRDM-BR-164: Before loading, the job clears or recreates the transaction type lookup, keyed on the 2-character type code. It treats a missing lookup as normal rather than as an error.
- TTRDM-BR-165: A bulk load copies every record of the transaction type reference file into the keyed lookup. It reads the file without locking others out and blocks other use of the lookup until the load finishes, for example inside one transaction or by swapping in a new table.
- TTRDM-BR-166: Before loading, the job clears or recreates the transaction category lookup, keyed on the type code plus category code (the first 6 characters). It treats a missing lookup as normal rather than as an error.
- TTRDM-BR-167: A bulk load copies every record of the transaction category reference file into the keyed lookup. It reads the file without locking others out and blocks other use of the lookup until the load finishes.

## Decision tables

None.
