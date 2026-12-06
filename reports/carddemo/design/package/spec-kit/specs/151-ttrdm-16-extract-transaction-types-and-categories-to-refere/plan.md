# Implementation plan: Extract transaction types and categories to reference files (TTRDM-C16)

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

- TTRDM-BR-156: The first step of the scheduled extract job copies the current transaction type reference file into versioned backup storage that keeps the last 5 versions.
- TTRDM-BR-157: Once the transaction type backup succeeds, the job copies the current transaction category reference file into its own versioned backup storage that keeps the last 5 versions.
- TTRDM-BR-158: Only once both backups have succeeded does the job remove the previous transaction type and category reference files, so the new extracts can take their place. An atomic replace that keeps the old file until the new one is ready serves the same purpose.
- TTRDM-BR-160: The transaction type extract writes fixed-width 60-character records (2-character type code, 50-character description, '00000000'). It writes to a temporary location and publishes the file only when the step completes, removing it if the step fails.
- TTRDM-BR-162: The transaction category extract writes fixed-width 60-character records (2-character type code, 4-character category code, 50-character description, '0000') in the layout the downstream load expects.

## Decision tables

#### Reference extract steps by earlier step results

| Earlier steps' return codes | Step that runs | Rule |
|---|---|---|
| None (first step) | Previous TRANTYPE.PS copied to new TRANTYPE.BKUP generation | TTRDM-BR-156 |
| Transaction type backup 0 | Previous TRANCATG.PS copied to new TRANCATG.PS.BKUP generation | TTRDM-BR-157 |
| Both backups 0 | Previous TRANTYPE.PS and TRANCATG.PS deleted | TTRDM-BR-158 |
| Every earlier step, including the deletion, 0 | Transaction types written to new TRANTYPE.PS | TTRDM-BR-159 |
| No earlier step above 4 | Transaction categories written to new TRANCATG.PS | TTRDM-BR-161 |
| An earlier step ended with return code 1 to 4 | **Gap:** The category extract (R38) still runs on return codes up to 4 while the type extract (R44) needs 0; confirm whether categories may be written when types were not. | |
| A backup ended with a return code other than 0 | **Gap:** The rules skip the deletion of previous files but do not say how the failure is reported. | |

