# Implementation plan: Browse and filter the credit card list (CCRM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Cards (S-CARD-LIST)

Filter cards by account and/or card number, page through them and view or edit one from its row.

Prototype: `ui-reference/index.html#/S-CARD-LIST`. Replaces the legacy screens CCRDLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Cards | page |  |  |  | CCRM-REQ-F-003 |
| Filter cards | form |  |  |  | CCRM-REQ-F-011, CCRM-REQ-F-012 |
| Account number | text | Optional, 11 digits; blank or zeros means all accounts | If supplied, 11 digits: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. |  | CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007 |
| Card number | text | Optional, 16 digits; blank or zeros means all cards | If supplied, 16 digits: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. |  | CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010 |
| Apply filter | button |  |  |  | CCRM-REQ-F-002 |
| Cards | table | Account number, Card number, Active (Yes/No); 7 rows a page with Previous / Next and page number; 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' when nothing matches | Previous is disabled on the first page ('NO PREVIOUS PAGES TO DISPLAY'); Next is disabled on the last ('NO MORE PAGES TO DISPLAY'). |  | CCRM-REQ-F-015, CCRM-REQ-F-017 |
| Page message | message | Information and errors; a filter error names the filter to fix |  |  | CCRM-REQ-F-016 |

Also in its journeys, with nothing of this capability: Card details (S-CARD-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-011 Redisplay list after input errors: a paging key.
- CCRM-BR-013 Show current page by default: a paging key.

## Data model

#### CVACT02Y

File record of COCRDLIC. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(59) | text, 59 characters | string | VARCHAR(59) |  |

- COCOM01Y (working storage of COCRDLIC): see data-contracts.md.
- COTTL01Y (working storage of COCRDLIC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDLIC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDLIC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDLIC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDLIC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDLIC): see data-contracts.md.

## Design notes

- CCRM-BR-014: The list's paging state needs a page number that starts at 1 when the first matching card of a new search is placed; keep it in the screen's view state (or query parameters) rather than a server conversation area.
- CCRM-BR-015: Use keyset pagination: keep the first card number of the page shown as the anchor for redisplaying the page or going back, and query by card number with the filters applied (an indexed range read ordered by card number, limit 7).

## Decision tables

#### Card list filter validation

| Account filter entered | Card number filter entered | Filter handling and message shown | Rule |
|---|---|---|---|
| blank, spaces or all zeros | any | No account restriction applied (stored account set to zero) | CCRM-BR-005 |
| 11-digit number | any | Account accepted and kept as the session's account filter | CCRM-BR-007 |
| not entirely numeric (including fewer than 11 digits) | any | Rejected with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', filter in red with cursor, row selection locked, stored account cleared | CCRM-BR-006 |
| any | blank, spaces or all zeros | No card number restriction applied (stored card number set to zero) | CCRM-BR-008 |
| any | 16-digit number | Card number accepted and kept as the session's card filter | CCRM-BR-010 |
| not in error | not entirely numeric (including fewer than 16 digits) | Rejected with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER', filter in red with cursor, row selection locked, stored card number cleared | CCRM-BR-009 |
| not entirely numeric (including fewer than 11 digits) | not entirely numeric (including fewer than 16 digits) | Both filters in red; only the account filter message is shown | CCRM-BR-009 |

