# Requirements: Report import reconciliation counts (MDLBM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk high

## Introduction

Reports the import's reconciliation counts so operators can check it against the export: records read, records imported per entity, errors written and unknown record types. It also shows a validation completion message, which today is shown without any check. Counts must never disagree with what was actually read and written.

**User story:** As a branch migration operator, I want the import to report how many records were read, imported per entity, and rejected, so that I can reconcile the import against the export.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C11-N-01**: When the import finishes, the system shall report 'CBIMPORT: Import completed' followed by the counts of records read, customers, accounts, cross-references, transactions and cards imported, error records written and unknown record types. (restates MDLBM-REQ-F-040)
- **MDLBM-C11-N-02**: After processing, the system shall report 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected'. Today these are shown without any check, even when records of unknown type were rejected to the error report. (restates MDLBM-REQ-F-041)

## Requirements

### Requirement 1: MDLBM-REQ-F-040 (side effect)

**Business need (MDLBM-C11-N-01):** When the import finishes, the system shall report 'CBIMPORT: Import completed' followed by the counts of records read, customers, accounts, cross-references, transactions and cards imported, error records written and unknown record types.

**As built today:** When the import finishes, the system shall close all files and display 'CBIMPORT: Import completed' followed by the counts of records read, customers, accounts, cross-references, transactions and cards imported, error records written and unknown record types.

#### Acceptance criteria

1. When the import finishes, the system shall close all files and display 'CBIMPORT: Import completed' followed by the counts of records read, customers, accounts, cross-references, transactions and cards imported, error records written and unknown record types. (rules MDLBM-BR-058, MDLBM-BR-059)
2. GIVEN records read: 100 (10 'C', 10 'A', 20 'X', 50 'T', 8 'D', 2 of unknown type) WHEN the Branch Migration Import processes these inputs THEN The run displays Total Records Read 100, Customers 10, Accounts 10, XRefs 20, Transactions 50, Cards 8, Errors Written 2, Unknown Record Types 2. (MDLBM-C11-AC-01; MDLBM-BR-058)

### Requirement 2: MDLBM-REQ-F-041 (historical artifact)

**Business need (MDLBM-C11-N-02):** After processing, the system shall report 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected'. Today these are shown without any check, even when records of unknown type were rejected to the error report.

**As built today:** The system shall always display 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected' after processing, without checking anything, even when records of unknown type were rejected to the error file.

#### Acceptance criteria

1. The system shall always display 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected' after processing, without checking anything, even when records of unknown type were rejected to the error file. (rules MDLBM-BR-060)
2. GIVEN records of unknown type: 2 WHEN the Branch Migration Import processes these inputs THEN 'CBIMPORT: No validation errors detected' is still displayed. (MDLBM-C11-AC-02; MDLBM-BR-060)
