# Verify daily transactions against card and account (UP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as service · risk medium

## Introduction

Checks every daily transaction before it is posted: its card must be known in the card cross-reference and the card's account must exist. It is for operations staff, who get a report of each transaction that cannot be verified. It must never let a transaction with an unknown card or account pass unreported, and must stop with a clear error if its inputs cannot be read.

**User story:** As an operations user, I want each daily transaction's card checked against the card cross-reference and its account checked against the account master, so that transactions with unknown cards or accounts are reported.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C05-N-01**: The system shall check every daily transaction, one at a time until all are processed, and show each transaction's details before checking it, marking the run with 'START OF EXECUTION OF PROGRAM CBTRN01C' and 'END OF EXECUTION OF PROGRAM CBTRN01C'. (restates UP-REQ-F-019, UP-REQ-F-021, UP-REQ-F-027)
- **UP-C05-N-02**: The system shall confirm that each daily transaction's card is known and find the account and customer it belongs to, reporting 'SUCCESSFUL READ OF XREF' with the card number, account ID and customer ID. (restates UP-REQ-F-022, UP-REQ-F-023)
- **UP-C05-N-03**: The system shall report a daily transaction whose card is unknown with 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card number> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', and go on to the next transaction. (restates UP-REQ-F-024)
- **UP-C05-N-04**: The system shall confirm that the account of each verified card exists, reporting 'SUCCESSFUL READ OF ACCOUNT FILE', or 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND' when it does not, and go on to the next transaction. (restates UP-REQ-F-025, UP-REQ-F-026)
- **UP-C05-N-05**: The system shall stop verification with a failure (code 999) before or during processing when any of its inputs cannot be opened, read or closed, reporting which one failed, the failing status and 'ABENDING PROGRAM'. (restates UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031)
- **UP-C05-N-06**: The system shall need only the daily transactions, the card cross-reference and the accounts for verification; customer, card and posted-transaction data are not used. (restates UP-REQ-F-020)

## Requirements

### Requirement 1: UP-REQ-F-019 (design note)

**Business need (UP-C05-N-01):** The system shall check every daily transaction, one at a time until all are processed, and show each transaction's details before checking it, marking the run with 'START OF EXECUTION OF PROGRAM CBTRN01C' and 'END OF EXECUTION OF PROGRAM CBTRN01C'.

**As built today:** The system shall display 'START OF EXECUTION OF PROGRAM CBTRN01C', open its six files, then read the daily transaction file one record at a time until end of file (file status '10').

#### Acceptance criteria

1. The system shall display 'START OF EXECUTION OF PROGRAM CBTRN01C', open its six files, then read the daily transaction file one record at a time until end of file (file status '10'). (rules UP-BR-021)
2. GIVEN Daily transaction file: 3 records WHEN the daily transaction verification batch processes these inputs THEN The three records are read and checked in order; the fourth read returns status '10' and reading stops (UP-C05-AC-01; UP-BR-021)

### Requirement 2: UP-REQ-F-020 (historical artifact)

**Business need (UP-C05-N-06):** The system shall need only the daily transactions, the card cross-reference and the accounts for verification; customer, card and posted-transaction data are not used.

**As built today:** The system shall open the customer, card and transaction files for input but never read or write them.

#### Acceptance criteria

1. The system shall open the customer, card and transaction files for input but never read or write them. (rules UP-BR-022)
2. GIVEN Daily transaction file: any records WHEN the daily transaction verification batch processes these inputs THEN The customer, card and transaction files are opened and closed, but no record is read from or written to them (UP-C05-AC-02; UP-BR-022)

### Requirement 3: UP-REQ-F-021 (formatting)

**Business need (UP-C05-N-01):** The system shall check every daily transaction, one at a time until all are processed, and show each transaction's details before checking it, marking the run with 'START OF EXECUTION OF PROGRAM CBTRN01C' and 'END OF EXECUTION OF PROGRAM CBTRN01C'.

**As built today:** When a daily transaction record has been read, the system shall display the full daily transaction record before checking it.

#### Acceptance criteria

1. When a daily transaction record has been read, the system shall display the full daily transaction record before checking it. (rules UP-BR-023)
2. GIVEN Daily transaction ID: 0000000000000123; Amount: 25.00 WHEN the daily transaction verification batch processes these inputs THEN The whole 350-character record, starting with 0000000000000123, is written to the job log (UP-C05-AC-03; UP-BR-023)

### Requirement 4: UP-REQ-F-022 (design note)

**Business need (UP-C05-N-02):** The system shall confirm that each daily transaction's card is known and find the account and customer it belongs to, reporting 'SUCCESSFUL READ OF XREF' with the card number, account ID and customer ID.

**As built today:** The system shall, for each daily transaction record it reads, look up the record's card number in the card cross-reference file to find the account the card belongs to.

#### Acceptance criteria

1. The system shall, for each daily transaction record it reads, look up the record's card number in the card cross-reference file to find the account the card belongs to. (rules UP-BR-024)
2. GIVEN Daily transaction ID: 0000000000000123; Card number: 4111111111111111; Cross-reference entry for 4111111111111111: account 00000012345 WHEN the daily transaction verification batch processes these inputs THEN The card is found and the batch goes on to check account 00000012345 (UP-C05-AC-04; UP-BR-024)

### Requirement 5: UP-REQ-F-023 (formatting)

**Business need (UP-C05-N-02):** The system shall confirm that each daily transaction's card is known and find the account and customer it belongs to, reporting 'SUCCESSFUL READ OF XREF' with the card number, account ID and customer ID.

**As built today:** When a daily transaction's card number is found in the card cross-reference, the system shall display 'SUCCESSFUL READ OF XREF' and then the card number, account ID and customer ID from the cross-reference, labelled 'CARD NUMBER: ', 'ACCOUNT ID : ' and 'CUSTOMER ID: '.

#### Acceptance criteria

1. When a daily transaction's card number is found in the card cross-reference, the system shall display 'SUCCESSFUL READ OF XREF' and then the card number, account ID and customer ID from the cross-reference, labelled 'CARD NUMBER: ', 'ACCOUNT ID : ' and 'CUSTOMER ID: '. (rules UP-BR-025)
2. GIVEN a daily transaction for card 4000000000000001, and a cross-reference entry linking that card to account 00000000011 and customer 000000001 WHEN the transaction is verified THEN 'SUCCESSFUL READ OF XREF' is shown, followed by 'CARD NUMBER: 4000000000000001', 'ACCOUNT ID : 00000000011' and 'CUSTOMER ID: 000000001' (UP-C05-AC-08; UP-BR-025)

### Requirement 6: UP-REQ-F-024 (business rule)

**Business need (UP-C05-N-03):** The system shall report a daily transaction whose card is unknown with 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card number> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', and go on to the next transaction.

**As built today:** If a daily transaction's card number has no entry in the card cross-reference file, then the system shall display 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card number> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', skip the account check and continue with the next record.

#### Acceptance criteria

1. If a daily transaction's card number has no entry in the card cross-reference file, then the system shall display 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card number> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', skip the account check and continue with the next record. (rules UP-BR-026)
2. GIVEN a daily transaction with ID 0000000000000001 for card 4000000000009999, which has no cross-reference entry, followed by another daily transaction WHEN the transactions are verified THEN 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER 4000000000009999 COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-0000000000000001' are shown, no account check is made for it, and the next transaction is verified (UP-C05-AC-09; UP-BR-026)

### Requirement 7: UP-REQ-F-025 (design note)

**Business need (UP-C05-N-04):** The system shall confirm that the account of each verified card exists, reporting 'SUCCESSFUL READ OF ACCOUNT FILE', or 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND' when it does not, and go on to the next transaction.

**As built today:** When a daily transaction's card is found in the card cross-reference, the system shall look up the account number from the cross-reference in the account master file and display 'SUCCESSFUL READ OF ACCOUNT FILE' when the account exists.

#### Acceptance criteria

1. When a daily transaction's card is found in the card cross-reference, the system shall look up the account number from the cross-reference in the account master file and display 'SUCCESSFUL READ OF ACCOUNT FILE' when the account exists. (rules UP-BR-027)
2. GIVEN Card number: 4111111111111111; Cross-reference account: 00000012345; Account master record 00000012345: exists WHEN the daily transaction verification batch processes these inputs THEN 'SUCCESSFUL READ OF ACCOUNT FILE' is displayed and the next record is read (UP-C05-AC-05; UP-BR-027)

### Requirement 8: UP-REQ-F-026 (business rule)

**Business need (UP-C05-N-04):** The system shall confirm that the account of each verified card exists, reporting 'SUCCESSFUL READ OF ACCOUNT FILE', or 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND' when it does not, and go on to the next transaction.

**As built today:** If the account linked to a verified card is not in the account master file, then the system shall display 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND', and continue with the next record.

#### Acceptance criteria

1. If the account linked to a verified card is not in the account master file, then the system shall display 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND', and continue with the next record. (rules UP-BR-028)
2. GIVEN a daily transaction whose card is in the cross-reference, linked to account 00000000099, which is not on the account master, followed by another daily transaction WHEN the transactions are verified THEN 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT 00000000099 NOT FOUND' are shown and the next transaction is verified (UP-C05-AC-10; UP-BR-028)

### Requirement 9: UP-REQ-F-027 (design note)

**Business need (UP-C05-N-01):** The system shall check every daily transaction, one at a time until all are processed, and show each transaction's details before checking it, marking the run with 'START OF EXECUTION OF PROGRAM CBTRN01C' and 'END OF EXECUTION OF PROGRAM CBTRN01C'.

**As built today:** When the end of the daily transaction file is reached, the system shall check the last record's card and account once more, so the last record's lookup messages appear twice, then close all six files, display 'END OF EXECUTION OF PROGRAM CBTRN01C' and end normally.

#### Acceptance criteria

1. When the end of the daily transaction file is reached, the system shall check the last record's card and account once more, so the last record's lookup messages appear twice, then close all six files, display 'END OF EXECUTION OF PROGRAM CBTRN01C' and end normally. (rules UP-BR-029, UP-BR-030)
2. GIVEN Daily transaction file read status: '10' WHEN the daily transaction verification batch processes these inputs THEN All files are closed, 'END OF EXECUTION OF PROGRAM CBTRN01C' is displayed and the job step ends normally (UP-C05-AC-06; UP-BR-029)

### Requirement 10: UP-REQ-F-028 (error handling)

**Business need (UP-C05-N-05):** The system shall stop verification with a failure (code 999) before or during processing when any of its inputs cannot be opened, read or closed, reporting which one failed, the failing status and 'ABENDING PROGRAM'.

**As built today:** If any of the daily transaction, customer, cross-reference, card, account or transaction files fails to open (status not '00'), then the system shall display that file's 'ERROR OPENING ...' message, the file status and 'ABENDING PROGRAM', then abend with code 999 before processing any transaction.

#### Acceptance criteria

1. If any of the daily transaction, customer, cross-reference, card, account or transaction files fails to open (status not '00'), then the system shall display that file's 'ERROR OPENING ...' message, the file status and 'ABENDING PROGRAM', then abend with code 999 before processing any transaction. (rules UP-BR-031)
2. GIVEN Cross-reference file open status: '93' WHEN the daily transaction verification batch processes these inputs THEN 'ERROR OPENING CROSS REF FILE' is displayed with the status and the job abends with code 999 (UP-C05-AC-07; UP-BR-031)

### Requirement 11: UP-REQ-F-029 (error handling)

**Business need (UP-C05-N-05):** The system shall stop verification with a failure (code 999) before or during processing when any of its inputs cannot be opened, read or closed, reporting which one failed, the failing status and 'ABENDING PROGRAM'.

**As built today:** If reading the daily transaction file returns a status other than '00' or '10', then the system shall display 'ERROR READING DAILY TRANSACTION FILE', the file status as 'FILE STATUS IS: NNNN' followed by the status, and 'ABENDING PROGRAM', then abend with code 999.

#### Acceptance criteria

1. If reading the daily transaction file returns a status other than '00' or '10', then the system shall display 'ERROR READING DAILY TRANSACTION FILE', the file status as 'FILE STATUS IS: NNNN' followed by the status, and 'ABENDING PROGRAM', then abend with code 999. (rules UP-BR-032)
2. GIVEN reading the daily transactions returns status '30' WHEN verification runs THEN 'ERROR READING DAILY TRANSACTION FILE', 'FILE STATUS IS: NNNN0030' and 'ABENDING PROGRAM' are shown and the run ends abnormally with code 999 (UP-C05-AC-11; UP-BR-032)

### Requirement 12: UP-REQ-F-030 (error handling)

**Business need (UP-C05-N-05):** The system shall stop verification with a failure (code 999) before or during processing when any of its inputs cannot be opened, read or closed, reporting which one failed, the failing status and 'ABENDING PROGRAM'.

**As built today:** If any of the six files fails to close at end of run (status not '00'), then the system shall display an 'ERROR CLOSING ...' message, the file status and 'ABENDING PROGRAM', then abend with code 999.

#### Acceptance criteria

1. If any of the six files fails to close at end of run (status not '00'), then the system shall display an 'ERROR CLOSING ...' message, the file status and 'ABENDING PROGRAM', then abend with code 999. (rules UP-BR-033)
2. GIVEN all daily transactions are verified and closing the account file returns a status other than '00' WHEN verification ends THEN 'ERROR CLOSING ACCOUNT FILE', the file status and 'ABENDING PROGRAM' are shown and the run ends abnormally with code 999 (UP-C05-AC-12; UP-BR-033)

### Requirement 13: UP-REQ-F-031 (error handling)

**Business need (UP-C05-N-05):** The system shall stop verification with a failure (code 999) before or during processing when any of its inputs cannot be opened, read or closed, reporting which one failed, the failing status and 'ABENDING PROGRAM'.

**As built today:** When a failing file status is shown after 'FILE STATUS IS: NNNN', the system shall show the first status character and the numeric value of the second character as three digits if the status is not numeric or starts with '9', and otherwise the two-digit status padded with zeros.

#### Acceptance criteria

1. When a failing file status is shown after 'FILE STATUS IS: NNNN', the system shall show the first status character and the numeric value of the second character as three digits if the status is not numeric or starts with '9', and otherwise the two-digit status padded with zeros. (rules UP-BR-034)
2. GIVEN an input fails with the numeric status '35' WHEN the failing status is shown THEN the line reads 'FILE STATUS IS: NNNN0035' (UP-C05-AC-13; UP-BR-034)
3. GIVEN an input fails with a status whose first character is '9' WHEN the failing status is shown THEN the line reads 'FILE STATUS IS: NNNN' followed by '9' and the numeric value of the status's second character as three digits (UP-C05-AC-14; UP-BR-034)

## Screens and components

No screens: it runs as service.

## Data models

#### CVACT01Y

File record of CBTRN01C. Source: `app/cpy/CVACT01Y.cpy`.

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

#### CVACT03Y

File record of CBTRN01C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA06Y

File record of CBTRN01C. Source: `app/cpy/CVTRA06Y.cpy`.

Record `DALYTRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| DALYTRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| DALYTRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| DALYTRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| DALYTRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| DALYTRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| DALYTRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| DALYTRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| DALYTRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| DALYTRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| DALYTRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| DALYTRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| DALYTRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| DALYTRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |

- CVACT02Y (working storage of CBTRN01C): see data-contracts.md.
- CVCUS01Y (working storage of CBTRN01C): see data-contracts.md.
- CVTRA05Y (working storage of CBTRN01C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-021 | Process daily transactions until exhausted | design note | THE daily transaction verification batch SHALL display 'START OF EXECUTION OF PROGRAM CBTRN01C', open its six files, then read the daily transaction file one record at a time until end of file (file status '10'). | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:202-225, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-022 | All master and transaction files must open and close cleanly or the job abends | historical artifact | THE daily transaction verification batch SHALL open the customer, card and transaction files for input but never read or write them. | medium | app/cbl/CBTRN01C.cbl:157-162, app/cbl/CBTRN01C.cbl:188-193, app/cbl/CBTRN01C.cbl:252-467, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-023 | Process and show daily transactions | formatting | WHEN a daily transaction record has been read, THE daily transaction verification batch SHALL display the full daily transaction record before checking it. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:202-225, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-024 | Look up card in cross-reference | design note | THE daily transaction verification batch SHALL, for each daily transaction record it reads, look up the record's card number in the card cross-reference file to find the account the card belongs to. | medium | app/cbl/CBTRN01C.cbl:164-186, app/cbl/CBTRN01C.cbl:227-239, app/cpy/CVTRA06Y.cpy:4-17, app/cpy/CVACT03Y.cpy:4-8 |
| UP-BR-025 | Show card cross-reference details | formatting | WHEN a daily transaction's card number is found in the card cross-reference, THE daily transaction verification batch SHALL display 'SUCCESSFUL READ OF XREF' and then the card number, account ID and customer ID from the cross-reference, labelled 'CARD NUMBER: ', 'ACCOUNT ID : ' and 'CUSTOMER ID: '. | medium | app/cbl/CBTRN01C.cbl:227-239, app/cpy/CVACT03Y.cpy:4-8 |
| UP-BR-026 | Look up card in cross-reference | business rule | WHEN a daily transaction's card number has no entry in the card cross-reference file, THE daily transaction verification batch SHALL display 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card number> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', skip the account check and continue with the next record. | medium | app/cbl/CBTRN01C.cbl:164-186, app/cbl/CBTRN01C.cbl:227-239, app/cpy/CVTRA06Y.cpy:4-17, app/cpy/CVACT03Y.cpy:4-8 |
| UP-BR-027 | Look up account in account master | design note | WHEN a daily transaction's card is found in the card cross-reference, THE daily transaction verification batch SHALL look up the account number from the cross-reference in the account master file and display 'SUCCESSFUL READ OF ACCOUNT FILE' when the account exists. | medium | app/cbl/CBTRN01C.cbl:173-179, app/cbl/CBTRN01C.cbl:241-250, app/cpy/CVACT01Y.cpy:5 |
| UP-BR-028 | Report account not found for card | business rule | WHEN the account linked to a verified card is not in the account master file, THE daily transaction verification batch SHALL display 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND', and continue with the next record. | medium | app/cbl/CBTRN01C.cbl:173-179, app/cbl/CBTRN01C.cbl:241-250, app/cpy/CVACT01Y.cpy:5 |
| UP-BR-029 | Process daily transactions until exhausted | design note | WHEN the end of the daily transaction file is reached, THE daily transaction verification batch SHALL close all six files, display 'END OF EXECUTION OF PROGRAM CBTRN01C' and end normally. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:202-225, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-030 | Daily transaction file read lifecycle and end-of-file handling | design note | WHEN end of file is reached, THE daily transaction verification batch SHALL check the last record's card and account once more before stopping, so the last record's lookup messages appear twice. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:202-225, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-031 | All master and transaction files must open and close cleanly or the job abends | error handling | WHEN any of the daily transaction, customer, cross-reference, card, account or transaction files fails to open (status not '00'), THE daily transaction verification batch SHALL display that file's 'ERROR OPENING ...' message, the file status and 'ABENDING PROGRAM', then abend with code 999 before processing any transaction. | medium | app/cbl/CBTRN01C.cbl:157-162, app/cbl/CBTRN01C.cbl:188-193, app/cbl/CBTRN01C.cbl:252-467, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-032 | Daily transaction file read lifecycle and end-of-file handling | error handling | WHEN reading the daily transaction file returns a status other than '00' or '10', THE daily transaction verification batch SHALL display 'ERROR READING DAILY TRANSACTION FILE', the file status as 'FILE STATUS IS: NNNN' followed by the status, and 'ABENDING PROGRAM', then abend with code 999. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:202-225, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-033 | All master and transaction files must open and close cleanly or the job abends | error handling | WHEN any of the six files fails to close at end of run (status not '00'), THE daily transaction verification batch SHALL display an 'ERROR CLOSING ...' message, the file status and 'ABENDING PROGRAM', then abend with code 999. | medium | app/cbl/CBTRN01C.cbl:157-162, app/cbl/CBTRN01C.cbl:188-193, app/cbl/CBTRN01C.cbl:252-467, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-034 | All master and transaction files must open and close cleanly or the job abends | error handling | WHEN a failing file status is not numeric or starts with '9', THE daily transaction verification batch SHALL show it as 'FILE STATUS IS: NNNN' followed by the first status character and the numeric value of the second character as three digits; otherwise it SHALL show the two-digit status padded with zeros. | medium | app/cbl/CBTRN01C.cbl:157-162, app/cbl/CBTRN01C.cbl:188-193, app/cbl/CBTRN01C.cbl:252-467, app/cbl/CBTRN01C.cbl:469-489 |

### Worked examples

- UP-BR-021: Daily transaction file = 3 records → The three records are read and checked in order; the fourth read returns status '10' and reading stops
- UP-BR-022: Daily transaction file = any records → The customer, card and transaction files are opened and closed, but no record is read from or written to them
- UP-BR-023: Daily transaction ID = 0000000000000123; Amount = 25.00 → The whole 350-character record, starting with 0000000000000123, is written to the job log
- UP-BR-024: Daily transaction ID = 0000000000000123; Card number = 4111111111111111; Cross-reference entry for 4111111111111111 = account 00000012345 → The card is found and the batch goes on to check account 00000012345
- UP-BR-027: Card number = 4111111111111111; Cross-reference account = 00000012345; Account master record 00000012345 = exists → 'SUCCESSFUL READ OF ACCOUNT FILE' is displayed and the next record is read
- UP-BR-029: Daily transaction file read status = '10' → All files are closed, 'END OF EXECUTION OF PROGRAM CBTRN01C' is displayed and the job step ends normally
- UP-BR-031: Cross-reference file open status = '93' → 'ERROR OPENING CROSS REF FILE' is displayed with the status and the job abends with code 999

## Decision tables

#### Daily transaction card and account check

| Card number in card cross-reference | Account in account master | Verification result | Rule |
|---|---|---|---|
| No | Not checked | Display 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card number> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>'; continue with next record | UP-BR-026 |
| Yes | Yes | Display 'SUCCESSFUL READ OF XREF' with card number, account ID and customer ID, then 'SUCCESSFUL READ OF ACCOUNT FILE' | UP-BR-027 |
| Yes | No | Display 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND'; continue with next record | UP-BR-028 |

#### Daily transaction verification file status handling

| File operation | File status | Job action | Rule |
|---|---|---|---|
| Open (any of the six files) | Not '00' | Display 'ERROR OPENING ...', the file status and 'ABENDING PROGRAM'; abend with code 999 before processing any transaction | UP-BR-031 |
| Read daily transaction file | '10' (end of file) | Check last record once more, close all six files, display 'END OF EXECUTION OF PROGRAM CBTRN01C' and end normally | UP-BR-029 |
| Read daily transaction file | Other than '00' or '10' | Display 'ERROR READING DAILY TRANSACTION FILE', the file status and 'ABENDING PROGRAM'; abend with code 999 | UP-BR-032 |
| Close (any of the six files) | Not '00' | Display 'ERROR CLOSING ...', the file status and 'ABENDING PROGRAM'; abend with code 999 | UP-BR-033 |
| Read cross-reference or account file | Other than found or not found | **Gap:** No rule says what happens when a cross-reference or account lookup fails for a reason other than the record not being found. | |


## Design notes

- UP-BR-021: A batch step (or service call per batch) that streams the day's incoming transactions one at a time until none remain, logging start and end markers.
- UP-BR-024: A keyed lookup of the card number in the card cross-reference to get its account and customer.
- UP-BR-027: A keyed lookup of the cross-referenced account number in the account store.
- UP-BR-029: After the last transaction, release all data sources, log the end marker and finish with a success status.
- UP-BR-030: The legacy loop re-checks the last transaction at end of input, so its lookup messages appear twice; the new step should check each transaction once, and any equivalence test against legacy output must allow for this duplicate.

## Open questions

- SME-044: In the daily transaction verification run, what should happen to a transaction whose card number is not in the card cross-reference? (Batch operations) On UP-BR-025, UP-BR-024, UP-BR-026, UP-BR-028, UP-BR-029.
- SME-045: After a daily transaction's card is verified, what further processing should that transaction get? (Batch operations) On UP-BR-026, UP-BR-023.
- SME-046: Should the check that each daily transaction's card leads to an account be treated as a top-priority (P0) rule? (Card operations business owner) On UP-BR-026.
- DEF-073: Is this intended? After the end-of-file read, the loop body does not check the flag again before the cross-reference lookup. The last record's card and account are therefore looked up a second time, with duplicate messages, and an unverified last record is reported as skipped twice. (Subject-matter expert) On UP-BR-023, UP-BR-029, UP-BR-032.
- DEF-154: Confirm this is deliberate: The full, unmasked card number is written to the job log for every transaction that is found. (Subject-matter expert) On UP-BR-025.
- DEF-173: Is this intended? If the daily transaction file fails to close, the program displays 'ERROR CLOSING CUSTOMER FILE' and shows the customer file's status instead of the daily transaction file's. (Subject-matter expert) On UP-BR-034.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (14 in all).
