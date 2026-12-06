# Browse and filter the transaction type list (TTRDM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

This capability adds a description filter and backward paging to the transaction type list, plus the ways out of it: back to the admin menu, or on to the screen for adding a transaction type. Administrators use it to find the type they need. Combined filters must match on both, and paging back must show the types just before the current page under the same filters.

**User story:** As an administrator, I want to page through the transaction types filtered by type code and description, and move to the add screen or back to the admin menu, so that I can find the transaction type I need to maintain.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C04-N-01**: The system shall let the administrator narrow the list to transaction types whose description contains the entered text (surrounding spaces ignored), apply no description restriction when it is blank, and show only types matching both filters when a type code is also given. (restates TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055)
- **TTRDM-C04-N-02**: The system shall let the administrator go back a page to the up to 7 matching types just before the current page, in code order and with row selections cleared, and shall say 'No previous pages to display' when already on the first page. (restates TTRDM-REQ-F-056, TTRDM-REQ-F-057, TTRDM-REQ-F-058)
- **TTRDM-C04-N-03**: The system shall say 'No more pages for these search conditions' when the administrator asks for a page past the last, and 'No more pages to display' when they ask again. (restates TTRDM-REQ-F-059)
- **TTRDM-C04-N-04**: The system shall let the administrator leave the list, keeping the work done, for the screen that called it (the admin menu when there is none), or go to the screen for adding a transaction type. (restates TTRDM-REQ-F-060, TTRDM-REQ-F-061)

## Requirements

### Requirement 1: TTRDM-REQ-F-053 (business rule)

**Business need (TTRDM-C04-N-01):** The system shall let the administrator narrow the list to transaction types whose description contains the entered text (surrounding spaces ignored), apply no description restriction when it is blank, and show only types matching both filters when a type code is also given.

**As built today:** When a description filter is entered, the system shall show only transaction types whose description contains the entered text after removing leading and trailing spaces (the text wrapped as '%text%' and matched with LIKE).

#### Acceptance criteria

1. When a description filter is entered, the system shall show only transaction types whose description contains the entered text after removing leading and trailing spaces (the text wrapped as '%text%' and matched with LIKE). (rules TTRDM-BR-061)
2. GIVEN Transaction types 01 'Purchase', 02 'Payment' and 03 'Purchase Return' exist WHEN the administrator enters the description filter ' Purchase ' and applies it THEN only types 01 and 03 are listed (TTRDM-C04-AC-03; TTRDM-BR-061)

### Requirement 2: TTRDM-REQ-F-054 (business rule)

**Business need (TTRDM-C04-N-01):** The system shall let the administrator narrow the list to transaction types whose description contains the entered text (surrounding spaces ignored), apply no description restriction when it is blank, and show only types matching both filters when a type code is also given.

**As built today:** When the description filter is blank, the system shall treat it as not supplied and apply no description restriction.

#### Acceptance criteria

1. When the description filter is blank, the system shall treat it as not supplied and apply no description restriction. (rules TTRDM-BR-062)
2. GIVEN Description filter: (blank); Type code filter: (blank) WHEN the transaction type list processes these inputs THEN All transaction types are listed. (TTRDM-C04-AC-01; TTRDM-BR-062)

### Requirement 3: TTRDM-REQ-F-055 (business rule)

**Business need (TTRDM-C04-N-01):** The system shall let the administrator narrow the list to transaction types whose description contains the entered text (surrounding spaces ignored), apply no description restriction when it is blank, and show only types matching both filters when a type code is also given.

**As built today:** When both a type code filter and a description filter are supplied, the system shall show only transaction types that match both.

#### Acceptance criteria

1. When both a type code filter and a description filter are supplied, the system shall show only transaction types that match both. (rules TTRDM-BR-063)
2. GIVEN Transaction types 01 'Purchase', 02 'Payment' and 03 'Purchase Return' exist WHEN the administrator applies type code filter 03 and description filter 'Purchase' THEN only type 03 is listed (TTRDM-C04-AC-04; TTRDM-BR-063)

### Requirement 4: TTRDM-REQ-F-056 (legacy interaction)

**Business need (TTRDM-C04-N-02):** The system shall let the administrator go back a page to the up to 7 matching types just before the current page, in code order and with row selections cleared, and shall say 'No previous pages to display' when already on the first page.

**As built today:** When the user presses F7 while the first page is shown, the system shall re-read and redisplay the first page and show 'No previous pages to display'.

#### Acceptance criteria

1. When the user presses F7 while the first page is shown, the system shall re-read and redisplay the first page and show 'No previous pages to display'. (rules TTRDM-BR-064)
2. GIVEN The list is showing page 1 WHEN the administrator selects Previous page THEN page 1 is read again and shown, with the message 'No previous pages to display' (TTRDM-C04-AC-05; TTRDM-BR-064)

### Requirement 5: TTRDM-REQ-F-057 (legacy interaction)

**Business need (TTRDM-C04-N-02):** The system shall let the administrator go back a page to the up to 7 matching types just before the current page, in code order and with row selections cleared, and shall say 'No previous pages to display' when already on the first page.

**As built today:** When the user presses F7 on a page after the first, the system shall reduce the page number by one, clear any row selections, and show the up to 7 transaction types that come immediately before the first code on the current page, in code order and matching the current type and description filters.

#### Acceptance criteria

1. When the user presses F7 on a page after the first, the system shall reduce the page number by one, clear any row selections, and show the up to 7 transaction types that come immediately before the first code on the current page, in code order and matching the current type and description filters. (rules TTRDM-BR-065)
2. GIVEN Types 01 to 10 match the current filters, page 2 shows types 08 to 10 and row 1 is marked 'D' WHEN the administrator selects Previous page THEN page 1 is shown with types 01 to 07 in code order, the page number is 1, and no row carries an action selection (TTRDM-C04-AC-06; TTRDM-BR-065)

### Requirement 6: TTRDM-REQ-F-058 (design note)

**Business need (TTRDM-C04-N-02):** The system shall let the administrator go back a page to the up to 7 matching types just before the current page, in code order and with row selections cleared, and shall say 'No previous pages to display' when already on the first page.

**As built today:** When reading the previous page, the system shall read codes below the current first code in descending order and fill the page from the bottom row upward, stopping when the top row is filled.

#### Acceptance criteria

1. When reading the previous page, the system shall read codes below the current first code in descending order and fill the page from the bottom row upward, stopping when the top row is filled. (rules TTRDM-BR-066)
2. GIVEN First code on page: 08; Key: F7 WHEN the Transaction Type List screen processes these inputs THEN Code 07 goes in row 7, 06 in row 6, ... 01 in row 1; 01 becomes the new first code. (TTRDM-C04-AC-02; TTRDM-BR-066)

### Requirement 7: TTRDM-REQ-F-059 (legacy interaction)

**Business need (TTRDM-C04-N-03):** The system shall say 'No more pages for these search conditions' when the administrator asks for a page past the last, and 'No more pages to display' when they ask again.

**As built today:** When the user presses F8 and there is no next page, the system shall redisplay the current page with 'No more pages for these search conditions' the first time, and 'No more pages to display' on a further F8 press.

#### Acceptance criteria

1. When the user presses F8 and there is no next page, the system shall redisplay the current page with 'No more pages for these search conditions' the first time, and 'No more pages to display' on a further F8 press. (rules TTRDM-BR-067)
2. GIVEN The list shows the last page of matching types WHEN the administrator selects Next page, and then selects Next page again THEN the current page is shown with 'No more pages for these search conditions' the first time and 'No more pages to display' the second time (TTRDM-C04-AC-07; TTRDM-BR-067)

### Requirement 8: TTRDM-REQ-F-060 (legacy interaction)

**Business need (TTRDM-C04-N-04):** The system shall let the administrator leave the list, keeping the work done, for the screen that called it (the admin menu when there is none), or go to the screen for adding a transaction type.

**As built today:** When the user presses F3 on the transaction type list, the system shall commit the work done and transfer control to the calling program, which is the admin menu (COADM01C, transaction 'CA00') whenever no other caller is recorded or the list itself was the last screen.

#### Acceptance criteria

1. When the user presses F3 on the transaction type list, the system shall commit the work done and transfer control to the calling program, which is the admin menu (COADM01C, transaction 'CA00') whenever no other caller is recorded or the list itself was the last screen. (rules TTRDM-BR-068)
2. GIVEN The administrator opened the transaction type list and no other calling screen is recorded WHEN the administrator selects Back THEN the work done is committed and the admin menu is shown (TTRDM-C04-AC-08; TTRDM-BR-068)

### Requirement 9: TTRDM-REQ-F-061 (legacy interaction)

**Business need (TTRDM-C04-N-04):** The system shall let the administrator leave the list, keeping the work done, for the screen that called it (the admin menu when there is none), or go to the screen for adding a transaction type.

**As built today:** When the user presses F2 on the transaction type list screen, the system shall transfer control to the transaction type add/update program 'COTRTUPC', asking it to show its screen (map 'CTRTUPA'), without committing first.

#### Acceptance criteria

1. When the user presses F2 on the transaction type list screen, the system shall transfer control to the transaction type add/update program 'COTRTUPC', asking it to show its screen (map 'CTRTUPA'), without committing first. (rules TTRDM-BR-069)
2. GIVEN The transaction type list is shown WHEN the administrator selects Add transaction type THEN the transaction type add/update screen is shown, without committing first (TTRDM-C04-AC-09; TTRDM-BR-069)

## Screens and components

### Transaction types (S-TRAN-TYPE-LIST)

Filter and page transaction types, edit a description in its row, delete a type after confirming, or add a new one.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Description contains | text | Optional; matches any part of the description |  |  | TTRDM-REQ-F-053 |
| Transaction types | table | Type code, Description; 7 rows a page with Previous / Next and page number | Next is disabled on the last page with a note that there are no more pages. |  | TTRDM-REQ-F-057 |
| Add transaction type | button |  |  | S-TRAN-TYPE-EDIT | TTRDM-REQ-F-061 |
| Back to main navigation | link |  |  | S-APP-SHELL | TTRDM-REQ-F-060 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-064 Refresh first page on PF7 at top: a paging key.
- TTRDM-BR-065 Page backward on PF7: a paging key.
- TTRDM-BR-067 Warn no more pages after last: a paging key.
- TTRDM-BR-068 Exit to calling program on PF3: an exit key, session plumbing.
- TTRDM-BR-069 Open add screen on PF2: an exit key.

## Data models

#### TRANSACTION_TYPE

Table of COTRTLIC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTLIC): see data-contracts.md.
- COTTL01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RPY (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RWY (working storage of COTRTLIC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTLIC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTLIC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTLIC): see data-contracts.md.
- CVACT02Y (working storage of COTRTLIC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTLIC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-061 | Build contains-match description pattern | business rule | WHEN a description filter is entered, THE transaction type list SHALL show only types whose description contains the entered text, after removing leading and trailing spaces (the text is wrapped as '%text%' and matched with LIKE). | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1142-1164, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-352, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:354-368 |
| TTRDM-BR-062 | Treat blank description filter as absent | business rule | WHEN the description filter is blank, THE transaction type list SHALL treat it as not supplied and apply no description restriction. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1142-1164, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-352, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:354-368 |
| TTRDM-BR-063 | Description filter is a substring (contains) match | business rule | WHEN both a type code filter and a description filter are supplied, THE transaction type list SHALL show only types that match both. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1142-1164, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-352, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:354-368 |
| TTRDM-BR-064 | Refresh first page on PF7 at top | legacy interaction | WHEN the user presses F7 while the first page is shown, THE Transaction Type List screen SHALL re-read and redisplay the first page and show 'No previous pages to display'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:654-661, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:721-734, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-790, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:870-878 |
| TTRDM-BR-065 | Page backward on PF7 | legacy interaction | WHEN the user presses F7 on a page after the first, THE Transaction Type List screen SHALL reduce the page number by one, clear any row selections, and show the up to 7 transaction types that come immediately before the first code on the current page, in code order and matching the current type and description filters. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:654-661, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:721-734, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-790, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:870-878 |
| TTRDM-BR-066 | Fill previous page of transaction types | design note | WHEN reading the previous page, THE Transaction Type List screen SHALL read codes below the current first code in descending order and fill the page from the bottom row upward, stopping when the top row is filled. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:654-661, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:721-734, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-790, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:870-878 |
| TTRDM-BR-067 | Warn no more pages after last | legacy interaction | WHEN the user presses F8 and there is no next page, THE Transaction Type List screen SHALL redisplay the current page with 'No more pages for these search conditions' the first time, and 'No more pages to display' on a further F8 press. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:654-661, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:721-734, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-790, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:870-878 |
| TTRDM-BR-068 | Exit to calling program on PF3 | legacy interaction | WHEN the user presses F3 on the transaction type list, THE Transaction Type List SHALL commit the work done and transfer control to the calling program, which is the admin menu (COADM01C, transaction 'CA00') whenever no other caller is recorded or the list itself was the last screen. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:47-53, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:591-625, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:630-652, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:899-903 |
| TTRDM-BR-069 | Open add screen on PF2 | legacy interaction | WHEN the user presses F2 on the transaction type list screen, THE Transaction Type List SHALL transfer control to the transaction type add/update program 'COTRTUPC', asking it to show its screen (map 'CTRTUPA'), without committing first. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:47-53, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:591-625, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:630-652, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:899-903 |

### Worked examples

- TTRDM-BR-062: Description filter = (blank); Type code filter = (blank) → All transaction types are listed.
- TTRDM-BR-064: Page = 1; Key = F7 → Page 1 is shown again with the message 'No previous pages to display'.
- TTRDM-BR-065: Page = 2; First code on page = 08; Filters = none; Key = F7 → Page 1 shows codes 01 to 07 in ascending order, top to bottom.
- TTRDM-BR-066: First code on page = 08; Key = F7 → Code 07 goes in row 7, 06 in row 6, ... 01 in row 1; 01 becomes the new first code.
- TTRDM-BR-067: Page = 3 (last); Key = F8 → Page 3 is shown again with 'No more pages for these search conditions'.
- TTRDM-BR-067: Page = 3 (last), F8 already pressed once; Key = F8 again → Message 'No more pages to display'.
- TTRDM-BR-068: Key pressed = F3; Screen last shown = Transaction type list → Changes are committed and the admin menu (COADM01C, transaction 'CA00') is shown.
- TTRDM-BR-069: Key pressed = F2; Screen last shown = Transaction type list → The transaction type add/update screen (COTRTUPC) opens.

## Decision tables

#### Transaction type list filters

| Type code filter supplied | Description filter supplied (not blank) | Transaction types shown | Rule |
|---|---|---|---|
| any | yes | Only types whose description contains the entered text (trimmed, matched as '%text%' with LIKE) | TTRDM-BR-061 |
| any | no (blank) | No description restriction applied | TTRDM-BR-062 |
| yes | yes | Only types that match both filters | TTRDM-BR-063 |
| yes | no (blank) | **Gap:** No rule states how the type code filter alone is matched (exact code, starting code or other). | |


## Design notes

- TTRDM-BR-066: The previous-page query selects matching codes below the current page's first code in descending order with a limit of 7, then reverses the result so the page is shown in ascending code order.

## Open questions

- SME-184: When the user presses F3 to leave the transaction-type maintenance list, which screen or screens should they return to? (Product owner) On TTRDM-BR-068, TTRDM-BR-069.
- SME-185: The error message for the transaction-type code filter says it must be a 2-digit number, but the system only checks that it is a number. Should the new system also require exactly 2 digits? (Business analyst) On TTRDM-BR-062.
- SME-187: On the transaction-type maintenance list, PF3 restarts the list when the user arrives from the add/update screen, but it also exits to the previous screen. When both could apply, which should happen? (Business analyst) On TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-068, TTRDM-BR-069.
- SME-188: When no transaction types match the filters entered, should the system show a message, and if so, what should it say? (Business analyst) On TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-068, TTRDM-BR-069.
- SME-189: When reading the transaction-type data fails, what diagnostic message should be shown, and to whom? (Application architect) On TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-068, TTRDM-BR-069.
- SME-190: On the transaction-type maintenance list, if fewer than 7 earlier records remain when paging back (for example, because others deleted rows), should the screen show a partial page? (Business owner) On TTRDM-BR-067.
- SME-191: Should the transaction-type description search ignore upper and lower case, and should '%' or '_' typed by the user be searched for as ordinary characters rather than act as wildcards? (Business owner) On TTRDM-BR-063.
- SME-192: Should only administrators be able to maintain transaction types? Today the screen treats anyone who opens it directly as an administrator and never checks their role, and F2 resets the user type to an ordinary user. (Security officer) On TTRDM-BR-069.
- DEF-087: Is this intended? F2 sets the user type to regular user (CDEMO-USRTYP-USER) before passing control to the add/update program, while every other exit sets it to admin. The admin user type is lost on that path. (Subject-matter expert) On TTRDM-BR-068, TTRDM-BR-069.
- DEF-098: Is this intended? Reading the previous page treats running out of rows (end of data) as a database error, so if fewer than 7 earlier codes match (e.g. after the filter is changed while on page 2 or rows were deleted) the screen shows 'Error on fetch Cursor C-TR-TYPE-BACKWARD' and the first code is not updated. Separately, the page number holds one digit, so after page 9 it wraps and the program treats the page as the first page. (Subject-matter expert) On TTRDM-BR-064, TTRDM-BR-065, TTRDM-BR-066, TTRDM-BR-067.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
