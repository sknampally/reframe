# Requirements: Page through the credit card list (CCRM-C02)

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
