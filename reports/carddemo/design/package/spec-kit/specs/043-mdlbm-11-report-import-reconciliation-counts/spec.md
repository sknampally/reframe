# Feature specification: Report import reconciliation counts

**Feature:** MDLBM-C11 · Master Data Loading and Branch Migration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (MDLBM-C11)

As a branch migration operator, I want the import to report how many records were read, imported per entity, and rejected, so that I can reconcile the import against the export.

Reports the import's reconciliation counts so operators can check it against the export: records read, records imported per entity, errors written and unknown record types. It also shows a validation completion message, which today is shown without any check. Counts must never disagree with what was actually read and written.

**Acceptance scenarios:**

1. **Given** records read: 100 (10 'C', 10 'A', 20 'X', 50 'T', 8 'D', 2 of unknown type), **when** the Branch Migration Import processes these inputs, **then** The run displays Total Records Read 100, Customers 10, Accounts 10, XRefs 20, Transactions 50, Cards 8, Errors Written 2, Unknown Record Types 2. (MDLBM-C11-AC-01)
2. **Given** records of unknown type: 2, **when** the Branch Migration Import processes these inputs, **then** 'CBIMPORT: No validation errors detected' is still displayed. (MDLBM-C11-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C11-N-01**: When the import finishes, the system shall report 'CBIMPORT: Import completed' followed by the counts of records read, customers, accounts, cross-references, transactions and cards imported, error records written and unknown record types. (restates MDLBM-REQ-F-040)
- **MDLBM-C11-N-02**: After processing, the system shall report 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected'. Today these are shown without any check, even when records of unknown type were rejected to the error report. (restates MDLBM-REQ-F-041)

## Requirements

### Functional requirements

- **MDLBM-REQ-F-040** (side effect): When the import finishes, the system shall report 'CBIMPORT: Import completed' followed by the counts of records read, customers, accounts, cross-references, transactions and cards imported, error records written and unknown record types. *As built today:* When the import finishes, the system shall close all files and display 'CBIMPORT: Import completed' followed by the counts of records read, customers, accounts, cross-references, transactions and cards imported, error records written and unknown record types. Rules: MDLBM-BR-058, MDLBM-BR-059.
- **MDLBM-REQ-F-041** (historical artifact): After processing, the system shall report 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected'. Today these are shown without any check, even when records of unknown type were rejected to the error report. *As built today:* The system shall always display 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected' after processing, without checking anything, even when records of unknown type were rejected to the error file. Rules: MDLBM-BR-060.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-058 | Import reconciliation counts and a validation step that always passes | formatting | WHEN the import finishes, THE Branch Migration Import SHALL close all files and display 'CBIMPORT: Import completed' followed by the counts of records read, customers, accounts, cross-references, transactions and cards imported, error records written and unknown record types. | medium | app/cbl/CBIMPORT.cbl:165-171, app/cbl/CBIMPORT.cbl:425-446, app/cbl/CBIMPORT.cbl:449-452, app/cbl/CBIMPORT.cbl:455-478 |
| MDLBM-BR-059 | Route each migration export record to its target entity file by record-type code | side effect | WHEN the import finishes, THE import SHALL display 'CBIMPORT: Import completed' and the totals for records read, customers, accounts, cross-references, transactions and cards imported, errors written and unknown record types. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |
| MDLBM-BR-060 | Import reconciliation counts and a validation step that always passes | historical artifact | THE Branch Migration Import SHALL always display 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected' after processing, without checking anything, even when records of unknown type were rejected to the error file. | medium | app/cbl/CBIMPORT.cbl:165-171, app/cbl/CBIMPORT.cbl:425-446, app/cbl/CBIMPORT.cbl:449-452, app/cbl/CBIMPORT.cbl:455-478 |

### Key entities

- CVACT01Y (file record)
- CVACT02Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CVEXPORT (file record)
- CVTRA05Y (file record)

### Needs clarification

- DEF-084: Is this intended? Card records ('D') are written to CARDOUT, but the import job defines no CARDOUT DD, so with standard allocation the card file cannot be opened and the run abends at start-up; the program header and JCL also list only customer, account, cross-reference and transaction targets. (Subject-matter expert) On MDLBM-BR-059.
- DEF-156: Is this intended? The import validation step checks nothing and always reports 'No validation errors detected', even when unknown-type records went to the error file. The program header promises checksum validation of data integrity. (Subject-matter expert) On MDLBM-BR-060.

### Decision table gaps

None.
