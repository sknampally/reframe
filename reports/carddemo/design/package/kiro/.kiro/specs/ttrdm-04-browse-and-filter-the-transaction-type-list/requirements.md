# Requirements: Browse and filter the transaction type list (TTRDM-C04)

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
