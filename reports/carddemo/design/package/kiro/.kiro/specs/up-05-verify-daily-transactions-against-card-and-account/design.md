# Design: Verify daily transactions against card and account (UP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Checks every daily transaction before it is posted: its card must be known in the card cross-reference and the card's account must exist. It is for operations staff, who get a report of each transaction that cannot be verified. It must never let a transaction with an unknown card or account pass unreported, and must stop with a clear error if its inputs cannot be read.

Runs as service.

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