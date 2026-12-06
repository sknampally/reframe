# Design: Extract transaction types and categories to reference files (TTRDM-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job for the operations team first keeps a backup of the previous transaction type and category reference files, then publishes fresh files of every transaction type and category from the database, for loading elsewhere. It must never replace a reference file before the previous one is safely backed up, and never leave a partial file behind when an extract fails.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-156 | Back up previous transaction type file | design note | THE transaction type reference extract SHALL first copy the previous transaction type file AWS.M2.CARDDEMO.TRANTYPE.PS into a new cataloged generation of AWS.M2.CARDDEMO.TRANTYPE.BKUP, of fixed 60-byte records, which keeps the last 5 generations. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:29-38, app/jcl/DEFGDGD.jcl:27-31 |
| TTRDM-BR-157 | Back up previous transaction category file | design note | WHEN the transaction type backup ended with return code 0, THE transaction type reference extract SHALL copy the previous transaction category file AWS.M2.CARDDEMO.TRANCATG.PS into a new cataloged generation of AWS.M2.CARDDEMO.TRANCATG.PS.BKUP, of fixed 60-byte records, which keeps the last 5 generations. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:40-49, app/jcl/DEFGDGD.jcl:50-54 |
| TTRDM-BR-158 | Extract transaction types to reference file | design note | WHEN both backups ended with return code 0, THE transaction type reference extract SHALL delete the previous run's files AWS.M2.CARDDEMO.TRANTYPE.PS and AWS.M2.CARDDEMO.TRANCATG.PS. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:50-61, app/app-transaction-type-db2/jcl/TRANEXTR.jcl:63-91 |
| TTRDM-BR-159 | Extract transaction types to reference file | business rule | WHEN every earlier step, including that deletion, ended with return code 0, THE transaction type extract SHALL write every transaction type, ordered by type code, to a new file AWS.M2.CARDDEMO.TRANTYPE.PS. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:50-61, app/app-transaction-type-db2/jcl/TRANEXTR.jcl:63-91 |
| TTRDM-BR-160 | Extract transaction types to reference file | design note | THE transaction type extract SHALL write each type as one 60-character record: type code, the description padded to 50 characters, and '00000000'. It SHALL catalog the file when the step ends normally and delete it when the step abends. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:50-61, app/app-transaction-type-db2/jcl/TRANEXTR.jcl:63-91 |
| TTRDM-BR-161 | Extract transaction categories to reference file | business rule | WHEN no earlier step of the reference extract ended with a return code above 4, THE transaction category extract SHALL write every row of the transaction type category table, ordered by type code and category, to a new file AWS.M2.CARDDEMO.TRANCATG.PS. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:95-122 |
| TTRDM-BR-162 | Extract transaction categories to reference file | design note | THE transaction category extract SHALL write each category as one 60-character record: type code, category code, the description padded to 50 characters, and '0000'. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:95-122 |
| TTRDM-BR-163 | Extract transaction categories to reference file | error handling | THE transaction category extract SHALL catalog the new file when the step ends normally and delete it when the step abends. | medium | app/app-transaction-type-db2/jcl/TRANEXTR.jcl:95-122 |

### Worked examples

- TTRDM-BR-156: existing backup generations = 5 → A sixth generation is created from TRANTYPE.PS and the oldest is scratched.
- TTRDM-BR-157: transaction type backup return code = 0 → A new category backup generation is created.
- TTRDM-BR-157: transaction type backup return code = 4 → The category backup is skipped.
- TTRDM-BR-158: backup return codes = 0 and 0 → Both previous reference files are deleted.
- TTRDM-BR-159: earlier return codes = all 0 → The transaction type file is rebuilt from the table.
- TTRDM-BR-159: category backup return code = 4 → The transaction type extract is skipped.
- TTRDM-BR-161: highest earlier return code = 4 → The category extract runs.
- TTRDM-BR-161: highest earlier return code = 8 → The category extract is skipped.
- TTRDM-BR-163: step outcome = abend → AWS.M2.CARDDEMO.TRANCATG.PS is deleted.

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


## Design notes

- TTRDM-BR-156: The first step of the scheduled extract job copies the current transaction type reference file into versioned backup storage that keeps the last 5 versions.
- TTRDM-BR-157: Once the transaction type backup succeeds, the job copies the current transaction category reference file into its own versioned backup storage that keeps the last 5 versions.
- TTRDM-BR-158: Only once both backups have succeeded does the job remove the previous transaction type and category reference files, so the new extracts can take their place. An atomic replace that keeps the old file until the new one is ready serves the same purpose.
- TTRDM-BR-160: The transaction type extract writes fixed-width 60-character records (2-character type code, 50-character description, '00000000'). It writes to a temporary location and publishes the file only when the step completes, removing it if the step fails.
- TTRDM-BR-162: The transaction category extract writes fixed-width 60-character records (2-character type code, 4-character category code, 50-character description, '0000') in the layout the downstream load expects.

## Open questions

- SME-284: In the reference data extract job, the transaction category extract runs as long as no earlier step ended worse than a warning (return code 4). The transaction type extract and the category backup run only if every earlier step ended cleanly (return code 0). Should the category extract also require a clean finish, or is the looser condition intended? (Batch operations / reference data owner) On TTRDM-BR-163, TTRDM-BR-156, TTRDM-BR-157, TTRDM-BR-160.
- SME-285: The reference data extract job has a step that removes the previous files before the transaction type extract runs, but no rule describes it. Which files should it remove, and what should it do when a file is not there? (Batch operations) On TTRDM-BR-163, TTRDM-BR-156, TTRDM-BR-157, TTRDM-BR-160.
- SME-286: In the reference data extract job, the comment on the category extract step calls it the transaction type extract, and the job's heading calls the whole job a database unload. Are these labels just mistakes to correct, or do they point to a different intended scope? (Application team) On TTRDM-BR-163, TTRDM-BR-156, TTRDM-BR-157, TTRDM-BR-160.
- DEF-140: Is this intended? Every other step needs all earlier steps to end with 0, but the category extract still runs when an earlier step ends with 4. So a warning in the transaction type extract still produces a category file. Its comment also calls it the transaction type extract. (Subject-matter expert) On TTRDM-BR-163.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (11 in all).