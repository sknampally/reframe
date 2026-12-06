# Implementation plan: Publish statements as PDF (ASGD-C06)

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

- ASGD-BR-035: A scheduled job triggered by completion of the statement creation job; the conversion step runs unconditionally.
- ASGD-BR-036: A text-to-PDF conversion (any PDF library) reading the text statement output in shared, read-only mode and writing a PDF alongside it, in place of the TXT2PDF routine.

## Decision tables

None.
