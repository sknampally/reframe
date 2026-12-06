# Implementation plan: Run the pending authorization database unload job (CAPAM-C20)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of CAPAM-C19 Unload pending authorization summaries and details to extract files.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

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

- CAPAM-BR-190: The scheduled unload job replaces the previous root and child extracts. It should write to new names and swap them in on success rather than deleting first, and it must not fail when no previous extracts exist.
- CAPAM-BR-191: The job runs the unload of #19 with read-only access to the live store while online work continues. It writes summaries (100-byte records) and authorizations with their account number (206-byte records) to the two new extracts.

## Decision tables

None.
