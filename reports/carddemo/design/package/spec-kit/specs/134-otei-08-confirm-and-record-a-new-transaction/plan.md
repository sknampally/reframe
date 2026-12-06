# Implementation plan: Confirm and record a new transaction (OTEI-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Add transaction (S-TRANSACTION-ADD)

Enter a new transaction for an account or card, check every field, confirm and save it; copy the last transaction to save typing.

Prototype: `ui-reference/index.html#/S-TRANSACTION-ADD`. Replaces the legacy screens COTRN2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Add transaction | button | Checks every field, then asks to confirm |  |  |  |
| Confirm new transaction | dialog | 'You are about to add this transaction. Please confirm' with account, card, amount and merchant; Add / Go back | Nothing is written until Add is chosen (legacy 'Confirm to add this transaction...', 'Invalid value. Valid values are (Y/N)...'). |  |  |
| Result | message | Success with the new transaction ID, or the error to fix |  |  | OTEI-REQ-F-088 |


## Data model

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

## Design notes

- OTEI-BR-085: Hold the amount as a signed decimal with exactly 2 decimal places (a decimal type, never floating point), parsed from the checked text and shown back in the +99999999.99 form.
- OTEI-BR-087: Build the new transaction from the checked entry fields, card number included. The entered YYYY-MM-DD dates become the origination and processing timestamps, so the data model needs a rule for the time-of-day part, which the entry does not give.

## Decision tables

#### Confirmation and outcome of adding a transaction

| Every entry check passes | Confirm field | Store result | What happens to the transaction | Rule |
|---|---|---|---|---|
| Yes | 'Y' or 'y' | - | Add the new transaction | OTEI-BR-083 |
| Yes | 'N', 'n' or blank | - | Write nothing; redisplay with 'Confirm to add this transaction...' and cursor on Confirm | OTEI-BR-084 |
| Yes | 'Y' or 'y' | Stored successfully | Clear entry fields; show in green 'Transaction added successfully. Your Tran ID is <id>.' | OTEI-BR-088 |
| Yes | Any other value (not 'Y', 'y', 'N', 'n' or blank) | - | **Gap:** No rule says what happens when the Confirm field holds any other value. | |
| Yes | 'Y' or 'y' | Not stored successfully | **Gap:** No rule says what the user sees or what is written when storing the confirmed transaction fails. | |

