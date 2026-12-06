# Design: Browse and filter the transaction type list (TTRDM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Administrators get a paged list of transaction types, seven per page in type code order, that they can narrow by an exact two-digit type code and by description text, so they can find the type they want to review or maintain. It must never show types that don't match the filters, never page past the end without saying so, and never keep stale paging after the filters change.

Runs as online. Journeys: J16.

## Screens and components

### Transaction types (S-TRAN-TYPE-LIST)

Filter and page transaction types, edit a description in its row, delete a type after confirming, or add a new one.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Transaction types | page |  |  |  | TTRDM-REQ-F-013 |
| Filter | form |  |  |  | TTRDM-REQ-F-026, TTRDM-REQ-F-027 |
| Type code | text | Optional, 2 digits; blank or 00 means all | If supplied, 2 digits: 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'. |  | TTRDM-REQ-F-023, TTRDM-REQ-F-024 |
| Apply filter | button |  | When no type matches, the filters are marked and the page says no records were found — change the filter. |  | TTRDM-REQ-F-028 |
| Transaction types | table | Type code, Description; 7 rows a page with Previous / Next and page number | Next is disabled on the last page with a note that there are no more pages. |  | TTRDM-REQ-F-011, TTRDM-REQ-F-018 |
| Page message | message | Information and errors saying what to fix |  |  | TTRDM-REQ-F-033 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-015 Restart listing when arriving fresh: an exit key.
- TTRDM-BR-021 Flag last page after full page: a paging key.
- TTRDM-BR-022 Page forward on PF8: a paging key.
- TTRDM-BR-023 Handle end of matching types: a paging key.
- TTRDM-BR-024 Show action hint on final page: a paging key.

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
| TTRDM-BR-013 | Retrieve filtered transaction types forward | formatting | THE transaction type list SHALL show at most 7 transaction types per page, in ascending type code order, starting at the page's start code, and only those matching the type code filter and the description filter when either has been entered. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-352, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1603-1723, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-776, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60 |
| TTRDM-BR-014 | Store fetched transaction type in page row | design note | WHEN a transaction type is read for the page, THE transaction type list SHALL place its code and description in the next screen row, remember the first row's code as the start of the current page, and set the page number to 1 if it is 0 when the first row is loaded. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-352, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1603-1723, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-776, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60 |
| TTRDM-BR-015 | Restart listing when arriving fresh | legacy interaction | WHEN the user arrives at the transaction type list from another program (such as the admin menu), or returns to it with F3 from the add/update transaction 'CTTU', THE Transaction Type List SHALL discard the previous listing state, treat the request as Enter and show the list from the first page. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:544-554, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:870-878 |
| TTRDM-BR-016 | Restart list on fresh arrival | business rule | WHEN the transaction type list is entered from another program, or F3 is pressed when returning from the add/update transaction 'CTTU', THE Transaction Type List SHALL discard the earlier screen context and handle the request as a fresh Enter. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:544-554 |
| TTRDM-BR-017 | Show list for other requests | formatting | WHEN a request is not an input error, a paging request that can be served, or a delete or update step, THE Transaction Type List SHALL re-read and show the list starting from the first type code of the current page. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:870-878 |
| TTRDM-BR-018 | Redisplay list after input errors | error handling | WHEN the submitted list screen contains an input error, THE Transaction Type List SHALL redisplay the screen with the error message, re-reading the current page from its first type code only when both the type code and description filters are valid. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:698-720 |
| TTRDM-BR-019 | Confirm next page exists after full page | business rule | WHEN the 7th row of a page has been loaded and one more matching transaction type exists, THE transaction type list SHALL record that a next page exists and remember that further type's code as where the next page starts. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-352, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1603-1723, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-776, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60 |
| TTRDM-BR-020 | Handle end of matching types | design note | WHEN no more matching transaction types remain while a page is being read, THE Transaction Type List SHALL stop reading and record that no next page exists. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1694-1705, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1674-1680, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:253-256 |
| TTRDM-BR-021 | Flag last page after full page | legacy interaction | WHEN a page has fewer than 7 matching types, or exactly 7 and no further match, THE transaction type list SHALL record that no next page exists, and if the user pressed PF8 and no other message is pending, show 'No more pages for these search conditions'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-352, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1603-1723, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-776, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60 |
| TTRDM-BR-022 | Page forward on PF8 | legacy interaction | WHEN the user presses PF8 and a next page exists, THE transaction type list SHALL add 1 to the page number, load the next page starting at the remembered next-page code, and clear any row action selections. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-352, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1603-1723, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-776, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60 |
| TTRDM-BR-023 | Handle end of matching types | legacy interaction | WHEN the matching types run out during a page-down (F8) and no other message is pending, THE Transaction Type List SHALL show 'No more pages for these search conditions'. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1694-1705, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1674-1680, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:253-256 |
| TTRDM-BR-024 | Show action hint on final page | legacy interaction | WHEN the user pages down (F8), no further page exists and the last page has not yet been shown, THE Transaction Type List SHALL show the prompt 'Type U to update, D to delete any record' if no other prompt is set, and record that the last page has been shown. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1536-1549, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:657-661 |
| TTRDM-BR-025 | Handle end of matching types | formatting | WHEN the list is on page 1 and no transaction type matches the search, THE Transaction Type List SHALL show 'No records found for this search condition.'. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1694-1705, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1674-1680, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:253-256 |
| TTRDM-BR-026 | Retrieve filtered transaction types forward | error handling | WHEN the transaction type table cannot be opened for reading, THE transaction type list SHALL show the page with no rows; WHEN a read fails with an unexpected database error, THE list SHALL stop loading and show the database error message. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-352, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1603-1723, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-776, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60 |
| TTRDM-BR-027 | Treat missing type filter as blank | business rule | WHEN the type code filter is empty, all spaces or all zeros, THE Transaction Type List SHALL treat the type code filter as not supplied and list transaction types without filtering by type code. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1096-1107, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1111-1122 |
| TTRDM-BR-028 | Transaction type code filter must be blank or a 2-digit number | business rule | WHEN the type code filter is left blank or entered as '00', THE transaction type list screen SHALL apply no type code filter. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1096-1123, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:310-312, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:340-350, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1477-1480 |
| TTRDM-BR-029 | Reject non-numeric type code filter | business rule | WHEN a type code filter is supplied that is not two digits, THE transaction type list screen SHALL reject it with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', show the field in red with the cursor on it, protect the row selection fields, and not re-read the list. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1096-1123, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:310-312, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:340-350, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1477-1480 |
| TTRDM-BR-030 | Apply numeric type code filter | business rule | WHEN a two-digit numeric type code filter is supplied, THE transaction type list screen SHALL accept it and list only the transaction type with exactly that code. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1096-1123, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:310-312, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:340-350, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1477-1480 |
| TTRDM-BR-031 | Verify filters only when one applies | business rule | WHEN at least one of the type code filter or the description filter has been accepted as valid, THE transaction type list screen SHALL count the transaction types that match every valid filter (type code exactly, description containing the text); WHEN neither filter is valid, THE screen SHALL skip this check. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1239-1268, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1801-1833, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:103-110, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1477-1485 |
| TTRDM-BR-032 | Skip filter match check without filters | business rule | WHEN neither the type code filter nor the description filter has been accepted as valid (both blank, or a supplied filter failed its own check), THE Transaction Type List SHALL skip the check that the filters match at least one transaction type. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1239-1246, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1248-1267, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1111-1121, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1147-1153 |
| TTRDM-BR-033 | Reject filters matching no records | business rule | WHEN no transaction type matches the valid filters, THE transaction type list screen SHALL treat the input as in error, show each supplied filter in red with the cursor on it, protect the row selection fields, not re-read the list, and show 'No Records found for these filter conditions'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1239-1268, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1801-1833, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:103-110, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1477-1485 |
| TTRDM-BR-034 | Count transaction types matching filters | error handling | WHEN the count of matching transaction types fails in the database, THE transaction type list screen SHALL treat the input as in error and, if no message is set yet, build 'Error reading TRANSACTION_TYPE table ' with the SQL code; because the count stays zero, that message is then replaced by 'No Records found for these filter conditions'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1239-1268, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1801-1833, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:103-110, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1477-1485 |
| TTRDM-BR-035 | Reset paging when type filter changes | business rule | WHEN the type code filter entered differs from the one used for the list on screen, THE transaction type list SHALL forget its paging position (first and last type codes, page number, next-page indicator) and list again from the first matching type code as page 1. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:498-502, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:960-976, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1047, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1125-1137 |
| TTRDM-BR-036 | Reset paging when description filter changes | business rule | WHEN the description filter entered differs from the one used for the list on screen, THE transaction type list SHALL forget its paging position (first and last type codes, page number, next-page indicator) and list again from the first matching type code as page 1. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:498-502, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:960-976, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1047, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1125-1137 |
| TTRDM-BR-037 | Suppress prompts when filters are invalid | formatting | WHEN no delete or update has just completed and the type code filter or the description filter is invalid, THE Transaction Type List SHALL show no action prompt, leaving only the filter's error message on the screen. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1506-1513, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1557, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1575-1579 |
| TTRDM-BR-038 | Show default record action hint | formatting | WHEN none of the earlier message cases applies (no delete or update just done, no filter error, no confirm prompt, no paging message), THE Transaction Type List SHALL show the informational message 'Type U to update, D to delete any record'. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1555, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1320, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:236-240, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1575-1578 |
| TTRDM-BR-039 | Clear prompt and publish error text | formatting | THE Transaction Type List SHALL always show the current error or return message (empty when there is none) in the screen's error message line each time the screen is sent. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1557, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1274-1287, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1320, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1550-1555 |

### Worked examples

- TTRDM-BR-013: Transaction types on file = 01 to 10; Filters = none → The first page shows types 01 to 07 as page 1.
- TTRDM-BR-013: Transaction types on file = 01 to 10; Type code filter = 03 → The page shows only type 03.
- TTRDM-BR-015: Arriving from = Admin menu COADM01C → The list starts at page 1 and no earlier filters or selections remain.
- TTRDM-BR-015: Arriving from = Add/update transaction 'CTTU'; Key pressed = F3 → The list restarts at page 1.
- TTRDM-BR-016: Arriving from = Add/update transaction 'CTTU'; Key pressed = F3 → The request is treated as Enter and the list is shown from the first page.
- TTRDM-BR-017: Key pressed = Enter; Rows marked = none; First type code on page = '03' → The page is shown again starting from type '03'.
- TTRDM-BR-017: Key pressed = F8; Next page exists = no → The current page is shown again.
- TTRDM-BR-018: Row action = 'X'; Filters = valid → The page is re-read and shown with 'Action code selected is invalid'.
- TTRDM-BR-018: Type code filter = invalid → The screen is shown again with the filter error, and the list is not re-read.
- TTRDM-BR-019: Transaction types on file = 01 to 10; Page shown = 01 to 07 → A next page exists and it will start at type 08.
- TTRDM-BR-020: Matching types left after row 4 = none → The page shows 4 rows and paging down is not offered.
- TTRDM-BR-021: Transaction types on file = 01 to 07; Key pressed = PF8 → Types 01 to 07 are shown, no next page exists and the message 'No more pages for these search conditions' is shown.
- TTRDM-BR-021: Transaction types on file = 01 to 05; Key pressed = Enter → Types 01 to 05 are shown, no next page exists and no paging message is shown.
- TTRDM-BR-022: Transaction types on file = 01 to 10; Current page = 1 (types 01 to 07); Key pressed = PF8 → Page 2 shows types 08 to 10 with no row selections.
- TTRDM-BR-023: Key pressed = F8; Matching types after this page = none → The message 'No more pages for these search conditions' appears.
- TTRDM-BR-024: Key pressed = F8; Next page exists = no; Last page already shown = no → The prompt 'Type U to update, D to delete any record' appears; a further F8 gives 'No more pages to display'.
- TTRDM-BR-026: Database read = fails with an unexpected error → Loading stops and a database error message naming 'C-TR-TYPE-FORWARD' is shown.
- TTRDM-BR-027: Type code filter = 00 → The filter counts as not supplied; no error is given and all types are eligible.
- TTRDM-BR-027: Type code filter = (blank) → The filter counts as not supplied.
- TTRDM-BR-027: Type code filter = 05 → The filter is accepted and only type 05 is matched.
- TTRDM-BR-028: Type code filter = (blank) → All transaction types are listed, subject to any description filter
- TTRDM-BR-028: Type code filter = 00 → Treated as no filter; all transaction types are listed
- TTRDM-BR-029: Type code filter = 0A → Rejected with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', field shown red
- TTRDM-BR-029: Type code filter = 5 → Rejected with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'
- TTRDM-BR-030: Type code filter = 05 → Only transaction type 05 is listed
- TTRDM-BR-031: Type code filter = 01; Description filter = (blank) → The screen counts transaction types with type code 01
- TTRDM-BR-031: Type code filter = (blank); Description filter = (blank) → No count is made; the full list is shown
- TTRDM-BR-032: Type code filter = (blank); Description filter = (blank) → No match check is made, so 'No Records found for these filter conditions' cannot be raised; the list is shown unfiltered.
- TTRDM-BR-032: Type code filter = AB; Description filter = (blank) → The type filter fails with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' and the match check is skipped.
- TTRDM-BR-033: Type code filter = 99; Transaction types with code 99 = none → Type code filter shown red, row selections protected, message 'No Records found for these filter conditions'
- TTRDM-BR-033: Description filter = ZZZZ; Types whose description contains ZZZZ = none → Description filter shown red, message 'No Records found for these filter conditions'
- TTRDM-BR-034: Type code filter = 05; Database count result = SQLCODE -904 → Input treated as in error; the screen finally shows 'No Records found for these filter conditions' with the filter in red
- TTRDM-BR-035: Page shown = 3; Previous type code filter = (blank); Type code filter entered = 02 → The list is read again from the start with filter 02, and page 1 is shown.
- TTRDM-BR-035: Previous type code filter = 02; Type code filter entered = 02 → The filter has not changed, so the paging position is kept.
- TTRDM-BR-036: Page shown = 2; Previous description filter = (blank); Description filter entered = Pay → The list is read again from the start, showing only matching types, as page 1.
- TTRDM-BR-036: Previous description filter = (blank); Description filter entered = (blank) → The filter has not changed, so the paging position is kept.
- TTRDM-BR-037: Type code filter = invalid; Delete or update just done = no → The filter error message shows and no prompt such as 'Type U to update, D to delete any record' appears.
- TTRDM-BR-038: Key pressed = Enter; Row actions = (none); Filters = valid, unchanged → The informational line shows 'Type U to update, D to delete any record'.
- TTRDM-BR-038: Key pressed = F8; Next page = exists → The informational line shows 'Type U to update, D to delete any record'.
- TTRDM-BR-039: Key pressed = F7; Page shown = first page → The error message line shows 'No previous pages to display'.
- TTRDM-BR-039: Type code filter = XY → The error message line shows 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'.
- TTRDM-BR-039: Input = valid, no problems → The error message line is empty.

## Decision tables

#### Type code and description filter handling

| Type code filter entered | Any filter accepted as valid | Matching transaction types found | List screen result | Rule |
|---|---|---|---|---|
| Blank or '00' | - | - | No type code filter applied | TTRDM-BR-028 |
| Empty, all spaces or all zeros | - | - | Type code filter treated as not supplied; list without type code filtering | TTRDM-BR-027 |
| Not two digits | - | - | Reject with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'; field red; row selections protected; list not re-read | TTRDM-BR-029 |
| Two-digit number | Yes | Yes | List only the transaction type with exactly that code | TTRDM-BR-030 |
| - | No | - | Skip the check that filters match at least one transaction type | TTRDM-BR-032 |
| - | Yes | No | Input in error; supplied filters red; row selections protected; show 'No Records found for these filter conditions' | TTRDM-BR-033 |
| - | Yes | Count failed in database | Input in error; 'Error reading TRANSACTION_TYPE table ' replaced by 'No Records found for these filter conditions' | TTRDM-BR-034 |

#### Page down (PF8) handling

| PF8 pressed | Next page exists | Last page already shown | Paging result | Rule |
|---|---|---|---|---|
| Yes | Yes | - | Add 1 to page number; load next page from remembered code; clear row action selections | TTRDM-BR-022 |
| Yes | No | No | Show 'Type U to update, D to delete any record' if no other prompt set; record last page shown | TTRDM-BR-024 |
| Yes | No | - | Show 'No more pages for these search conditions' if no other message pending | TTRDM-BR-023 |
| Yes | No | No | **Gap:** R19 and R21 both apply to the first PF8 past the end; the rules do not say which message the user finally sees. | |


## Design notes

- TTRDM-BR-014: The page query returns the matching types ordered by code with the page number (starting at 1) and the first code of the page; the client keeps that first code as the anchor for redisplaying the same page and for paging backward (keyset pagination, not offsets).
- TTRDM-BR-020: Fetch one row more than the page size (8 for a page of 7) so the service can tell whether a next page exists and where it starts, and return a hasNext flag instead of the client reading on until the data runs out.

## Open questions

- SME-184: When the user presses F3 to leave the transaction-type maintenance list, which screen or screens should they return to? (Product owner) On TTRDM-BR-015.
- SME-185: The error message for the transaction-type code filter says it must be a 2-digit number, but the system only checks that it is a number. Should the new system also require exactly 2 digits? (Business analyst) On TTRDM-BR-018, TTRDM-BR-032, TTRDM-BR-027, TTRDM-BR-030, TTRDM-BR-033, TTRDM-BR-034, TTRDM-BR-035, TTRDM-BR-036.
- SME-187: On the transaction-type maintenance list, PF3 restarts the list when the user arrives from the add/update screen, but it also exits to the previous screen. When both could apply, which should happen? (Business analyst) On TTRDM-BR-016, TTRDM-BR-029, TTRDM-BR-030, TTRDM-BR-031, TTRDM-BR-034.
- SME-188: When no transaction types match the filters entered, should the system show a message, and if so, what should it say? (Business analyst) On TTRDM-BR-016, TTRDM-BR-029, TTRDM-BR-030, TTRDM-BR-031, TTRDM-BR-034.
- SME-189: When reading the transaction-type data fails, what diagnostic message should be shown, and to whom? (Application architect) On TTRDM-BR-016, TTRDM-BR-029, TTRDM-BR-030, TTRDM-BR-031, TTRDM-BR-034.
- DEF-007: Is this intended? The page number is a single digit (WS-CA-SCREEN-NUM PIC 9(1)); paging forward from page 9 truncates it to 0, the read then resets it to 1, so page 10 is shown as page 1 and treated as the first page for PF7. (Subject-matter expert) On TTRDM-BR-019, TTRDM-BR-021, TTRDM-BR-022, TTRDM-BR-014, TTRDM-BR-026.
- DEF-027: Is this intended? When the COUNT query fails, the count host variable is never set and stays zero, so 1290-CROSS-EDITS then overwrites the formatted 'Error reading TRANSACTION_TYPE table ' message with 'No Records found for these filter conditions'. The user is told there are no records instead of being told that the database failed. (Subject-matter expert) On TTRDM-BR-031, TTRDM-BR-033, TTRDM-BR-034.
- DEF-067: Is this intended? The check meant to drop row selections when a filter changes tests the filter-changed flags before this submission sets them, so it never fires. The 'D' or 'U' stays on the same line of the re-filtered list, and the pending-action flag is set for it. If the user then presses F10, the filters and the selected line are unchanged, so the record now shown on that line is deleted or updated, not the one the user originally marked. (Subject-matter expert) On TTRDM-BR-035, TTRDM-BR-036.
- DEF-143: Is this intended? 'No records found for this search condition.' depends on the page counter being 1. On a fresh entry with no matching rows the counter is still 0, and on later pages it is above 1, so an empty result gives no message in those cases. (Subject-matter expert) On TTRDM-BR-025.
- DEF-145: Is this intended? The screen set-up always empties the informational message before the message logic runs. As a result the 'next page exists' and 'otherwise clear' branches, and the 'only if no message yet' guards on the delete and update prompts, never make a difference. The code looks written to keep an earlier message, but it cannot. (Subject-matter expert) On TTRDM-BR-039.
- DEF-147: Is this intended? The 'next page exists' alternative and the following 'otherwise clear the message' branch can never decide the outcome, because the informational message is always empty when this logic runs. (Subject-matter expert) On TTRDM-BR-038.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (40 in all).