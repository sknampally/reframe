# Design: Set up reference data backup generations (TTRDM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job for the operations team takes a new backup version of the disclosure group, transaction category and transaction type reference data, so earlier versions can be recovered. It must never take a backup after an earlier step of the job has failed.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-151 | Load first disclosure group backup generation | design note | WHEN every earlier step of the backup setup job ended with return code 0, THE Transaction Reference History Setup SHALL copy the disclosure group file (AWS.M2.CARDDEMO.DISCGRP.PS) into a new generation of the disclosure group backup (AWS.M2.CARDDEMO.DISCGRP.BKUP) of fixed 50-byte records and catalog it. Otherwise it SHALL skip the copy. | medium | app/jcl/DEFGDGD.jcl:70-89 |
| TTRDM-BR-152 | Load first transaction category backup generation | design note | WHEN every earlier step of the backup setup job ended with return code 0, THE Transaction Reference History Setup SHALL copy the transaction category file (AWS.M2.CARDDEMO.TRANCATG.PS) into a new generation of the transaction category backup (AWS.M2.CARDDEMO.TRANCATG.PS.BKUP) of fixed 60-byte records and catalog it. Otherwise it SHALL skip the copy. | medium | app/jcl/DEFGDGD.jcl:47-66 |
| TTRDM-BR-153 | Load first transaction type backup generation | design note | WHEN the step that defines the transaction type backup group (up to 5 generations) ended with return code 0, THE Transaction Reference Data Backup Setup SHALL copy the transaction type file (AWS.M2.CARDDEMO.TRANTYPE.PS) into a new generation of the transaction type backup (AWS.M2.CARDDEMO.TRANTYPE.BKUP) of fixed 60-byte records and catalog it. Otherwise it SHALL skip the copy. | medium | app/jcl/DEFGDGD.jcl:24-43 |

### Worked examples

- TTRDM-BR-151: earlier steps return codes = all 0 → The first backup generation of the disclosure groups is created and cataloged.
- TTRDM-BR-151: transaction category group definition return code = 12; disclosure group definition return code = 0 → No disclosure group backup is created.
- TTRDM-BR-152: earlier steps return codes = all 0 → The first backup generation of the transaction categories is created and cataloged.
- TTRDM-BR-152: transaction type group definition return code = 12 → No transaction category backup is created.
- TTRDM-BR-153: backup group definition return code = 0 → The first backup generation of the transaction types is created and cataloged.
- TTRDM-BR-153: backup group definition return code = 12 (group already exists) → No backup generation is created.

## Decision tables

#### Backup setup copies by earlier step result

| Earlier steps' return codes | Backup copies made | Rule |
|---|---|---|
| All earlier steps 0 | Disclosure group copied to new DISCGRP.BKUP generation (50-byte records) and cataloged | TTRDM-BR-151 |
| All earlier steps 0 | Transaction category copied to new TRANCATG.PS.BKUP generation (60-byte records) and cataloged | TTRDM-BR-152 |
| Transaction type backup group definition step 0 | Transaction type copied to new TRANTYPE.BKUP generation (60-byte records) and cataloged | TTRDM-BR-153 |
| Any earlier step not 0 | **Gap:** The rules say each copy is skipped but not how the job reports or recovers from the skipped backup. | |


## Design notes

- TTRDM-BR-151: A step in the scheduled backup job copies the current disclosure group reference data into a new, registered backup version. The step runs only if every earlier step succeeded and is skipped otherwise.
- TTRDM-BR-152: A step in the scheduled backup job copies the current transaction category reference data into a new, registered backup version. The step runs only if every earlier step succeeded and is skipped otherwise.
- TTRDM-BR-153: The job sets up versioned backup storage for transaction types that keeps up to 5 versions, then copies the current transaction type reference data into a new version. The copy runs only if setting up the storage succeeded and is skipped otherwise.

## Open questions

- SME-238: How many generations should be kept for the transaction type, transaction category and disclosure group backup histories, and when should old generations expire? (Batch operations / data retention owner) On TTRDM-BR-151, TTRDM-BR-152, TTRDM-BR-153.
- SME-239: Should the reference-file backup job copy any file only if every earlier step succeeded? Or should each file's copy depend only on its own backup history being set up? (Batch operations team) On TTRDM-BR-151, TTRDM-BR-152, TTRDM-BR-153.
- DEF-138: Is this intended? The step that defines the disclosure group backup has no condition and always runs, but its load step tests every earlier step. So a failure in the transaction type or category steps (for example, a group that already exists on a rerun) still blocks the disclosure group backup, even when its own group was just defined. (Subject-matter expert) On TTRDM-BR-151.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).