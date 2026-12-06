# Design: Confirm and record a new transaction (OTEI-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Stores a checked transaction once the user confirms it, and gives it the next 16-digit transaction ID, which is shown to the user. Every entered detail is recorded as entered, and the amount is kept as a signed value with two decimals. Nothing may be stored without a 'Y' confirmation.

Runs as online. Journeys: J15.

## Screens and components

### Add transaction (S-TRANSACTION-ADD)

Enter a new transaction for an account or card, check every field, confirm and save it; copy the last transaction to save typing.

Prototype: `ui-reference/index.html#/S-TRANSACTION-ADD`. Replaces the legacy screens COTRN2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Add transaction | button | Checks every field, then asks to confirm |  |  |  |
| Confirm new transaction | dialog | 'You are about to add this transaction. Please confirm' with account, card, amount and merchant; Add / Go back | Nothing is written until Add is chosen (legacy 'Confirm to add this transaction...', 'Invalid value. Valid values are (Y/N)...'). |  |  |
| Result | message | Success with the new transaction ID, or the error to fix |  |  | OTEI-REQ-F-088 |


## Data models

#### CVACT03Y

File record of COTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA05Y

File record of COTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COTRN02C): see data-contracts.md.
- COTTL01Y (working storage of COTRN02C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN02C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN02C): see data-contracts.md.
- CVACT01Y (working storage of COTRN02C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-083 | Add transaction when confirmed | business rule | WHEN every entry check passes and the Confirm field is 'Y' or 'y', THE Transaction Add screen SHALL add the new transaction. | high | app/cbl/COTRN02C.cbl:164-181, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-084 | Prompt for confirmation | business rule | WHEN every entry check passes and the Confirm field is 'N', 'n' or blank, THE Transaction Add screen SHALL write nothing and redisplay the screen with 'Confirm to add this transaction...' and the cursor on the Confirm field. | high | app/cbl/COTRN02C.cbl:164-181, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-085 | Normalise entered amount | design note | WHEN the amount passes all checks, THE Transaction Add screen SHALL convert it to a signed number with 2 decimals, redisplay it in the form +99999999.99, and store that signed value as the transaction amount (TRAN-AMT). | high | app/cbl/COTRN02C.cbl:339-351, app/cbl/COTRN02C.cbl:383-386, app/cbl/COTRN02C.cbl:456-458, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-086 | Transaction record creation and outcome | business rule | WHEN a confirmed transaction is added, THE Transaction Add screen SHALL give it the next transaction ID, one more than the highest ID on the transaction file (1 when the file is empty), shown as 16 digits with leading zeros. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:673-693, app/cbl/COTRN02C.cbl:711-734, app/cbl/COTRN02C.cbl:57 |
| OTEI-BR-087 | Transaction record creation and outcome | design note | WHEN a confirmed transaction is added, THE Transaction Add screen SHALL record the entered card number, type, category, source, description, amount, merchant ID, name, city and zip, and the entered original and processing dates (YYYY-MM-DD) as the record's timestamps. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:673-693, app/cbl/COTRN02C.cbl:711-734, app/cbl/COTRN02C.cbl:57 |
| OTEI-BR-088 | Confirm successful transaction addition | formatting | WHEN the new transaction is stored successfully, THE Transaction Add screen SHALL clear the entry fields and show in green 'Transaction added successfully. Your Tran ID is <id>.' | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:673-693, app/cbl/COTRN02C.cbl:711-734, app/cbl/COTRN02C.cbl:57 |

### Worked examples

- OTEI-BR-083: All fields = valid; Confirm = 'y' → The transaction is written to the transaction file
- OTEI-BR-084: All fields = valid; Confirm = blank → 'Confirm to add this transaction...' is shown; nothing is written
- OTEI-BR-084: All fields = valid; Confirm = 'N' → 'Confirm to add this transaction...' is shown; nothing is written

## Decision tables

#### Confirmation and outcome of adding a transaction

| Every entry check passes | Confirm field | Store result | What happens to the transaction | Rule |
|---|---|---|---|---|
| Yes | 'Y' or 'y' | - | Add the new transaction | OTEI-BR-083 |
| Yes | 'N', 'n' or blank | - | Write nothing; redisplay with 'Confirm to add this transaction...' and cursor on Confirm | OTEI-BR-084 |
| Yes | 'Y' or 'y' | Stored successfully | Clear entry fields; show in green 'Transaction added successfully. Your Tran ID is <id>.' | OTEI-BR-088 |
| Yes | Any other value (not 'Y', 'y', 'N', 'n' or blank) | - | **Gap:** No rule says what happens when the Confirm field holds any other value. | |
| Yes | 'Y' or 'y' | Not stored successfully | **Gap:** No rule says what the user sees or what is written when storing the confirmed transaction fails. | |


## Design notes

- OTEI-BR-085: Hold the amount as a signed decimal with exactly 2 decimal places (a decimal type, never floating point), parsed from the checked text and shown back in the +99999999.99 form.
- OTEI-BR-087: Build the new transaction from the checked entry fields, card number included. The entered YYYY-MM-DD dates become the origination and processing timestamps, so the data model needs a rule for the time-of-day part, which the entry does not give.

## Open questions

- SME-178: When adding a transaction: (a) the origination and processing dates are accepted even when the date check flags them with message code 2513 ('outside the supported range') — what does that code mean, and should such dates still be accepted? (b) Should the processing date have to be on or after the origination date? (Card operations SME) On OTEI-BR-085.
- SME-179: What type and length must a newly generated transaction ID have? (Data architect) On OTEI-BR-088, OTEI-BR-083, OTEI-BR-084.
- SME-180: When saving a new transaction fails for a reason other than a duplicate transaction ID, what message should the user see, and what should the system do? (Business analyst) On OTEI-BR-088, OTEI-BR-083, OTEI-BR-084.
- SME-181: New transactions store the entered origination and processing dates (YYYY-MM-DD) as timestamps. What should the time part of those timestamps be? (Data architect) On OTEI-BR-088, OTEI-BR-083, OTEI-BR-084.
- DEF-079: Is this intended? The new ID is read as the last key plus one with no lock, so two operators adding at the same moment can compute the same ID; the second write then fails with 'Tran ID already exist...' rather than getting a fresh ID. (Subject-matter expert) On OTEI-BR-088.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).