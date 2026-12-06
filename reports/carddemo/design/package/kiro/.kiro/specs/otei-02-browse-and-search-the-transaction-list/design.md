# Design: Browse and search the transaction list (OTEI-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets card operations staff browse every transaction in transaction ID order, ten to a page, move forward and back through the pages, and start the list at a given transaction ID. Each row shows the transaction ID, its date, its description and its signed amount. Paging must never skip or repeat a transaction, and a search ID that is not numeric must never change the list.

Runs as online. Journeys: J14.

## Screens and components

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

## Data models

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

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-004 | Show initial transaction list on first entry | legacy interaction | WHEN the Transaction List is entered from another screen for the first time in the conversation, THE Transaction List SHALL mark itself as entered, clear the screen and any message, and show the first page of transactions starting from the lowest transaction ID. | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |
| OTEI-BR-005 | Route operator key to list operation | legacy interaction | WHEN the user presses a key on the Transaction List screen, THE Transaction List SHALL apply the search and selection for Enter, show the previous page for PF7, and show the next page for PF8. | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |
| OTEI-BR-006 | Transaction list screen entry and navigation routing | legacy interaction | WHEN the user presses PF3 on the Transaction List screen, THE Transaction List SHALL return to the main menu (COMEN01C). | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |
| OTEI-BR-007 | Reject unsupported key press | legacy interaction | WHEN the user presses any key other than Enter, PF3, PF7 or PF8, THE Transaction List SHALL redisplay the screen unchanged with the message 'Invalid key pressed. Please see below...' and the cursor on the Tran ID field. | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |
| OTEI-BR-008 | Transaction list screen entry and navigation routing | design note | THE Transaction List SHALL end each interaction by waiting for the user's next key under transaction CT00, carrying the session data (including the current page and first and last IDs shown) forward. | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |
| OTEI-BR-009 | Reject non-numeric transaction ID | business rule | WHEN the Tran ID search field is not blank and not numeric in all 16 positions, THE Transaction List screen SHALL flag an error, redisplay the screen with the message 'Tran ID must be Numeric ...' with the cursor on the Tran ID field, and SHALL NOT rebuild the list. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:591-620, app/bms/COTRN00.bms:95-98 |
| OTEI-BR-010 | Set list start from search key | business rule | WHEN Enter is processed and the Tran ID search field is blank, THE Transaction List SHALL start the list from the lowest transaction ID on file. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:591-620, app/bms/COTRN00.bms:95-98 |
| OTEI-BR-011 | Set list start from search key | business rule | WHEN Enter is processed and the Tran ID search field holds a numeric ID, THE Transaction List SHALL start the list at the first transaction whose ID is equal to or greater than the entered ID. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:591-620, app/bms/COTRN00.bms:95-98 |
| OTEI-BR-012 | Rebuild list from first page | formatting | WHEN Enter is processed without an error, THE Transaction List SHALL restart paging, show up to 10 transactions from the starting point as page 1, and clear the Tran ID search field. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:591-620, app/bms/COTRN00.bms:95-98 |
| OTEI-BR-013 | Request next page of transactions | legacy interaction | WHEN the user presses PF8 and the list shows that a next page exists, THE Transaction List SHALL start reading the transaction file at the last transaction ID shown on the current page and skip that record, so the next page begins with the transaction after it. | high | app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:390-396, app/cbl/COTRN00C.cbl:437-442 |
| OTEI-BR-014 | Warn already at last page | legacy interaction | WHEN the user presses PF8 and the last page shown had no further transactions after it, THE Transaction List SHALL keep the current list on screen and show the message 'You are already at the bottom of the page...'. | medium | app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:305-320 |
| OTEI-BR-015 | Request previous page of transactions | legacy interaction | WHEN the user presses PF7 and the page number is greater than 1, THE Transaction List SHALL start reading at the first transaction ID shown on the current page, skip that record, read backwards to build the previous page, and mark that a next page exists. | high | app/cbl/COTRN00C.cbl:234-252, app/cbl/COTRN00C.cbl:333-376, app/cbl/COTRN00C.cbl:658-688 |
| OTEI-BR-016 | Warn already at first page | legacy interaction | WHEN the user presses PF7 and the page number is 1 or less, THE Transaction List SHALL keep the current list on screen without clearing it and show 'You are already at the top of the page...'. | high | app/cbl/COTRN00C.cbl:234-252, app/cbl/COTRN00C.cbl:333-376, app/cbl/COTRN00C.cbl:658-688 |
| OTEI-BR-017 | Fill page with up to ten transactions | formatting | WHEN a forward page is built, THE Transaction List SHALL fill rows 1 to 10 in order with the next transactions (ID, date, description, amount), stopping early at the end of the file and leaving any unfilled rows blank. | high | app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:390-396, app/cbl/COTRN00C.cbl:437-442 |
| OTEI-BR-018 | Fill previous ten transactions bottom-up | formatting | WHEN a previous page is built, THE Transaction List SHALL fill rows 10 down to 1 with the transactions immediately before the current page's first one, nearest first, stopping early if the start of the file is reached. | high | app/cbl/COTRN00C.cbl:234-252, app/cbl/COTRN00C.cbl:333-376, app/cbl/COTRN00C.cbl:658-688 |
| OTEI-BR-019 | Advance page number after forward fill | business rule | WHEN a forward page fills all 10 rows, THE Transaction List SHALL add 1 to the page number and read one record ahead, marking that a next page exists if that record is found and that none exists otherwise. | high | app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:390-396, app/cbl/COTRN00C.cbl:437-442 |
| OTEI-BR-020 | Advance page number after forward fill | business rule | WHEN a forward page reaches the end of the file before 10 rows are filled, THE Transaction List SHALL mark that no next page exists and add 1 to the page number only if at least one row was filled. | high | app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:390-396, app/cbl/COTRN00C.cbl:437-442 |
| OTEI-BR-021 | Recalculate page number after backward paging | business rule | WHEN all 10 rows of a previous page are filled, THE Transaction List SHALL read one more record backwards and reduce the page number by 1 if that record exists and the page number is above 1, otherwise set the page number to 1. | high | app/cbl/COTRN00C.cbl:234-252, app/cbl/COTRN00C.cbl:333-376, app/cbl/COTRN00C.cbl:658-688 |
| OTEI-BR-022 | Recalculate page number after backward paging | business rule | WHEN the start of the file is reached before 10 rows of a previous page are filled, THE Transaction List SHALL leave the page number unchanged and show 'You have reached the top of the page...'. | high | app/cbl/COTRN00C.cbl:234-252, app/cbl/COTRN00C.cbl:333-376, app/cbl/COTRN00C.cbl:658-688 |
| OTEI-BR-023 | Fill first row and record page start | design note | WHEN a row 1 or row 10 is filled, THE Transaction List SHALL remember that transaction's ID as the page's first (row 1) or last (row 10) ID for later paging; a page with fewer than 10 rows keeps the previously remembered last ID. | high | app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:390-396, app/cbl/COTRN00C.cbl:437-442 |
| OTEI-BR-024 | Derive display amount and date | formatting | WHEN a transaction record is retrieved for display on the list page, THE Transaction List Row Formatting SHALL convert the transaction amount (`TRAN-AMT`) to the signed display amount and derive the list date in MM/DD/YY form from the origination timestamp (`TRAN-ORIG-TS`) month, day and two-digit year | medium | app/cbl/COTRN00C.cbl:381,383-388, app/cbl/COTRN00C.cbl:381-445 |

### Worked examples

- OTEI-BR-004: Came from = Main menu option 'Transaction List' → The screen shows page 1 with the 10 lowest-numbered transactions.
- OTEI-BR-005: Key = PF8; More transactions = yes → The next 10 transactions are shown.
- OTEI-BR-005: Key = Enter; Tran ID search = (blank) → The list is rebuilt from the lowest transaction ID.
- OTEI-BR-006: Key = PF3 → The main menu COMEN01C is shown.
- OTEI-BR-007: Key = PF5 → Message 'Invalid key pressed. Please see below...'; the list stays as it was.
- OTEI-BR-008: Key = PF8 → After the next page is shown, the next key the user presses runs transaction CT00 again with the stored page position.
- OTEI-BR-009: Tran ID search = 12AB; Key = Enter → Screen redisplayed with 'Tran ID must be Numeric ...'; the rows shown before stay as they were.
- OTEI-BR-009: Tran ID search = 500 (fewer than 16 digits, rest of field blank); Key = Enter → Rejected with 'Tran ID must be Numeric ...', because the blank positions are not digits.
- OTEI-BR-010: Tran ID search = (blank); Key = Enter → The list shows the first 10 transactions in transaction ID order, starting with the lowest ID.
- OTEI-BR-011: Tran ID search = 0000000000000500; Transactions on file = 0000000000000498, 0000000000000502, 0000000000000510 → The list starts at 0000000000000502.
- OTEI-BR-012: Current page = 4; Tran ID search = 0000000000000500; Key = Enter → The list is rebuilt from 0000000000000500 onward, page number shows 1, and the search field is blank.
- OTEI-BR-013: Key pressed = PF8; Next page exists = Y; Last Tran ID on current page = 0000000000000020 → The next page starts with Tran ID 0000000000000021; 0000000000000020 is not shown again.
- OTEI-BR-014: Key = PF8; More transactions after this page = no → The same rows stay on screen with 'You are already at the bottom of the page...'.
- OTEI-BR-015: Key pressed = PF7; Page number = 3; First Tran ID on current page = 0000000000000021 → The previous page is built from the records before ...021 and a later PF8 is allowed.
- OTEI-BR-016: Key pressed = PF7; Page number = 1 → The list is unchanged and 'You are already at the top of the page...' is shown.
- OTEI-BR-017: Last Tran ID on current page = 0000000000000020; Transactions in file = 25 (IDs ...001 to ...025) → Rows 1 to 5 show ...021 to ...025 and rows 6 to 10 are blank.
- OTEI-BR-018: First Tran ID on current page = 0000000000000021 → Row 10 shows ...020, row 9 shows ...019, down to row 1 showing ...011.
- OTEI-BR-019: Page number = 2; Transactions after the page = 15 → Page 3 shows 10 rows and a next page is marked as existing.
- OTEI-BR-019: Page number = 2; Transactions after the page = exactly 10 → Page 3 shows 10 rows, no next page is marked, and 'You have reached the bottom of the page...' is shown.
- OTEI-BR-020: Page number = 2; Transactions after the page = 5 → Page 3 shows 5 rows and no next page is marked.
- OTEI-BR-020: Page number = 0 (new search); Transactions at or after the entered ID = 0 → No rows are shown and the page number stays 0.
- OTEI-BR-021: Page number = 3; First Tran ID on current page = 0000000000000021 → Rows show ...011 to ...020, record ...010 exists, and the page number becomes 2.
- OTEI-BR-021: Page number = 2; First Tran ID on current page = 0000000000000011 → Rows show ...001 to ...010, no earlier record exists, the page number becomes 1 and 'You have reached the top of the page...' is shown.
- OTEI-BR-022: Page number = 3; Records before the current page's first ID = 4 → Rows 7 to 10 show those 4 records, rows 1 to 6 are blank, and the page number stays 3.
- OTEI-BR-023: Row 1 Tran ID = 0000000000000021; Row 10 Tran ID = 0000000000000030 → First ID remembered is ...021 and last ID remembered is ...030.
- OTEI-BR-023: Rows filled = 5 (...021 to ...025); Previously remembered last ID = 0000000000000020 → First ID becomes ...021; last ID stays ...020.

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


## Design notes

- OTEI-BR-008: The list keeps each user's browsing state (current page number and the first and last transaction IDs shown) between requests, in the client or in a session, so that every Next or Previous carries on from the page the user sees.
- OTEI-BR-023: Paging is keyset paging on the transaction ID: keep the first and last IDs of the page shown, query IDs greater than the last ID for Next and less than the first ID for Previous (descending, then reversed), and read one extra row to tell whether another page exists. Do not page by row offset.

## Open questions

- SME-168: What should the transaction list do when it is opened directly, without coming from another screen? (Business analyst) On OTEI-BR-004, OTEI-BR-005, OTEI-BR-007.
- SME-169: What should pressing PF3 on the transaction list do? (Business analyst) On OTEI-BR-004, OTEI-BR-005, OTEI-BR-007.
- SME-171: On the transaction list, if paging forward fails with an error, what message should the user see and what should the screen show? (Business analyst) On OTEI-BR-014, OTEI-BR-015, OTEI-BR-016, OTEI-BR-018, OTEI-BR-022, OTEI-BR-013, OTEI-BR-017, OTEI-BR-020.
- SME-172: When paging back through the transaction list reaches the start with fewer than 10 earlier records, should the list reset to page 1 and show the first 10 transactions, instead of showing a partly blank page with the page number unchanged? (Card operations SME) On OTEI-BR-021.
- SME-173: When paging forward through the transaction list finds no more transactions, should the user see a 'bottom of list' or 'no transactions found' message instead of today's 'You are at the top of the page'? (Card operations SME) On OTEI-BR-023.
- DEF-014: Is this intended? When fewer than 10 records precede the current page, backward paging leaves the page number unchanged and fills only the bottom rows, so the page number shown can be wrong; the 'next page exists' test before the recount is always true because PF7 has just set it. (Subject-matter expert) On OTEI-BR-015, OTEI-BR-016, OTEI-BR-018, OTEI-BR-021, OTEI-BR-022.
- DEF-046: Is this intended? After the non-numeric error the program still resets the page number to 0 and starts a file browse from an unset key; the browse is then skipped and never ended, so the stored page number stays 0 and a following PF7 reports 'You are already at the top of the page...'. (Subject-matter expert) On OTEI-BR-009, OTEI-BR-011, OTEI-BR-012.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (26 in all).