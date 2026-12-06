# Implementation plan: Batch file transfer and job submission (SOAA-C05)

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

- SOAA-BR-057: A scheduled outbound file-transfer step: connect to the configured server (172.31.21.124) as carddemousr using credentials from a secret store, transfer in text mode and change to /ftpfolder. The server address, user and folder come from configuration. Listing the remote folder is diagnostic only.
- SOAA-BR-060: Start the follow-on job INTRDRJ2 by having the scheduler trigger it as a dependent job after this one, instead of copying job text to a reader.

## Decision tables

None.
