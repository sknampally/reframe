# Page through the credit card list (CCRM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Lets staff move forward and back through the filtered card list, seven cards at a time, so they can see every card matching their search. Each page must hold the next or previous matching cards in card-number order with none skipped or repeated, and the user must be told clearly when there is no earlier or later page.

**User story:** As a staff user, I want to page forward and backward through the card list, so that I can see all the cards that match my search.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C02-N-01**: The system shall let the user move to the next page of matching cards, showing the cards that follow the current page and adding one to the page number, and shall know whether a further page exists. (restates CCRM-REQ-F-018, CCRM-REQ-F-019)
- **CCRM-C02-N-02**: The system shall tell the user 'NO MORE RECORDS TO SHOW' when the matching cards run out while a page is filled, unless another message is already shown. (restates CCRM-REQ-F-020)
- **CCRM-C02-N-03**: The system shall let the user move back a page, showing the 7 matching cards that come just before the current page in card-number order, subtracting one from the page number, and allowing Next to return to the page left. (restates CCRM-REQ-F-021, CCRM-REQ-F-022, CCRM-REQ-F-023, CCRM-REQ-F-024)
- **CCRM-C02-N-04**: The system shall, when the user asks for the previous page on page 1, show page 1 again with 'NO PREVIOUS PAGES TO DISPLAY' and no action hint. (restates CCRM-REQ-F-025, CCRM-REQ-F-026)
- **CCRM-C02-N-05**: The system shall, when the user asks for the next page on the last page, first show the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', and on asking again show that page with 'NO MORE PAGES TO DISPLAY', starting over whenever the user does anything else. (restates CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029)

## Requirements

### Requirement 1: CCRM-REQ-F-018 (legacy interaction)

**Business need (CCRM-C02-N-01):** The system shall let the user move to the next page of matching cards, showing the cards that follow the current page and adding one to the page number, and shall know whether a further page exists.

**As built today:** When the filters and selections pass their checks and the user presses PF8 while a next page exists, the system shall add one to the page number and read the next page forward, starting at the card found just after the current page.

#### Acceptance criteria

1. When the filters and selections pass their checks and the user presses PF8 while a next page exists, the system shall add one to the page number and read the next page forward, starting at the card found just after the current page. (rules CCRM-BR-019)
2. GIVEN Page 1 of the card list is shown with valid filters and more matching cards exist after it WHEN The user chooses Next THEN Page 2 is shown, starting with the first matching card after the last card of page 1, and the page number shows 2 (CCRM-C02-AC-07; CCRM-BR-019)

### Requirement 2: CCRM-REQ-F-019 (business rule)

**Business need (CCRM-C02-N-01):** The system shall let the user move to the next page of matching cards, showing the cards that follow the current page and adding one to the page number, and shall know whether a further page exists.

**As built today:** When the seventh row has been filled, the system shall stop filling and read one more card, and if one exists, record that a next page exists and remember that card as where the next page starts.

#### Acceptance criteria

1. When the seventh row has been filled, the system shall stop filling and read one more card, and if one exists, record that a next page exists and remember that card as where the next page starts. (rules CCRM-BR-020)
2. GIVEN Cards on file: 10; Filters: blank WHEN the Card List processes these inputs THEN Page 1 shows cards 1-7, a next page exists, and the next page will start at card 8 (CCRM-C02-AC-01; CCRM-BR-020)

### Requirement 3: CCRM-REQ-F-020 (formatting)

**Business need (CCRM-C02-N-02):** The system shall tell the user 'NO MORE RECORDS TO SHOW' when the matching cards run out while a page is filled, unless another message is already shown.

**As built today:** When the card file ends while a page is being filled, or no card follows the seventh row, the system shall record that no next page exists and show 'NO MORE RECORDS TO SHOW' unless another message is already set.

#### Acceptance criteria

1. When the card file ends while a page is being filled, or no card follows the seventh row, the system shall record that no next page exists and show 'NO MORE RECORDS TO SHOW' unless another message is already set. (rules CCRM-BR-021)
2. GIVEN Cards on file: 10; Page: 2 WHEN the Card List processes these inputs THEN Cards 8-10 are shown, no next page, message 'NO MORE RECORDS TO SHOW' (CCRM-C02-AC-02; CCRM-BR-021)
3. GIVEN Cards on file: 7; Page: 1 WHEN the Card List processes these inputs THEN Cards 1-7 are shown, no next page, message 'NO MORE RECORDS TO SHOW' (CCRM-C02-AC-03; CCRM-BR-021)

### Requirement 4: CCRM-REQ-F-021 (legacy interaction)

**Business need (CCRM-C02-N-03):** The system shall let the user move back a page, showing the 7 matching cards that come just before the current page in card-number order, subtracting one from the page number, and allowing Next to return to the page left.

**As built today:** When the filters and selections pass their checks and the user presses PF7 on a page other than page 1, the system shall subtract one from the page number and read the previous page backward from the current page's first card.

#### Acceptance criteria

1. When the filters and selections pass their checks and the user presses PF7 on a page other than page 1, the system shall subtract one from the page number and read the previous page backward from the current page's first card. (rules CCRM-BR-022)
2. GIVEN Page 3 of the card list is shown with valid filters WHEN The user chooses Back THEN The page number shows 2 and the list shows the matching cards that come before the first card of page 3 (CCRM-C02-AC-08; CCRM-BR-022)

### Requirement 5: CCRM-REQ-F-022 (legacy interaction)

**Business need (CCRM-C02-N-03):** The system shall let the user move back a page, showing the 7 matching cards that come just before the current page in card-number order, subtracting one from the page number, and allowing Next to return to the page left.

**As built today:** When the user pages back from a page other than page 1, the system shall clear the seven rows, position at the current page's first card, skip that card, and read backward, filling rows from row 7 up to row 1 with the preceding cards that match the filters, until all seven rows are filled.

#### Acceptance criteria

1. When the user pages back from a page other than page 1, the system shall clear the seven rows, position at the current page's first card, skip that card, and read backward, filling rows from row 7 up to row 1 with the preceding cards that match the filters, until all seven rows are filled. (rules CCRM-BR-023)
2. GIVEN Page 2 is shown and at least 7 matching cards come before its first card WHEN The user chooses Back THEN All seven rows are refilled with the 7 matching cards immediately before page 2's first card, in card-number order, the last row being the card just before it; page 2's first card is not shown (CCRM-C02-AC-09; CCRM-BR-023)

### Requirement 6: CCRM-REQ-F-023 (design note)

**Business need (CCRM-C02-N-03):** The system shall let the user move back a page, showing the 7 matching cards that come just before the current page in card-number order, subtracting one from the page number, and allowing Next to return to the page left.

**As built today:** When the top row is filled during a backward read, the system shall remember that card as the first card of the page now shown.

#### Acceptance criteria

1. When the top row is filled during a backward read, the system shall remember that card as the first card of the page now shown. (rules CCRM-BR-024)
2. GIVEN Card placed in row 1: card 1 WHEN the Card List processes these inputs THEN Card 1 becomes the page's first card (CCRM-C02-AC-04; CCRM-BR-024)

### Requirement 7: CCRM-REQ-F-024 (design note)

**Business need (CCRM-C02-N-03):** The system shall let the user move back a page, showing the 7 matching cards that come just before the current page in card-number order, subtracting one from the page number, and allowing Next to return to the page left.

**As built today:** When the user pages back, the system shall record that a next page exists and remember the former page's first card as where the next page starts, so that PF8 returns to it.

#### Acceptance criteria

1. When the user pages back, the system shall record that a next page exists and remember the former page's first card as where the next page starts, so that PF8 returns to it. (rules CCRM-BR-025)
2. GIVEN Page 2 first card: card 8; Key: PF7 then PF8 WHEN the Card List processes these inputs THEN PF7 shows page 1; PF8 shows page 2 starting at card 8 again (CCRM-C02-AC-05; CCRM-BR-025) *Legacy interaction: PF8. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: CCRM-REQ-F-025 (legacy interaction)

**Business need (CCRM-C02-N-04):** The system shall, when the user asks for the previous page on page 1, show page 1 again with 'NO PREVIOUS PAGES TO DISPLAY' and no action hint.

**As built today:** When the filters and selections pass their checks and the user presses PF7 on page 1, the system shall re-read page 1 forward from its first card and redisplay it with the message 'NO PREVIOUS PAGES TO DISPLAY' and no action hint.

#### Acceptance criteria

1. When the filters and selections pass their checks and the user presses PF7 on page 1, the system shall re-read page 1 forward from its first card and redisplay it with the message 'NO PREVIOUS PAGES TO DISPLAY' and no action hint. (rules CCRM-BR-026, CCRM-BR-027)
2. GIVEN Page 1 of the card list is shown with valid filters WHEN The user chooses Back THEN Page 1 is read again from its first card and shown with the message 'NO PREVIOUS PAGES TO DISPLAY' and no action hint (CCRM-C02-AC-10; CCRM-BR-026, CCRM-BR-027)

### Requirement 9: CCRM-REQ-F-026 (legacy interaction)

**Business need (CCRM-C02-N-04):** The system shall, when the user asks for the previous page on page 1, show page 1 again with 'NO PREVIOUS PAGES TO DISPLAY' and no action hint.

**As built today:** When the user presses PF7 and the page then shown is page 1, the system shall show the message 'NO PREVIOUS PAGES TO DISPLAY'.

#### Acceptance criteria

1. When the user presses PF7 and the page then shown is page 1, the system shall show the message 'NO PREVIOUS PAGES TO DISPLAY'. (rules CCRM-BR-028)
2. GIVEN Page 2 of the card list is shown WHEN The user chooses Back and page 1 is then shown THEN The message 'NO PREVIOUS PAGES TO DISPLAY' is shown (CCRM-C02-AC-11; CCRM-BR-028)

### Requirement 10: CCRM-REQ-F-027 (design note)

**Business need (CCRM-C02-N-05):** The system shall, when the user asks for the next page on the last page, first show the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', and on asking again show that page with 'NO MORE PAGES TO DISPLAY', starting over whenever the user does anything else.

**As built today:** When the user presses any key other than PF8, the system shall reset its last-page indicator to 'not shown' before deciding what to do.

#### Acceptance criteria

1. When the user presses any key other than PF8, the system shall reset its last-page indicator to 'not shown' before deciding what to do. (rules CCRM-BR-029)
2. GIVEN key pressed: Enter; last page indicator: shown WHEN the card list processes these inputs THEN The indicator is reset to not shown, so the next PF8 on the last page shows the action hint again rather than 'NO MORE PAGES TO DISPLAY' (CCRM-C02-AC-06; CCRM-BR-029) *Legacy interaction: PF8. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 11: CCRM-REQ-F-028 (legacy interaction)

**Business need (CCRM-C02-N-05):** The system shall, when the user asks for the next page on the last page, first show the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', and on asking again show that page with 'NO MORE PAGES TO DISPLAY', starting over whenever the user does anything else.

**As built today:** When the user presses PF8, there is no further page, and the last page has not yet been marked as shown, the system shall show the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' and mark the last page as shown.

#### Acceptance criteria

1. When the user presses PF8, there is no further page, and the last page has not yet been marked as shown, the system shall show the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' and mark the last page as shown. (rules CCRM-BR-030)
2. GIVEN The last page of matching cards is shown and has not yet been marked as shown WHEN The user chooses Next THEN The hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' is shown and the last page is marked as shown (CCRM-C02-AC-12; CCRM-BR-030)

### Requirement 12: CCRM-REQ-F-029 (legacy interaction)

**Business need (CCRM-C02-N-05):** The system shall, when the user asks for the next page on the last page, first show the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', and on asking again show that page with 'NO MORE PAGES TO DISPLAY', starting over whenever the user does anything else.

**As built today:** When the user presses PF8 again on the last page after it has been marked as shown, the system shall redisplay that page with the message 'NO MORE PAGES TO DISPLAY'.

#### Acceptance criteria

1. When the user presses PF8 again on the last page after it has been marked as shown, the system shall redisplay that page with the message 'NO MORE PAGES TO DISPLAY'. (rules CCRM-BR-031)
2. GIVEN The last page is shown and already marked as shown WHEN The user chooses Next again THEN The same page is shown again with the message 'NO MORE PAGES TO DISPLAY' (CCRM-C02-AC-13; CCRM-BR-031)

## Screens and components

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

## Data models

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

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-019 | Page forward on PF8 | legacy interaction | WHEN the filters and selections pass their checks and the user presses PF8 while a next page exists, THE Card List SHALL add one to the page number and read the next page forward, starting at the card found just after the current page. | high | app/cbl/COCRDLIC.cbl:410-513, app/cbl/COCRDLIC.cbl:237-244, app/cbl/COCRDLIC.cbl:1191-1214, app/cbl/COCRDLIC.cbl:898-904 |
| CCRM-BR-020 | Detect next page after full page | business rule | WHEN the seventh row has been filled, THE Card List SHALL stop filling and read one more card; if one exists it SHALL record that a next page exists and remember that card as where the next page starts. | high | app/cbl/COCRDLIC.cbl:1123-1260, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:121-122, app/cbl/COCRDLIC.cbl:177-178 |
| CCRM-BR-021 | Detect next page after full page | formatting | WHEN the card file ends while a page is being filled, or no card follows the seventh row, THE Card List SHALL record that no next page exists and show 'NO MORE RECORDS TO SHOW' unless another message is already set. | high | app/cbl/COCRDLIC.cbl:1123-1260, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:121-122, app/cbl/COCRDLIC.cbl:177-178 |
| CCRM-BR-022 | Page backward on PF7 | legacy interaction | WHEN the filters and selections pass their checks and the user presses PF7 on a page other than page 1, THE Card List SHALL subtract one from the page number and read the previous page backward from the current page's first card. | high | app/cbl/COCRDLIC.cbl:410-513, app/cbl/COCRDLIC.cbl:237-244, app/cbl/COCRDLIC.cbl:1191-1214, app/cbl/COCRDLIC.cbl:898-904 |
| CCRM-BR-023 | Position backward read at page start | legacy interaction | WHEN the user pages back from a page other than page 1, THE Card List SHALL clear the seven rows, position at the current page's first card, skip that card, and read backward, filling rows from row 7 up to row 1 with the preceding cards that match the filters, until all seven rows are filled. | high | app/cbl/COCRDLIC.cbl:1264-1380, app/cbl/COCRDLIC.cbl:230-235, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:501-513 |
| CCRM-BR-024 | Backward page fill: previous 7 matching cards before the current first card | design note | WHEN the top row is filled during a backward read, THE Card List SHALL remember that card as the first card of the page now shown. | high | app/cbl/COCRDLIC.cbl:1264-1380, app/cbl/COCRDLIC.cbl:230-235, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:501-513 |
| CCRM-BR-025 | Position backward read at page start | design note | WHEN the user pages back, THE Card List SHALL record that a next page exists and remember the former page's first card as where the next page starts, so PF8 returns to it. | high | app/cbl/COCRDLIC.cbl:1264-1380, app/cbl/COCRDLIC.cbl:230-235, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:501-513 |
| CCRM-BR-026 | Reload first page on PF7 at start | legacy interaction | WHEN the filters and selections pass their checks and the user presses PF7 on page 1, THE Card List SHALL re-read page 1 forward from its first card and redisplay it. | high | app/cbl/COCRDLIC.cbl:410-513, app/cbl/COCRDLIC.cbl:237-244, app/cbl/COCRDLIC.cbl:1191-1214, app/cbl/COCRDLIC.cbl:898-904 |
| CCRM-BR-027 | Choose paging and guidance messages | legacy interaction | WHEN the user presses PF7 while on the first page, THE card list SHALL redisplay the first page with the message 'NO PREVIOUS PAGES TO DISPLAY' and no action hint. | high | app/cbl/COCRDLIC.cbl:410-414, app/cbl/COCRDLIC.cbl:895-930, app/cbl/COCRDLIC.cbl:669-670, app/cbl/COCRDLIC.cbl:112-122 |
| CCRM-BR-028 | Paging key handling and page-number tracking | legacy interaction | WHEN the user presses PF7 and the page then shown is page 1, THE Card List SHALL show the message 'NO PREVIOUS PAGES TO DISPLAY'. | high | app/cbl/COCRDLIC.cbl:410-513, app/cbl/COCRDLIC.cbl:237-244, app/cbl/COCRDLIC.cbl:1191-1214, app/cbl/COCRDLIC.cbl:898-904 |
| CCRM-BR-029 | Reset last-page indicator unless paging down | design note | WHEN the user presses any key other than PF8, THE card list SHALL reset its last-page indicator to 'not shown' (CA-LAST-PAGE-NOT-SHOWN) before deciding what to do. | high | app/cbl/COCRDLIC.cbl:410-414, app/cbl/COCRDLIC.cbl:895-930, app/cbl/COCRDLIC.cbl:669-670, app/cbl/COCRDLIC.cbl:112-122 |
| CCRM-BR-030 | Choose paging and guidance messages | legacy interaction | WHEN the user presses PF8, there is no further page, and the last page has not yet been marked as shown, THE card list SHALL show the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' and mark the last page as shown. | high | app/cbl/COCRDLIC.cbl:410-414, app/cbl/COCRDLIC.cbl:895-930, app/cbl/COCRDLIC.cbl:669-670, app/cbl/COCRDLIC.cbl:112-122 |
| CCRM-BR-031 | Choose paging and guidance messages | legacy interaction | WHEN the user presses PF8 again on the last page after it has been marked as shown, THE card list SHALL redisplay that page with the message 'NO MORE PAGES TO DISPLAY'. | high | app/cbl/COCRDLIC.cbl:410-414, app/cbl/COCRDLIC.cbl:895-930, app/cbl/COCRDLIC.cbl:669-670, app/cbl/COCRDLIC.cbl:112-122 |

### Worked examples

- CCRM-BR-019: Page = 3; Next page exists = Y; Key = PF8 → Page 4 is shown, starting at the card after the last card of page 3
- CCRM-BR-020: Cards on file = 10; Filters = blank → Page 1 shows cards 1-7, a next page exists, and the next page will start at card 8
- CCRM-BR-021: Cards on file = 10; Page = 2 → Cards 8-10 are shown, no next page, message 'NO MORE RECORDS TO SHOW'
- CCRM-BR-021: Cards on file = 7; Page = 1 → Cards 1-7 are shown, no next page, message 'NO MORE RECORDS TO SHOW'
- CCRM-BR-022: Page = 3; Key = PF7 → Page 2 is shown
- CCRM-BR-023: Page = 2; Page 2 first card = card 8 of 10; Filters = blank; Key = PF7 → Cards 7 down to 1 fill rows 7 to 1; card 8 is not shown
- CCRM-BR-024: Card placed in row 1 = card 1 → Card 1 becomes the page's first card
- CCRM-BR-025: Page 2 first card = card 8; Key = PF7 then PF8 → PF7 shows page 1; PF8 shows page 2 starting at card 8 again
- CCRM-BR-026: Page = 1; Key = PF7 → Page 1 is shown again
- CCRM-BR-027: page = 1; key pressed = PF7 → Page 1 is shown again with 'NO PREVIOUS PAGES TO DISPLAY'
- CCRM-BR-028: Page = 1; Key = PF7 → Message 'NO PREVIOUS PAGES TO DISPLAY'
- CCRM-BR-028: Page = 2; Key = PF7 → Page 1 is shown with 'NO PREVIOUS PAGES TO DISPLAY'
- CCRM-BR-029: key pressed = Enter; last page indicator = shown → The indicator is reset to not shown, so the next PF8 on the last page shows the action hint again rather than 'NO MORE PAGES TO DISPLAY'
- CCRM-BR-030: key pressed = PF8; page reached = last page (no cards after it); last page indicator = not shown → The last page is shown with the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD'; the indicator becomes shown
- CCRM-BR-031: key pressed = PF8; page = last page; last page indicator = shown → The same page is shown with 'NO MORE PAGES TO DISPLAY'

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


## Design notes

- CCRM-BR-024: Going back is a reverse keyset query (card number less than the current page's first card, filters applied, descending, limit 7), shown in ascending order; the smallest card number returned becomes the new page's first-card anchor.
- CCRM-BR-025: After going back, the paging state must record that a next page exists and set its start anchor to the first card of the page just left, so Next returns to it.
- CCRM-BR-029: Keep a 'last page already shown' flag in the list's view state; clear it on any action other than Next, so the 'NO MORE PAGES TO DISPLAY' message appears only on a repeated Next at the end.

## Open questions

- SME-097: On the card list screen, PF3 goes back to the main menu only when the session started from the card list function. Otherwise it restarts the list at the first page. Should the new system keep this difference? (Product owner) On CCRM-BR-021, CCRM-BR-023, CCRM-BR-025, CCRM-BR-019, CCRM-BR-022, CCRM-BR-026, CCRM-BR-029, CCRM-BR-031.
- SME-098: The card list has two end-of-data messages: 'NO MORE RECORDS (CARDDAT) TO SHOW' and 'NO MORE RECORDS TO SHOW'. Should the new system use one message, without the internal file name? (Product owner) On CCRM-BR-021, CCRM-BR-023, CCRM-BR-025, CCRM-BR-019, CCRM-BR-022, CCRM-BR-026, CCRM-BR-029, CCRM-BR-031.
- SME-099: While paging through the card list, what should the user see when a read fails, for example when the first backward read fails? (Application team) On CCRM-BR-021, CCRM-BR-023, CCRM-BR-025, CCRM-BR-019, CCRM-BR-022, CCRM-BR-026, CCRM-BR-029, CCRM-BR-031.
- SME-100: When a user selects a card in the list with 'S' (view) or 'U' (update), what data must be passed to the view or update screen, and under what conditions does the transfer happen? (Application team) On CCRM-BR-021, CCRM-BR-023, CCRM-BR-025, CCRM-BR-019, CCRM-BR-022, CCRM-BR-026, CCRM-BR-029, CCRM-BR-031.
- SME-104: When paging back through the card list and there are fewer than 7 earlier matching cards, what should the screen do: show a partial page, start again from the beginning, or show an error? Today it reports a file error. (Card operations business owner) On CCRM-BR-025.
- SME-105: At the end of the card list, should the 'NO MORE PAGES' message appear only when the user presses PF8 a second time in a row, as it does today? (Card operations business owner) On CCRM-BR-031.
- DEF-012: Is this intended? The card read ahead after the seventh row is not checked against the filters, so with a filter active the list can say a next page exists when no further card matches; PF8 then shows an empty page with a higher page number and 'NO MORE RECORDS TO SHOW'. (Subject-matter expert) On CCRM-BR-021.
- DEF-013: Is this intended? Reaching the start of the card file before seven matching cards are found is handled as a file error: the read stops, the list shows 'File Error: READ on CARDDAT returned RESP ...', the top rows stay empty and the first-card key is not updated. This can happen with a filter, for example after an empty page reached through the unfiltered look-ahead. (Subject-matter expert) On CCRM-BR-023, CCRM-BR-025.
- DEF-076: Is this intended? The page number holds a single digit, so PF8 from page 9 rolls it to 0. The forward read then resets it to 1, so the tenth page is shown as page 1, and PF7 from there re-reads that page instead of going back. (Subject-matter expert) On CCRM-BR-019, CCRM-BR-022, CCRM-BR-026, CCRM-BR-028.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).
