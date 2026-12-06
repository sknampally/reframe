# Implementation plan: Set up reference data backup generations (TTRDM-C14)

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

- TTRDM-BR-151: A step in the scheduled backup job copies the current disclosure group reference data into a new, registered backup version. The step runs only if every earlier step succeeded and is skipped otherwise.
- TTRDM-BR-152: A step in the scheduled backup job copies the current transaction category reference data into a new, registered backup version. The step runs only if every earlier step succeeded and is skipped otherwise.
- TTRDM-BR-153: The job sets up versioned backup storage for transaction types that keeps up to 5 versions, then copies the current transaction type reference data into a new version. The copy runs only if setting up the storage succeeded and is skipped otherwise.

## Decision tables

#### Backup setup copies by earlier step result

| Earlier steps' return codes | Backup copies made | Rule |
|---|---|---|
| All earlier steps 0 | Disclosure group copied to new DISCGRP.BKUP generation (50-byte records) and cataloged | TTRDM-BR-151 |
| All earlier steps 0 | Transaction category copied to new TRANCATG.PS.BKUP generation (60-byte records) and cataloged | TTRDM-BR-152 |
| Transaction type backup group definition step 0 | Transaction type copied to new TRANTYPE.BKUP generation (60-byte records) and cataloged | TTRDM-BR-153 |
| Any earlier step not 0 | **Gap:** The rules say each copy is skipped but not how the job reports or recovers from the skipped backup. | |

