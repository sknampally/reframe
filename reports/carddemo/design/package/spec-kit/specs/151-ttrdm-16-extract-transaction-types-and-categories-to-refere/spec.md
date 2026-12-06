# Feature specification: Extract transaction types and categories to reference files

**Feature:** TTRDM-C16 · Transaction Type Reference Data Maintenance · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C16)

As an operations team member, I want the transaction type and category tables extracted to flat reference files after backing up the previous files, so that the latest reference data can be loaded elsewhere and the old version is kept.

A scheduled job for the operations team first keeps a backup of the previous transaction type and category reference files, then publishes fresh files of every transaction type and category from the database, for loading elsewhere. It must never replace a reference file before the previous one is safely backed up, and never leave a partial file behind when an extract fails.

**Acceptance scenarios:**

1. **Given** existing backup generations: 5, **when** the transaction type reference extract processes these inputs, **then** A sixth generation is created from TRANTYPE.PS and the oldest is scratched. (TTRDM-C16-AC-01)
2. **Given** transaction type backup return code: 0, **when** the transaction type reference extract processes these inputs, **then** A new category backup generation is created. (TTRDM-C16-AC-02)
3. **Given** transaction type backup return code: 4, **when** the transaction type reference extract processes these inputs, **then** The category backup is skipped. (TTRDM-C16-AC-03)
4. **Given** backup return codes: 0 and 0, **when** the transaction type reference extract processes these inputs, **then** Both previous reference files are deleted. (TTRDM-C16-AC-04)
5. **Given** earlier return codes: all 0, **when** the transaction type extract processes these inputs, **then** The transaction type file is rebuilt from the table. (TTRDM-C16-AC-05)
6. **Given** category backup return code: 4, **when** the transaction type extract processes these inputs, **then** The transaction type extract is skipped. (TTRDM-C16-AC-06)
7. **Given** highest earlier return code: 4, **when** the transaction category extract processes these inputs, **then** The category extract runs. (TTRDM-C16-AC-07)
8. **Given** highest earlier return code: 8, **when** the transaction category extract processes these inputs, **then** The category extract is skipped. (TTRDM-C16-AC-08)
9. **Given** step outcome: abend, **when** the transaction category extract processes these inputs, **then** AWS.M2.CARDDEMO.TRANCATG.PS is deleted. (TTRDM-C16-AC-09)
10. **Given** transaction type '01' with description 'Purchase', **when** the transaction type extract writes it, **then** the file holds one 60-character record: '01', then 'Purchase' padded with spaces to 50 characters, then '00000000' (TTRDM-C16-AC-10)
11. **Given** transaction category '0001' of transaction type '01' with description 'Regular Sales Draft', **when** the transaction category extract writes it, **then** the file holds one 60-character record: '01', then '0001', then 'Regular Sales Draft' padded with spaces to 50 characters, then '0000' (TTRDM-C16-AC-11)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C16-N-01**: The system shall keep the previous transaction type and transaction category reference files as new backup versions, keeping the last 5 of each, before replacing them. (restates TTRDM-REQ-F-142, TTRDM-REQ-F-143)
- **TTRDM-C16-N-02**: The system shall replace the previous reference files only after both backups have succeeded. (restates TTRDM-REQ-F-144)
- **TTRDM-C16-N-03**: The system shall publish a reference file with every transaction type, in type code order, and one with every transaction category, in type code and category order, from the current reference data. (restates TTRDM-REQ-F-145, TTRDM-REQ-F-147)
- **TTRDM-C16-N-04**: The system shall write each transaction type as its type code, its description padded to 50 characters and '00000000'. It shall write each transaction category as its type code, its category code, its description padded to 50 characters and '0000'. (restates TTRDM-REQ-F-146, TTRDM-REQ-F-148)
- **TTRDM-C16-N-05**: The system shall publish a reference file only when its extract completes, and discard the file when the extract fails. (restates TTRDM-REQ-F-149)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-142** (design note): The system shall keep the previous transaction type and transaction category reference files as new backup versions, keeping the last 5 of each, before replacing them. *As built today:* The system shall first copy the previous transaction type file AWS.M2.CARDDEMO.TRANTYPE.PS into a new cataloged generation of AWS.M2.CARDDEMO.TRANTYPE.BKUP, of fixed 60-byte records, which keeps the last 5 generations. Rules: TTRDM-BR-156.
- **TTRDM-REQ-F-143** (design note): The system shall keep the previous transaction type and transaction category reference files as new backup versions, keeping the last 5 of each, before replacing them. *As built today:* When the transaction type backup ended with return code 0, the system shall copy the previous transaction category file AWS.M2.CARDDEMO.TRANCATG.PS into a new cataloged generation of AWS.M2.CARDDEMO.TRANCATG.PS.BKUP, of fixed 60-byte records, which keeps the last 5 generations. Rules: TTRDM-BR-157.
- **TTRDM-REQ-F-144** (design note): The system shall replace the previous reference files only after both backups have succeeded. *As built today:* When both backups ended with return code 0, the system shall delete the previous run's files AWS.M2.CARDDEMO.TRANTYPE.PS and AWS.M2.CARDDEMO.TRANCATG.PS. Rules: TTRDM-BR-158.
- **TTRDM-REQ-F-145** (business rule): The system shall publish a reference file with every transaction type, in type code order, and one with every transaction category, in type code and category order, from the current reference data. *As built today:* When every earlier step, including that deletion, ended with return code 0, the system shall write every transaction type, ordered by type code, to a new file AWS.M2.CARDDEMO.TRANTYPE.PS. Rules: TTRDM-BR-159.
- **TTRDM-REQ-F-146** (design note): The system shall write each transaction type as its type code, its description padded to 50 characters and '00000000'. It shall write each transaction category as its type code, its category code, its description padded to 50 characters and '0000'. *As built today:* The system shall write each transaction type as one 60-character record: type code, the description padded to 50 characters, and '00000000'. Rules: TTRDM-BR-160.
- **TTRDM-REQ-F-147** (business rule): The system shall publish a reference file with every transaction type, in type code order, and one with every transaction category, in type code and category order, from the current reference data. *As built today:* When no earlier step of the reference extract ended with a return code above 4, the system shall write every row of the transaction type category table, ordered by type code and category, to a new file AWS.M2.CARDDEMO.TRANCATG.PS. Rules: TTRDM-BR-161.
- **TTRDM-REQ-F-148** (design note): The system shall write each transaction type as its type code, its description padded to 50 characters and '00000000'. It shall write each transaction category as its type code, its category code, its description padded to 50 characters and '0000'. *As built today:* The system shall write each transaction category as one 60-character record: type code, category code, the description padded to 50 characters, and '0000'. Rules: TTRDM-BR-162.
- **TTRDM-REQ-F-149** (error handling): The system shall publish a reference file only when its extract completes, and discard the file when the extract fails. *As built today:* If a transaction type or transaction category extract step abends, then the system shall delete the new file, and otherwise catalog it when the step ends normally. Rules: TTRDM-BR-163, TTRDM-BR-160.

### Business rules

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

### Key entities

None found in the source.

### Needs clarification

- SME-284: In the reference data extract job, the transaction category extract runs as long as no earlier step ended worse than a warning (return code 4). The transaction type extract and the category backup run only if every earlier step ended cleanly (return code 0). Should the category extract also require a clean finish, or is the looser condition intended? (Batch operations / reference data owner) On TTRDM-BR-163, TTRDM-BR-156, TTRDM-BR-157, TTRDM-BR-160.
- SME-285: The reference data extract job has a step that removes the previous files before the transaction type extract runs, but no rule describes it. Which files should it remove, and what should it do when a file is not there? (Batch operations) On TTRDM-BR-163, TTRDM-BR-156, TTRDM-BR-157, TTRDM-BR-160.
- SME-286: In the reference data extract job, the comment on the category extract step calls it the transaction type extract, and the job's heading calls the whole job a database unload. Are these labels just mistakes to correct, or do they point to a different intended scope? (Application team) On TTRDM-BR-163, TTRDM-BR-156, TTRDM-BR-157, TTRDM-BR-160.
- DEF-140: Is this intended? Every other step needs all earlier steps to end with 0, but the category extract still runs when an earlier step ends with 4. So a warning in the transaction type extract still produces a category file. Its comment also calls it the transaction type extract. (Subject-matter expert) On TTRDM-BR-163.

### Decision table gaps

- Reference extract steps by earlier step results: The category extract (R38) still runs on return codes up to 4 while the type extract (R44) needs 0; confirm whether categories may be written when types were not.
- Reference extract steps by earlier step results: The rules skip the deletion of previous files but do not say how the failure is reported.
