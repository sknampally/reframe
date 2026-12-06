# Implementation plan: Page through the credit card list (CCRM-C02)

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
| Cards | table | Account number, Card number, Active (Yes/No); 7 rows a page with Previous / Next and page number; 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' when nothing matches | Previous is disabled on the first page ('NO PREVIOUS PAGES TO DISPLAY'); Next is disabled on the last ('NO MORE PAGES TO DISPLAY'). |  | CCRM-REQ-F-018, CCRM-REQ-F-021, CCRM-REQ-F-026, CCRM-REQ-F-028 |

Also in its journeys, with nothing of this capability: Card details (S-CARD-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-019 Page forward on PF8: a paging key.
- CCRM-BR-022 Page backward on PF7: a paging key.
- CCRM-BR-023 Position backward read at page start: a paging key.
- CCRM-BR-026 Reload first page on PF7 at start: a paging key.
- CCRM-BR-027 Choose paging and guidance messages: a paging key.
- CCRM-BR-028 Paging key handling and page-number tracking: a paging key.
- CCRM-BR-030 Choose paging and guidance messages: a paging key.
- CCRM-BR-031 Choose paging and guidance messages: a paging key.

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

- CCRM-BR-024: Going back is a reverse keyset query (card number less than the current page's first card, filters applied, descending, limit 7), shown in ascending order; the smallest card number returned becomes the new page's first-card anchor.
- CCRM-BR-025: After going back, the paging state must record that a next page exists and set its start anchor to the first card of the page just left, so Next returns to it.
- CCRM-BR-029: Keep a 'last page already shown' flag in the list's view state; clear it on any action other than Next, so the 'NO MORE PAGES TO DISPLAY' message appears only on a repeated Next at the end.

## Decision tables

#### Card list paging keys

| Key pressed | Current page | Next page exists | Last page marked as shown | Paging action and message | Rule |
|---|---|---|---|---|---|
| PF8 | any | yes | any | Page number plus one; next page read forward from the card found just after the current page | CCRM-BR-019 |
| PF8 | any | no | no | Hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' shown; last page marked as shown | CCRM-BR-030 |
| PF8 | any | no | yes | Page redisplayed with 'NO MORE PAGES TO DISPLAY' | CCRM-BR-031 |
| PF7 | other than page 1 | any | any (reset to not shown) | Page number minus one; previous page read backward from the current page's first card | CCRM-BR-022 |
| PF7 | page 2 | any | any (reset to not shown) | Page 1 shown with 'NO PREVIOUS PAGES TO DISPLAY' | CCRM-BR-028 |
| PF7 | page 1 | any | any (reset to not shown) | Page 1 re-read forward from its first card and redisplayed with 'NO PREVIOUS PAGES TO DISPLAY' and no action hint | CCRM-BR-026 |
| other than PF3, PF7, PF8 or a row selection | any | any | any (reset to not shown) | Current page re-read forward from its first card, filtered and displayed |  |
| PF7 | other than page 1 | any | any | **Gap:** The rules do not say what happens when the backward read reaches the start of the card file before seven matching cards are found (for example after the filters were changed). | |

