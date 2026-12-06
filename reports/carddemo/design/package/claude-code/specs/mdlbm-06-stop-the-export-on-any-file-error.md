# Stop the export on any file error (MDLBM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk high

## Introduction

Stops the branch migration export with a clear message as soon as any source data or the export output cannot be opened, read or written. That way the operator knows the export is incomplete and must not be used. It must never let a failed run look like a successful one.

**User story:** As a branch migration operator, I want the export to stop with a clear message on any open, read or write failure, so that I know the export file is not complete and must not be used.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C06-N-01**: If any source data or the export output cannot be opened, the system shall stop before exporting anything, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-021)
- **MDLBM-C06-N-02**: If reading source data or writing an export record fails, the system shall stop the export at once, reporting 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-022)
- **MDLBM-C06-N-03**: When an export stops on a failure, the system shall write no further records, keep those already written without rollback, and end the run as failed so that the incomplete export is not used. (restates MDLBM-REQ-F-023)

## Requirements

### Requirement 1: MDLBM-REQ-F-021 (error handling)

**Business need (MDLBM-C06-N-01):** If any source data or the export output cannot be opened, the system shall stop before exporting anything, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'.

**As built today:** If any of the five input files or the export file cannot be opened (status other than '00'), then the system shall display 'ERROR: Cannot open <file>, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend before exporting anything.

#### Acceptance criteria

1. If any of the five input files or the export file cannot be opened (status other than '00'), then the system shall display 'ERROR: Cannot open <file>, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend before exporting anything. (rules MDLBM-BR-021)
2. GIVEN the account data cannot be opened when the export starts (status other than '00') WHEN the export runs THEN the log shows 'ERROR: Cannot open <file>, Status: ' with the account file's name and status, followed by 'CBEXPORT: ABENDING PROGRAM'; the run ends as failed and no export record has been written (MDLBM-C06-AC-02; MDLBM-BR-021)

### Requirement 2: MDLBM-REQ-F-022 (error handling)

**Business need (MDLBM-C06-N-02):** If reading source data or writing an export record fails, the system shall stop the export at once, reporting 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'.

**As built today:** If reading any input file returns a status other than '00' or end of file '10', or writing an export record returns a status other than '00', then the system shall display 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend.

#### Acceptance criteria

1. If reading any input file returns a status other than '00' or end of file '10', or writing an export record returns a status other than '00', then the system shall display 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend. (rules MDLBM-BR-022)
2. GIVEN the export has written several customer records, and reading the next customer returns a status other than '00' or '10' WHEN the export continues THEN the log shows 'ERROR: Reading <file>, Status: ' with the customer file's name and status, followed by 'CBEXPORT: ABENDING PROGRAM', and the run ends as failed (MDLBM-C06-AC-03; MDLBM-BR-022)
3. GIVEN writing an export record returns a status other than '00' WHEN the export tries to write that record THEN the log shows 'ERROR: Writing export record, Status: ' with the status, followed by 'CBEXPORT: ABENDING PROGRAM', and the run ends as failed (MDLBM-C06-AC-04; MDLBM-BR-022)

### Requirement 3: MDLBM-REQ-F-023 (error handling)

**Business need (MDLBM-C06-N-03):** When an export stops on a failure, the system shall write no further records, keep those already written without rollback, and end the run as failed so that the incomplete export is not used.

**As built today:** If a read or write fails during the export, then the system shall export no further records and shall leave the records already written in the export file, with no rollback.

#### Acceptance criteria

1. If a read or write fails during the export, then the system shall export no further records and shall leave the records already written in the export file, with no rollback. (rules MDLBM-BR-023)
2. GIVEN Write status on record 120: '22' WHEN the Branch Migration Export processes these inputs THEN The job abends; records 1-119 remain in the export file and no counts summary is shown. (MDLBM-C06-AC-01; MDLBM-BR-023)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBEXPORT. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

#### CVACT02Y

File record of CBEXPORT. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(59) | text, 59 characters | string | VARCHAR(59) |  |

#### CVACT03Y

File record of CBEXPORT. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of CBEXPORT. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |

#### CVEXPORT

File record of CBEXPORT. Source: `app/cpy/CVEXPORT.cpy`.

Record `EXPORT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| EXPORT-REC-TYPE |  | X(1) | text, 1 character | string | VARCHAR(1) |  |
| EXPORT-TIMESTAMP |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| EXPORT-TIMESTAMP-R |  |  | group |  |  | redefines EXPORT-TIMESTAMP |
| EXPORT-DATE | EXPORT-TIMESTAMP-R | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXPORT-DATE-TIME-SEP | EXPORT-TIMESTAMP-R | X(1) | text, 1 character | string | VARCHAR(1) |  |
| EXPORT-TIME | EXPORT-TIMESTAMP-R | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| EXPORT-SEQUENCE-NUM |  | 9(9) COMP | unsigned integer, 9 digits (binary) | int | INTEGER |  |
| EXPORT-BRANCH-ID |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| EXPORT-REGION-CODE |  | X(5) | text, 5 characters | string | VARCHAR(5) |  |
| EXPORT-RECORD-DATA |  | X(460) | text, 460 characters | string | VARCHAR(460) |  |
| EXPORT-CUSTOMER-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-CUST-ID | EXPORT-CUSTOMER-DATA | 9(09) COMP | unsigned integer, 9 digits (binary) | int | INTEGER |  |
| EXP-CUST-FIRST-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| EXP-CUST-MIDDLE-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| EXP-CUST-LAST-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| EXP-CUST-ADDR-LINES | EXPORT-CUSTOMER-DATA |  | group |  |  | occurs 3 |
| EXP-CUST-ADDR-LINE | EXPORT-CUSTOMER-DATA/EXP-CUST-ADDR-LINES | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-CUST-ADDR-STATE-CD | EXPORT-CUSTOMER-DATA | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| EXP-CUST-ADDR-COUNTRY-CD | EXPORT-CUSTOMER-DATA | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| EXP-CUST-ADDR-ZIP | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CUST-PHONE-NUMS | EXPORT-CUSTOMER-DATA |  | group |  |  | occurs 2 |
| EXP-CUST-PHONE-NUM | EXPORT-CUSTOMER-DATA/EXP-CUST-PHONE-NUMS | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| EXP-CUST-SSN | EXPORT-CUSTOMER-DATA | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| EXP-CUST-GOVT-ISSUED-ID | EXPORT-CUSTOMER-DATA | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| EXP-CUST-DOB-YYYY-MM-DD | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CUST-EFT-ACCOUNT-ID | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CUST-PRI-CARD-HOLDER-IND | EXPORT-CUSTOMER-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| EXP-CUST-FICO-CREDIT-SCORE | EXPORT-CUSTOMER-DATA | 9(03) COMP-3 | unsigned integer, 3 digits (packed decimal) | int | INTEGER |  |
| FILLER | EXPORT-CUSTOMER-DATA | X(134) | text, 134 characters | string | VARCHAR(134) |  |
| EXPORT-ACCOUNT-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-ACCT-ID | EXPORT-ACCOUNT-DATA | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| EXP-ACCT-ACTIVE-STATUS | EXPORT-ACCOUNT-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| EXP-ACCT-CURR-BAL | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP-3 | signed decimal, 10 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-CREDIT-LIMIT | EXPORT-ACCOUNT-DATA | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-CASH-CREDIT-LIMIT | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP-3 | signed decimal, 10 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-OPEN-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-EXPIRAION-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-REISSUE-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-CURR-CYC-CREDIT | EXPORT-ACCOUNT-DATA | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-CURR-CYC-DEBIT | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP | signed decimal, 10 integer and 2 fraction digits (binary) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-ADDR-ZIP | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-GROUP-ID | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER | EXPORT-ACCOUNT-DATA | X(352) | text, 352 characters | string | VARCHAR(352) |  |
| EXPORT-TRANSACTION-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-TRAN-ID | EXPORT-TRANSACTION-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-TRAN-TYPE-CD | EXPORT-TRANSACTION-DATA | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| EXP-TRAN-CAT-CD | EXPORT-TRANSACTION-DATA | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| EXP-TRAN-SOURCE | EXPORT-TRANSACTION-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-TRAN-DESC | EXPORT-TRANSACTION-DATA | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| EXP-TRAN-AMT | EXPORT-TRANSACTION-DATA | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |
| EXP-TRAN-MERCHANT-ID | EXPORT-TRANSACTION-DATA | 9(09) COMP | unsigned integer, 9 digits (binary) | int | INTEGER |  |
| EXP-TRAN-MERCHANT-NAME | EXPORT-TRANSACTION-DATA | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-TRAN-MERCHANT-CITY | EXPORT-TRANSACTION-DATA | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-TRAN-MERCHANT-ZIP | EXPORT-TRANSACTION-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-TRAN-CARD-NUM | EXPORT-TRANSACTION-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-TRAN-ORIG-TS | EXPORT-TRANSACTION-DATA | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| EXP-TRAN-PROC-TS | EXPORT-TRANSACTION-DATA | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER | EXPORT-TRANSACTION-DATA | X(140) | text, 140 characters | string | VARCHAR(140) |  |
| EXPORT-CARD-XREF-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-XREF-CARD-NUM | EXPORT-CARD-XREF-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-XREF-CUST-ID | EXPORT-CARD-XREF-DATA | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| EXP-XREF-ACCT-ID | EXPORT-CARD-XREF-DATA | 9(11) COMP | unsigned integer, 11 digits (binary) | long | BIGINT |  |
| FILLER | EXPORT-CARD-XREF-DATA | X(427) | text, 427 characters | string | VARCHAR(427) |  |
| EXPORT-CARD-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-CARD-NUM | EXPORT-CARD-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-CARD-ACCT-ID | EXPORT-CARD-DATA | 9(11) COMP | unsigned integer, 11 digits (binary) | long | BIGINT |  |
| EXP-CARD-CVV-CD | EXPORT-CARD-DATA | 9(03) COMP | unsigned integer, 3 digits (binary) | int | INTEGER |  |
| EXP-CARD-EMBOSSED-NAME | EXPORT-CARD-DATA | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-CARD-EXPIRAION-DATE | EXPORT-CARD-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CARD-ACTIVE-STATUS | EXPORT-CARD-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | EXPORT-CARD-DATA | X(373) | text, 373 characters | string | VARCHAR(373) |  |

#### CVTRA05Y

File record of CBEXPORT. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-021 | Export is all-or-nothing on any file error | error handling | WHEN any of the five input files or the export file cannot be opened (status other than '00'), THE Branch Migration Export SHALL display 'ERROR: Cannot open <file>, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend before exporting anything. | medium | app/cbl/CBEXPORT.cbl:198-240, app/cbl/CBEXPORT.cbl:258-266, app/cbl/CBEXPORT.cbl:301-307, app/cbl/CBEXPORT.cbl:576-579 |
| MDLBM-BR-022 | Export each customer record | error handling | WHEN reading any input file returns a status other than '00' or end of file '10', or writing an export record returns a status other than '00', THE Branch Migration Export SHALL display 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend. | high | app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373, app/cbl/CBEXPORT.cbl:376-428 |
| MDLBM-BR-023 | Export is all-or-nothing on any file error | error handling | WHEN a read or write fails during the export, THE Branch Migration Export SHALL abend and export no further records, but SHALL leave the records already written in the export file (there is no rollback). | medium | app/cbl/CBEXPORT.cbl:198-240, app/cbl/CBEXPORT.cbl:258-266, app/cbl/CBEXPORT.cbl:301-307, app/cbl/CBEXPORT.cbl:576-579 |

### Worked examples

- MDLBM-BR-023: Write status on record 120 = '22' → The job abends; records 1-119 remain in the export file and no counts summary is shown.

## Decision tables

#### Export outcome by file operation and status

| File operation | File status | Export behaviour | Rule |
|---|---|---|---|
| Open (any input file or export file) | other than '00' | Display 'ERROR: Cannot open <file>, Status: ' and 'CBEXPORT: ABENDING PROGRAM'; abend before exporting anything | MDLBM-BR-021 |
| Read input file | other than '00' or '10' | Display 'ERROR: Reading <file>, Status: ' and 'CBEXPORT: ABENDING PROGRAM'; abend | MDLBM-BR-022 |
| Write export record | other than '00' | Display 'ERROR: Writing export record, Status: ' and 'CBEXPORT: ABENDING PROGRAM'; abend | MDLBM-BR-022 |
| Read or write during export | failure | Export no further records; records already written stay in the export file (no rollback) | MDLBM-BR-023 |
| Close (any file) | other than '00' | **Gap:** No rule says what the export does if closing a file fails at the end of the run. | |


## Design notes

None.

## Open questions

- SME-023: Every export record carries branch '0001' and region 'NORTH'. Should these stay fixed, come from each customer or account, or be supplied as run parameters? (Data migration lead) On MDLBM-BR-022.
- SME-024: Does the export's record sequence number start at 1 on every run? (Data migration team) On MDLBM-BR-022.
- SME-025: The export carries customer SSNs and card CVV codes in clear text. Must these be exported, and if so, should they be masked or otherwise protected? (Security team) On MDLBM-BR-022.
- SME-026: The export writes to an existing export file. Should each run replace its old contents or add to them? (Batch operations team) On MDLBM-BR-022.
- SME-027: If the export stops abnormally on a read or write failure, what should happen to the partly written export file, and how should the export be restarted? (Batch operations team) On MDLBM-BR-022.
- SME-028: Online users and other batch jobs may change the data while the export runs. Must the export give a consistent snapshot of all five entities at one point in time? (Architecture team) On MDLBM-BR-022.
- DEF-091: Confirm this is deliberate: The timestamp always ends in '.00': the hundredths of a second read from the clock are dropped, so every record shows whole seconds only. (Subject-matter expert) On MDLBM-BR-022.
- DEF-160: Is this intended? The abend routine calls CEE3ABD without the abend code and timing parameters that the other CardDemo batch programs pass, so the abend code reported is unpredictable. (Subject-matter expert) On MDLBM-BR-023.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
