# Implementation plan: View transaction details (OTEI-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Transaction details (S-TRANSACTION-VIEW)

Show one transaction in full; look up another by its ID.

Prototype: `ui-reference/index.html#/S-TRANSACTION-VIEW`. Replaces the legacy screens COTRN1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Transaction details | page |  |  |  | OTEI-REQ-F-030 |
| Transaction ID | search | Pre-filled when opened from the list | Required: 'Tran ID can NOT be empty...'. Unknown: 'Transaction ID NOT found...'; the field keeps focus. |  | OTEI-REQ-F-032, OTEI-REQ-F-036 |
| Look up | button |  |  |  | OTEI-REQ-F-031, OTEI-REQ-F-037 |
| Clear | button |  |  |  | OTEI-REQ-F-038 |
| Transaction ID | display |  |  |  | OTEI-REQ-F-034 |
| Amount | display | Signed, two decimals |  |  | OTEI-REQ-F-035 |
| Back to transactions | link |  |  | S-TRANSACTION-LIST | OTEI-REQ-F-039, OTEI-REQ-F-040 |
| Page message | message | Errors and notices saying what to fix | Only the shortcuts shown act; any other key changes nothing and the page says 'Invalid key pressed. Please see below...'. |  | OTEI-REQ-F-041 |

Also in its journeys, with nothing of this capability: Transactions (S-TRANSACTION-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- OTEI-BR-030 Show preselected transaction on first display: session plumbing.
- OTEI-BR-031 Route operator key on re-entry: session plumbing.
- OTEI-BR-038 Route operator key on re-entry: session plumbing.
- OTEI-BR-039 Transaction View screen navigation keys: an exit key, session plumbing.
- OTEI-BR-040 Transaction View screen navigation keys: an exit key.
- OTEI-BR-041 Reject unsupported key: an unsupported key.

## Data model

#### CVTRA05Y

File record of COTRN01C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COTRN01C): see data-contracts.md.
- COTTL01Y (working storage of COTRN01C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN01C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN01C): see data-contracts.md.

## Design notes

None.

## Decision tables

#### Transaction lookup outcome

| Tran ID entered | Transaction file read result | Screen result | Rule |
|---|---|---|---|
| spaces or low-values | - | Show 'Tran ID can NOT be empty...'; lookup skipped | OTEI-BR-032 |
| entered | found | Show all transaction details | OTEI-BR-034 |
| entered | not found | Show 'Transaction ID NOT found...'; details blank | OTEI-BR-036 |
| entered | other failure | Log response and reason codes; show 'Unable to lookup Transaction...'; details blank | OTEI-BR-037 |

#### Transaction View key handling

| Key pressed | Screen action | Rule |
|---|---|---|
| Enter | Look up and display the entered transaction | OTEI-BR-031 |
| PF3 | Return to calling program, or main menu (COMEN01C) if none | OTEI-BR-039 |
| PF4 | Clear Tran ID, details and message | OTEI-BR-038 |
| PF5 | Go to Transaction List (COTRN00C) | OTEI-BR-040 |
| any other key | Show 'Invalid key pressed. Please see below...' | OTEI-BR-041 |

