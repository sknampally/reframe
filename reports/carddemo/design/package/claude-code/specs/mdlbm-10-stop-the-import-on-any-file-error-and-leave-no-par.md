# Stop the import on any file error and leave no partial files (MDLBM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk high

## Introduction

Stops the branch migration import with a clear message when the export or any output cannot be opened, read or written. It also removes the import outputs the run was creating, so a failed run leaves no partial import data behind. A failed import must never look usable.

**User story:** As a branch migration operator, I want the import to stop with a clear message on any open, read or write failure and its new files removed, so that a failed run leaves no partial import data catalogued.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C10-N-01**: If the export or any import output (customer, account, cross-reference, transaction, card, error) cannot be opened, the system shall stop before processing any record, reporting 'ERROR: Cannot open <file name>, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-036)
- **MDLBM-C10-N-02**: If reading the export fails with anything other than success or end of data, the system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status. (restates MDLBM-REQ-F-037)
- **MDLBM-C10-N-03**: If writing a customer, account, cross-reference, transaction or card record fails, the system shall stop the import, reporting 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-038)
- **MDLBM-C10-N-04**: When an import fails, the system shall discard the customer, account, cross-reference, transaction and error outputs the run was creating, so that no partial import data is left for use. (restates MDLBM-REQ-F-038, MDLBM-REQ-F-039)

## Requirements

### Requirement 1: MDLBM-REQ-F-036 (error handling)

**Business need (MDLBM-C10-N-01):** If the export or any import output (customer, account, cross-reference, transaction, card, error) cannot be opened, the system shall stop before processing any record, reporting 'ERROR: Cannot open <file name>, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'.

**As built today:** If the export file or any output file (customer, account, cross-reference, transaction, card, error) cannot be opened with status '00', then the system shall display 'ERROR: Cannot open <file name>, Status: ' with the status, display 'CBIMPORT: ABENDING PROGRAM' and abend before any record is processed.

#### Acceptance criteria

1. If the export file or any output file (customer, account, cross-reference, transaction, card, error) cannot be opened with status '00', then the system shall display 'ERROR: Cannot open <file name>, Status: ' with the status, display 'CBIMPORT: ABENDING PROGRAM' and abend before any record is processed. (rules MDLBM-BR-047)
2. GIVEN the export can be opened but the error output cannot be opened with status '00' WHEN the import starts THEN the log shows 'ERROR: Cannot open <file name>, Status: ' with the error file's name and status, then 'CBIMPORT: ABENDING PROGRAM'; the run ends as failed and no export record has been read or routed (MDLBM-C10-AC-06; MDLBM-BR-047)

### Requirement 2: MDLBM-REQ-F-037 (error handling)

**Business need (MDLBM-C10-N-02):** If reading the export fails with anything other than success or end of data, the system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status.

**As built today:** If reading the export file returns a status other than '00' (success) or '10' (end of file), then the system shall display 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and end the run abnormally.

#### Acceptance criteria

1. If reading the export file returns a status other than '00' (success) or '10' (end of file), then the system shall display 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and end the run abnormally. (rules MDLBM-BR-048, MDLBM-BR-049)
2. GIVEN Export read status: '10' WHEN the import processes these inputs THEN Normal end of file; the import finishes and prints its totals. (MDLBM-C10-AC-01; MDLBM-BR-049)

### Requirement 3: MDLBM-REQ-F-038 (business rule)

**Business need (MDLBM-C10-N-03, MDLBM-C10-N-04):** If writing a customer, account, cross-reference, transaction or card record fails, the system shall stop the import, reporting 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'. When an import fails, the system shall discard the customer, account, cross-reference, transaction and error outputs the run was creating, so that no partial import data is left for use.

**As built today:** If writing a customer, account, cross-reference, transaction or card record returns a status other than '00', then the system shall display 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM', and end the run abnormally without undoing records already written.

#### Acceptance criteria

1. If writing a customer, account, cross-reference, transaction or card record returns a status other than '00', then the system shall display 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM', and end the run abnormally without undoing records already written. (rules MDLBM-BR-050, MDLBM-BR-051, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056, MDLBM-BR-032)
2. GIVEN Record type: 'A'; Account write status: '00' WHEN the import processes these inputs THEN Account record written; accounts imported count goes up by 1. (MDLBM-C10-AC-02; MDLBM-BR-052)
3. GIVEN record type: 'C'; customer file status: '00' WHEN the Branch Migration Import processes these inputs THEN The customer record is written and counted. (MDLBM-C10-AC-03; MDLBM-BR-032)

### Requirement 4: MDLBM-REQ-F-039 (error handling)

**Business need (MDLBM-C10-N-04):** When an import fails, the system shall discard the customer, account, cross-reference, transaction and error outputs the run was creating, so that no partial import data is left for use.

**As built today:** When the import step ends abnormally, the system shall delete the customer, account, cross-reference, transaction and error files it was creating, so that a failed run leaves no partial import files catalogued.

#### Acceptance criteria

1. When the import step ends abnormally, the system shall delete the customer, account, cross-reference, transaction and error files it was creating, so that a failed run leaves no partial import files catalogued. (rules MDLBM-BR-057, MDLBM-BR-029)
2. GIVEN Step result: ends normally WHEN the import job processes these inputs THEN All five new files are catalogued. (MDLBM-C10-AC-04; MDLBM-BR-029)
3. GIVEN Step result: abends WHEN the import job processes these inputs THEN The five new files are deleted. (MDLBM-C10-AC-05; MDLBM-BR-029)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBIMPORT. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVACT02Y.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of CBIMPORT. Source: `app/cpy/CVCUS01Y.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVEXPORT.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVTRA05Y.cpy`.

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
| MDLBM-BR-047 | Import run is all-or-nothing on I/O failure | error handling | WHEN the export file or any output file (customer, account, cross-reference, transaction, card, error) cannot be opened with status '00', THE import SHALL display 'ERROR: Cannot open <file name>, Status: ' with the status, display 'CBIMPORT: ABENDING PROGRAM' and abend before any record is processed. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-048 | Process every export record until end | error handling | WHEN reading the export file returns a status other than '00' or '10', THE Branch Migration Import SHALL display 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and end the run abnormally. | medium | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:259-267 |
| MDLBM-BR-049 | Import run is all-or-nothing on I/O failure | error handling | WHEN reading the export file returns a status other than '00' (success) or '10' (end of file), THE import SHALL display 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-050 | Write imported account record | error handling | WHEN writing a customer, account, cross-reference, transaction or card record fails (file status not '00'), THE Branch Migration Import SHALL display 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM', and end the run abnormally. | high | app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:352-369, app/cbl/CBIMPORT.cbl:372-399 |
| MDLBM-BR-051 | Import run is all-or-nothing on I/O failure | error handling | WHEN writing a customer record (record type 'C') returns a status other than '00', THE import SHALL display 'ERROR: Writing customer record, Status: ' with the status and abend the run; the program does not undo records already written. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-052 | Route account export records | error handling | WHEN writing an account record (record type 'A') returns a status other than '00', THE import SHALL display 'ERROR: Writing account record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-053 | Route card cross-reference export records | error handling | WHEN writing a card cross-reference record (record type 'X') returns a status other than '00', THE import SHALL display 'ERROR: Writing xref record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-054 | Route transaction export records | error handling | WHEN writing a transaction record (record type 'T') returns a status other than '00', THE import SHALL display 'ERROR: Writing transaction record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-055 | Route card export records | error handling | WHEN writing a card record (record type 'D') returns a status other than '00', THE import SHALL display 'ERROR: Writing card record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-056 | Write card cross-reference record | error handling | WHEN writing a cross-reference, card or other entity record returns a status other than '00', THE import SHALL display 'ERROR: Writing <type> record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |
| MDLBM-BR-032 | Route customer export records | business rule | WHEN an export record has record type 'C', THE Branch Migration Import SHALL process it as a customer record, and SHALL end the run abnormally if the customer import file does not return status '00' on the write. | medium | app/cbl/CBIMPORT.cbl:270-274, app/cbl/CBIMPORT.cbl:312-318 |
| MDLBM-BR-057 | Import run is all-or-nothing on I/O failure | error handling | WHEN the import step ends abnormally, THE import job SHALL delete the customer, account, cross-reference, transaction and error files it was creating (disposition NEW,CATLG,DELETE), so a failed run leaves no partial import files catalogued. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-029 | Split export data into normalized import files | design note | THE import job SHALL read AWS.M2.CARDDEMO.EXPORT.DATA and create new catalogued files AWS.M2.CARDDEMO.CUSTDATA.IMPORT (500-byte records), AWS.M2.CARDDEMO.ACCTDATA.IMPORT (300), AWS.M2.CARDDEMO.CARDXREF.IMPORT (50), AWS.M2.CARDDEMO.TRANSACT.IMPORT (350) and AWS.M2.CARDDEMO.IMPORT.ERRORS (132), each deleted if the step fails. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |

### Worked examples

- MDLBM-BR-049: Export read status = '10' → Normal end of file; the import finishes and prints its totals.
- MDLBM-BR-052: Record type = 'A'; Account write status = '00' → Account record written; accounts imported count goes up by 1.
- MDLBM-BR-032: record type = 'C'; customer file status = '00' → The customer record is written and counted.
- MDLBM-BR-029: Step result = ends normally → All five new files are catalogued.
- MDLBM-BR-029: Step result = abends → The five new files are deleted.

## Decision tables

#### Import outcome by file operation and status

| File operation | File status | Import behaviour | Rule |
|---|---|---|---|
| Open export file or any output file | other than '00' | Display 'ERROR: Cannot open <file name>, Status: ' and 'CBIMPORT: ABENDING PROGRAM'; abend before any record is processed | MDLBM-BR-047 |
| Read export file | '10' | End of processing; close files and report counts |  |
| Read export file | other than '00' or '10' | Display 'ERROR: Reading EXPORT-INPUT, Status: '; abend the run | MDLBM-BR-049 |
| Write customer, account, cross-reference, transaction or card record | other than '00' | Display 'ERROR: Writing <type> record, Status: ' and 'CBIMPORT: ABENDING PROGRAM'; abend the run | MDLBM-BR-050 |
| Step ends abnormally | any | Customer, account, cross-reference, transaction and error files being created are deleted | MDLBM-BR-057 |
| Write error record | other than '00' | **Gap:** No rule says what happens when writing to the error file fails. | |
| Step ends abnormally | any | **Gap:** R47 names the customer, account, cross-reference, transaction and error files as deleted, but not the card output file (CARDOUT); whether a partial card file is left catalogued is not stated. | |


## Design notes

- MDLBM-BR-029: Create the import outputs inside a run-scoped staging area or transaction, and publish them only when the run succeeds. If the run fails, drop the customer, account, cross-reference, transaction and error outputs.

## Open questions

- SME-029: The import writes card records to a card output file, but the job keeps only the customer, account, cross-reference and transaction files. Should the card file be kept, is it meant to be discarded, or is it missing from the job? Should the new import produce a permanent card import file? (Data migration team) On MDLBM-BR-032, MDLBM-BR-048, MDLBM-BR-050, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056, MDLBM-BR-029.
- SME-030: When an import run fails, should its error report be kept for investigation, or deleted along with the other import files? (Data migration team) On MDLBM-BR-032, MDLBM-BR-048, MDLBM-BR-050, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056, MDLBM-BR-029.
- SME-031: After the import stops abnormally, what is the procedure for clearing the partly written import files before running it again? (Batch operations lead) On MDLBM-BR-057.
- DEF-032: Is this intended? The program opens a card output file (CARDOUT), but the only job that runs it defines no CARDOUT DD. Unless the run-time environment allocates the file dynamically, the open fails and the run abends before it reads any record. (Subject-matter expert) On MDLBM-BR-050.
- DEF-072: Is this intended? The program opens a card output file (CARDOUT) but the import job has no CARDOUT DD, so with standard allocation the open fails and every run abends at start-up with 'ERROR: Cannot open CARD-OUTPUT' before any record is imported. (Subject-matter expert) On MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-057.
- DEF-084: Is this intended? Card records ('D') are written to CARDOUT, but the import job defines no CARDOUT DD, so with standard allocation the card file cannot be opened and the run abends at start-up; the program header and JCL also list only customer, account, cross-reference and transaction targets. (Subject-matter expert) On MDLBM-BR-056, MDLBM-BR-029.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
