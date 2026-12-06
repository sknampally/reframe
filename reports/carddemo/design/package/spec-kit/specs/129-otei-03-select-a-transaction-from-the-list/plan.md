# Implementation plan: Select a transaction from the list (OTEI-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Transactions (S-TRANSACTION-LIST)

Browse transactions from an optional starting ID, page through them and open one from its row.

Prototype: `ui-reference/index.html#/S-TRANSACTION-LIST`. Replaces the legacy screens COTRN0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| View | button | Row action on rows holding a transaction; replaces typing S | No selection letter is typed (legacy 'Invalid selection. Valid value is S'); empty rows have no action. | S-TRANSACTION-VIEW | OTEI-REQ-F-027, OTEI-REQ-F-028, OTEI-REQ-F-029 |

Also in its journeys, with nothing of this capability: Transaction details (S-TRANSACTION-VIEW).

## Data model

#### CVTRA05Y

File record of COTRN00C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COTRN00C): see data-contracts.md.
- COTTL01Y (working storage of COTRN00C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN00C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN00C): see data-contracts.md.

## Design notes

- OTEI-BR-026: Each submission of the list carries the selection afresh. When no row is selected the selected transaction ID is cleared, so that no earlier selection is passed on to the details screen.

## Decision tables

#### Row selection on Enter

| Any row marked | Code on first marked row | First marked row has Tran ID | Selection result | Rule |
|---|---|---|---|---|
| No | - | - | No transaction selected; no detail opened | OTEI-BR-026 |
| Yes | 'S' or 's' | Yes | Open Transaction View (COTRN01C) for that Tran ID | OTEI-BR-027 |
| Yes | other than 'S' or 's' | Yes | Show 'Invalid selection. Valid value is S'; redisplay list | OTEI-BR-028 |
| Yes | any | No | Redisplay list; no detail, no message | OTEI-BR-029 |

