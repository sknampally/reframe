# Implementation plan: Identify the account and card for a new transaction (OTEI-C05)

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
| Account ID | text | 11 digits; fill this or the card number | 'Account or Card Number must be entered...'; 'Account ID must be Numeric...'; 'Account ID NOT found...'. |  | OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-045 |
| Card number | text | 16 digits; used when Account ID is blank | 'Card Number must be Numeric...'; 'Card Number NOT found...'. |  | OTEI-REQ-F-047, OTEI-REQ-F-049 |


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

None.

## Decision tables

#### Account and card check on a new transaction

| Account ID | Card Number | Card cross-reference lookup | Entry result | Rule |
|---|---|---|---|---|
| blank | blank | - | Reject: 'Account or Card Number must be entered...' | OTEI-BR-042 |
| not numeric | any | - | Reject: 'Account ID must be Numeric...' | OTEI-BR-043 |
| numeric | any | found (by account, CXACAIX) | Fill linked card number, replacing any typed; record card on transaction | OTEI-BR-044 |
| numeric | any | not found (by account) | Reject: 'Account ID NOT found...' | OTEI-BR-045 |
| numeric | any | other failure (by account) | Show 'Unable to lookup Acct in XREF AIX file...'; log response codes | OTEI-BR-046 |
| blank | not numeric | - | Reject: 'Card Number must be Numeric...' | OTEI-BR-047 |
| blank | numeric | found (by card, CCXREF) | Fill linked Account ID; record entered card on transaction | OTEI-BR-048 |
| blank | numeric | not found (by card) | Reject: 'Card Number NOT found...' | OTEI-BR-049 |
| blank | numeric | other failure (by card) | Show 'Unable to lookup Card # in XREF file...'; log response codes | OTEI-BR-050 |

