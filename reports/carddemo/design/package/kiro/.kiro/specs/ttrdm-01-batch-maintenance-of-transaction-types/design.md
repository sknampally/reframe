# Design: Batch maintenance of transaction types (TTRDM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job lets reference data administrators add, update and delete transaction types in bulk from a file of maintenance records. Each record is acted on or rejected on its own, and the run always goes on to the end of the file. It must never stop part-way because of one bad record, and it must never report a clean run when any record was rejected or failed.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### TRANSACTION_TYPE

Table of COBTUPDT. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-001 | Route request by maintenance action type | business rule | WHEN a maintenance record's action code is 'A', 'U' or 'D', THE transaction type maintenance batch SHALL show 'ADDING RECORD', 'UPDATING RECORD' or 'DELETING RECORD' and add, update or delete the transaction type given in the record. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:109-130, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:91-99 |
| TTRDM-BR-002 | Route request by maintenance action type | business rule | WHEN a maintenance record's action code is '*', THE transaction type maintenance batch SHALL treat it as a comment, show 'IGNORING COMMENTED LINE' and make no database change. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:109-130, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:91-99 |
| TTRDM-BR-003 | Reject unrecognized maintenance action type | business rule | WHEN a maintenance record's action code is anything other than 'A', 'U', 'D' or '*', THE transaction type maintenance batch SHALL make no database change, show 'ERROR: TYPE NOT VALID', set the job return code to 4 and go on to the next record without stopping the job. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:109-130, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:91-99 |
| TTRDM-BR-004 | Add new transaction type | business rule | WHEN an add record ('A') is processed, THE transaction type maintenance batch SHALL insert the record's type code and description into the transaction type table and show 'RECORD INSERTED SUCCESSFULLY'. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:132-164, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233, app/app-transaction-type-db2/ddl/TRNTYPE.ddl:1-4 |
| TTRDM-BR-005 | Add new transaction type | error handling | WHEN the insert of a new transaction type fails with a database error (such as the type code already existing), THE transaction type maintenance batch SHALL show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code, set the job return code to 4 and continue with the next record. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:132-164, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233, app/app-transaction-type-db2/ddl/TRNTYPE.ddl:1-4 |
| TTRDM-BR-006 | Update transaction type description | business rule | WHEN an update record ('U') is processed and its type code exists, THE transaction type maintenance batch SHALL replace that type's description with the record's description and show 'RECORD UPDATED SUCCESSFULLY'. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:166-195, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233 |
| TTRDM-BR-007 | Update transaction type description | business rule | WHEN an update record's type code does not exist, THE transaction type maintenance batch SHALL show 'No records found.', set the job return code to 4 and continue with the next record. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:166-195, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233 |
| TTRDM-BR-008 | Delete transaction type | business rule | WHEN a delete record's type code does not exist, THE transaction type maintenance batch SHALL show 'No records found.', set the job return code to 4 and continue with the next record. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:196-226, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233, app/app-transaction-type-db2/ddl/TRNTYCAT.ddl:1-7 |
| TTRDM-BR-009 | Update transaction type description | error handling | WHEN an update fails with a database error, THE transaction type maintenance batch SHALL show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code, set the job return code to 4 and continue with the next record. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:166-195, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233 |
| TTRDM-BR-010 | Delete transaction type | business rule | WHEN a delete record ('D') is processed and its type code exists, THE transaction type maintenance batch SHALL delete that transaction type, ignoring the record's description, and show 'RECORD DELETED SUCCESSFULLY'. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:196-226, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233, app/app-transaction-type-db2/ddl/TRNTYCAT.ddl:1-7 |
| TTRDM-BR-011 | Delete transaction type | error handling | WHEN a delete fails with a database error, such as the type still having transaction type categories that refer to it, THE transaction type maintenance batch SHALL keep the type, show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code, set the job return code to 4 and continue. | high | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:196-226, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233, app/app-transaction-type-db2/ddl/TRNTYCAT.ddl:1-7 |
| TTRDM-BR-012 | Batch error policy: report and continue, return code 4 | error handling | WHEN any record in a run is rejected or fails, THE transaction type maintenance batch SHALL show the error, still process every remaining record to the end of the file, and end the job with return code 4 even if later records succeed. | medium | app/app-transaction-type-db2/cbl/COBTUPDT.cbl:91-99, app/app-transaction-type-db2/cbl/COBTUPDT.cbl:230-233 |

### Worked examples

- TTRDM-BR-001: action code = 'A'; transaction type = '07'; description = Refund adjustment → 'ADDING RECORD' is shown and type 07 is added
- TTRDM-BR-001: action code = 'D'; transaction type = '07' → 'DELETING RECORD' is shown and type 07 is deleted
- TTRDM-BR-002: action code = '*'; rest of record = any text → 'IGNORING COMMENTED LINE' is shown; the table is unchanged
- TTRDM-BR-003: action code = 'X'; transaction type = '01' → 'ERROR: TYPE NOT VALID' is shown, return code 4, next record is processed
- TTRDM-BR-007: action code = 'U'; transaction type = '99'; type 99 on table = no → 'No records found.' is shown, return code 4, next record is processed
- TTRDM-BR-008: action code = 'D'; transaction type = '99'; type 99 on table = no → 'No records found.' is shown, return code 4, next record is processed
- TTRDM-BR-010: action code = 'D'; transaction type = '07'; type 07 on table = yes, no categories → Type 07 is removed and 'RECORD DELETED SUCCESSFULLY' is shown
- TTRDM-BR-012: record 1 = 'A','08' (succeeds); record 2 = 'U','99' (type not on table); record 3 = 'D','08' (succeeds) → Type 08 is added then deleted, 'No records found.' is shown for 99, job ends with return code 4
- TTRDM-BR-012: all records = succeed → Job ends with return code 0

## Decision tables

#### Batch maintenance record outcome

| Action code | Type code exists | Database error | Batch result for the record | Rule |
|---|---|---|---|---|
| 'A' | - | No | Insert type code and description; show 'RECORD INSERTED SUCCESSFULLY' | TTRDM-BR-004 |
| 'A' | - | Yes (e.g. type code already exists) | Show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with code; return code 4; continue | TTRDM-BR-005 |
| 'U' | Yes | No | Replace description; show 'RECORD UPDATED SUCCESSFULLY' | TTRDM-BR-006 |
| 'U' | No | - | Show 'No records found.'; return code 4; continue | TTRDM-BR-007 |
| 'U' | - | Yes | Show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with code; return code 4; continue | TTRDM-BR-009 |
| 'D' | Yes | No | Delete type, ignoring description; show 'RECORD DELETED SUCCESSFULLY' | TTRDM-BR-010 |
| 'D' | No | - | Show 'No records found.'; return code 4; continue | TTRDM-BR-008 |
| 'D' | - | Yes (e.g. categories still refer to it) | Keep type; show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with code; return code 4; continue | TTRDM-BR-011 |
| '*' | - | - | Show 'IGNORING COMMENTED LINE'; no database change | TTRDM-BR-002 |
| Any other value | - | - | No database change; show 'ERROR: TYPE NOT VALID'; return code 4; continue | TTRDM-BR-003 |


## Design notes

None.

## Open questions

- SME-091: In the batch transaction-type maintenance run, what should happen to comment records (lines starting with '*')? Should they just be skipped, or should they be logged or counted? (Business analyst) On TTRDM-BR-002, TTRDM-BR-003, TTRDM-BR-005, TTRDM-BR-009, TTRDM-BR-011.
- SME-092: When one request in the batch transaction-type maintenance run fails, what should happen to the run? Should the rest of the requests still be processed? Should changes already applied in the run be kept (partial apply, ending with completion code 4) or all rolled back (all-or-nothing)? (Operations) On TTRDM-BR-012, TTRDM-BR-002, TTRDM-BR-003, TTRDM-BR-005, TTRDM-BR-009, TTRDM-BR-011.
- SME-093: When a transaction type is added successfully, should the run give any confirmation or counts? And what should happen when the type code being added already exists? (Business analyst) On TTRDM-BR-002, TTRDM-BR-003, TTRDM-BR-005, TTRDM-BR-009, TTRDM-BR-011.
- SME-094: The legacy batch maintenance run uses database subsystem DAZ1 and application plan CARDDEMO. What target environment and database access should the modernized system use in their place? (Infrastructure team) On TTRDM-BR-002, TTRDM-BR-003, TTRDM-BR-005, TTRDM-BR-009, TTRDM-BR-011.
- SME-095: How critical are the batch transaction-type maintenance action codes? Are they core to the system's purpose, or a rule that would be costly if wrong (top priority, P0)? (Business owner) On TTRDM-BR-003.
- SME-096: When a batch request updates a transaction type that does not exist, should it be reported as an error (return code 4), or should the type be added instead? (Business owner) On TTRDM-BR-009.
- DEF-025: Is this intended? The error message area is never cleared between records, so 'ERROR: TYPE NOT VALID' written over an earlier, longer database error message is shown with the tail of that earlier message after it; also the routine named as an abend only sets return code 4 and the job carries on. (Subject-matter expert) On TTRDM-BR-002, TTRDM-BR-003.
- DEF-064: Confirm this is deliberate: A failed insert is reported only by return code 4 and the job keeps going, although the error routine is named as an abend; other database warnings (positive codes) are passed over silently. (Subject-matter expert) On TTRDM-BR-005.
- DEF-065: Is this intended? The message area is not cleared before 'No records found.' is written, so after an earlier database error the message shows the tail of the old text (for example 'No records found.TRANSACTION_TYPE table. SQLCODE: -803'). (Subject-matter expert) On TTRDM-BR-009.
- DEF-066: Is this intended? The message area is not cleared before 'No records found.' is written, so after an earlier database error the message shows leftover text from that error. (Subject-matter expert) On TTRDM-BR-011.
- DEF-168: Confirm this is deliberate: An error never stops the run or undoes earlier changes; failed records are only flagged by return code 4 and the console message, though the routine is named as an abend. (Subject-matter expert) On TTRDM-BR-012.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (14 in all).