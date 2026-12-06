# Implementation plan: Browse and search the transaction list (OTEI-C02)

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
| Transactions | page |  |  |  | OTEI-REQ-F-004 |
| Start from transaction ID | search | Optional, digits; blank starts at the first transaction | Digits only: 'Tran ID must be Numeric ...'; the field keeps focus. |  | OTEI-REQ-F-009, OTEI-REQ-F-010, OTEI-REQ-F-011 |
| Go | button |  |  |  | OTEI-REQ-F-012 |
| Transactions | table | Transaction ID, Date, Description, Amount; 10 rows a page with Previous / Next and page number | Previous is disabled on the first page ('You are already at the top of the page...'); Next is disabled on the last ('You are already at the bottom of the page...'). |  | OTEI-REQ-F-013, OTEI-REQ-F-014, OTEI-REQ-F-015, OTEI-REQ-F-016 |
| Back to main navigation | link |  |  | S-APP-SHELL | OTEI-REQ-F-006 |
| Page message | message | Errors and notices saying what to fix | Only the shortcuts shown act; any other key changes nothing and the page says 'Invalid key pressed. Please see below...' with focus on the transaction ID. |  | OTEI-REQ-F-007 |

Also in its journeys, with nothing of this capability: Transaction details (S-TRANSACTION-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- OTEI-BR-004 Show initial transaction list on first entry: session plumbing.
- OTEI-BR-005 Route operator key to list operation: a paging key.
- OTEI-BR-006 Transaction list screen entry and navigation routing: an exit key.
- OTEI-BR-007 Reject unsupported key press: an unsupported key, a paging key.
- OTEI-BR-013 Request next page of transactions: a paging key.
- OTEI-BR-014 Warn already at last page: a paging key.
- OTEI-BR-015 Request previous page of transactions: a paging key.
- OTEI-BR-016 Warn already at first page: a paging key.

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

- OTEI-BR-008: The list keeps each user's browsing state (current page number and the first and last transaction IDs shown) between requests, in the client or in a session, so that every Next or Previous carries on from the page the user sees.
- OTEI-BR-023: Paging is keyset paging on the transaction ID: keep the first and last IDs of the page shown, query IDs greater than the last ID for Next and less than the first ID for Previous (descending, then reversed), and read one extra row to tell whether another page exists. Do not page by row offset.

## Decision tables

#### Transaction List key handling

| Key pressed | Page number | Next page exists | List action | Rule |
|---|---|---|---|---|
| PF7 | greater than 1 | any | Build previous page reading backwards from the current page's first ID; mark that a next page exists | OTEI-BR-015 |
| PF7 | 1 or less | any | Keep current list; show 'You are already at the top of the page...' | OTEI-BR-016 |
| PF8 | any | Yes | Build next page starting after the current page's last ID | OTEI-BR-013 |
| PF8 | any | No | Keep current list; show 'You are already at the bottom of the page...' | OTEI-BR-014 |
| PF3 | any | any | Return to main menu (COMEN01C) | OTEI-BR-006 |
| Other than Enter, PF3, PF7, PF8 | any | any | Redisplay unchanged; show 'Invalid key pressed. Please see below...' | OTEI-BR-007 |

#### Tran ID search field on Enter

| Tran ID search field | Where the list starts | Rule |
|---|---|---|
| blank | Start from the lowest transaction ID on file | OTEI-BR-010 |
| numeric ID | Start at the first transaction ID equal to or greater than the entered ID | OTEI-BR-011 |
| not numeric in all 16 positions | Show 'Tran ID must be Numeric ...'; list not rebuilt | OTEI-BR-009 |

#### Page number after a page is built

| Direction | All 10 rows filled | Record beyond the page found | Page number before / rows filled | Page number and next-page indicator | Rule |
|---|---|---|---|---|---|
| Forward | Yes | Yes | any | Page number + 1; next page exists | OTEI-BR-019 |
| Forward | Yes | No | any | Page number + 1; no next page | OTEI-BR-019 |
| Forward | No (end of file) | - | at least one row filled | No next page; page number + 1 | OTEI-BR-020 |
| Forward | No (end of file) | - | no row filled | No next page; page number unchanged | OTEI-BR-020 |
| Backward | Yes | Yes | page number above 1 | Page number - 1 | OTEI-BR-021 |
| Backward | Yes | Yes or No | otherwise | Page number set to 1 | OTEI-BR-021 |
| Backward | No (start of file) | - | any | Page number unchanged; show 'You have reached the top of the page...' | OTEI-BR-022 |
| Forward | No (end of file) | - | no row filled | **Gap:** No rule says what the screen shows or which last ID is kept when a forward page finds no transactions at all; confirm the intended message. | |

