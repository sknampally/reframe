# Design: Record rejected transactions and signal the run outcome (DTPIP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Every transaction the nightly posting rejects is kept, together with the reason it was rejected, so batch operations can see and follow up what was not posted. The run reports how many transactions it processed and rejected, and signals a warning when any were rejected. It must never lose a rejected transaction: if a reject cannot be recorded the run stops, and a failed run leaves no partial rejects list.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBTRN02C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of CBTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA01Y

File record of CBTRN02C. Source: `app/cpy/CVTRA01Y.cpy`.

Record `TRAN-CAT-BAL-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRANCAT-ACCT-ID | TRAN-CAT-KEY | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| TRANCAT-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRANCAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-CAT-BAL |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| FILLER |  | X(22) | text, 22 characters | string | VARCHAR(22) |  |

#### CVTRA05Y

File record of CBTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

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

#### CVTRA06Y

File record of CBTRN02C. Source: `app/cpy/CVTRA06Y.cpy`.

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


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-010 | Count and record rejected transactions | business rule | WHEN a daily transaction fails validation, THE posting run SHALL add one to the reject count and write a reject record holding the original transaction data followed by an 80-character trailer made of the 4-digit failure reason code and its description. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |
| DTPIP-BR-011 | Count and record rejected transactions | error handling | WHEN writing a reject record to the daily rejects file fails, THE posting run SHALL display 'ERROR WRITING TO REJECTS FILE' with the file status and abend. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |
| DTPIP-BR-012 | Post daily transactions and capture rejects | side effect | THE Daily Transaction Posting job SHALL write a new generation of the daily rejects file (DALYREJS) of fixed 430-byte records, kept and catalogued when the step ends normally and deleted if the step fails. | medium | app/jcl/POSTTRAN.jcl:19-42 |
| DTPIP-BR-013 | Valid transactions are posted, invalid ones written to the daily rejects file | formatting | WHEN the daily file has been processed, THE posting run SHALL display 'TRANSACTIONS PROCESSED :' and 'TRANSACTIONS REJECTED :' with the two counts. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |
| DTPIP-BR-014 | Signal warning when rejects occurred | error handling | WHEN the run ends with a reject count (`WS-REJECT-COUNT`) greater than 0, THE Posting Run Outcome Signalling SHALL set the job return code to 4 to signal that some transactions were rejected | medium | app/cbl/CBTRN02C.cbl:229-231, app/cbl/CBTRN02C.cbl:227-231 |
| DTPIP-BR-015 | Valid transactions are posted, invalid ones written to the daily rejects file | design note | WHEN at least one transaction was rejected, THE posting run SHALL end with return code 4. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |

### Worked examples

- DTPIP-BR-011: rejects file write = fails, for example file full → 'ERROR WRITING TO REJECTS FILE' is displayed and the job abends.
- DTPIP-BR-012: step outcome = ends normally → a new generation AWS.M2.CARDDEMO.DALYREJS(+1) is catalogued
- DTPIP-BR-012: step outcome = abends → the new rejects generation is deleted
- DTPIP-BR-013: transactions read = 10; transactions rejected = 2 → The run shows 'TRANSACTIONS PROCESSED :' 10 and 'TRANSACTIONS REJECTED :' 2.
- DTPIP-BR-014: Daily transactions read = 120; Transactions rejected (WS-REJECT-COUNT) = 0 → The return code is left unchanged (0) and the run ends normally.
- DTPIP-BR-015: transactions rejected = 2 → The job step ends with return code 4.
- DTPIP-BR-015: transactions rejected = 0 → The job step ends normally, without return code 4.

## Decision tables

None.

## Design notes

- DTPIP-BR-015: The posting job must end with a distinct warning status (return code 4) when the reject count is above 0. The scheduler and operations alerting read it to tell 'completed with rejects' apart from a clean run or a failure.

## Open questions

- SME-047: During posting, failure reason 109 is set after the category balance has already been updated. Should the new system undo that balance update, reject the transaction, or both? (Business analyst, card operations) On DTPIP-BR-014, DTPIP-BR-012, DTPIP-BR-010, DTPIP-BR-011.
- SME-048: Posting updates category balances, accounts and transactions one after another, and a failure stops the run without undoing earlier updates. What must count as one unit of work, and how should a partly posted run be restarted? (Batch operations / architecture) On DTPIP-BR-014, DTPIP-BR-012, DTPIP-BR-010, DTPIP-BR-011.
- SME-049: The card-expiry check compares the account's expiration date with the first 10 characters of the transaction's timestamp. Is this meant as a calendar-date comparison, and what date format do both values use? (Data architecture) On DTPIP-BR-014, DTPIP-BR-012, DTPIP-BR-010, DTPIP-BR-011.
- DEF-074: Is this intended? If rewriting the account record fails, the run sets failure reason 109 'ACCOUNT RECORD NOT FOUND' after posting has started, but nothing checks it. The category balance stays updated, the transaction is still written to the master, and it is neither counted as a reject nor written to the rejects file. (Subject-matter expert) On DTPIP-BR-010, DTPIP-BR-011, DTPIP-BR-015.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).