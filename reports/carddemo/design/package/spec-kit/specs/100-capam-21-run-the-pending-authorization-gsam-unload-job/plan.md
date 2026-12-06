# Implementation plan: Run the pending authorization GSAM unload job (CAPAM-C21)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of CAPAM-C17 Extract pending authorizations to summary and detail files.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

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

- CAPAM-BR-193: The scheduled job runs the extract of #17 with read-only access to the live store, writing summaries to the root recovery file and authorizations to the child recovery file. The file locations are job parameters.
- CAPAM-BR-194: The job checks at the start that both recovery files exist and fails if they do not. It holds an exclusive lock on them for the whole run and never deletes or rotates them, even when the run fails.

## Decision tables

None.
