# Requirements: Page through an account's pending authorizations (CAPAM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Shows an account's pending authorizations five at a time, newest first, with Next and Previous controls, so a customer service operator can find a specific authorization. Each row shows the transaction id, date, time, type, approval status ('A' or 'D'), match status and amount. Paging must never skip or repeat an authorization, and it must say when the operator is already at the first or last page.

**User story:** As a customer service operator, I want to see the account's pending authorizations five at a time and page forward and back, so that I can find a specific authorization.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C11-N-01**: The system shall list an account's pending authorizations in order, five per page, and know whether a further page exists. (restates CAPAM-REQ-F-085, CAPAM-REQ-F-086, CAPAM-REQ-F-090, CAPAM-REQ-F-095, CAPAM-REQ-F-097)
- **CAPAM-C11-N-02**: The system shall show for each listed authorization its transaction id, date as MM/DD/YY, time as HH:MM:SS, authorization type, approval status ('A' for response code '00', 'D' otherwise), match status and approved amount with two decimals and a leading minus when negative, and let the operator select it. (restates CAPAM-REQ-F-087, CAPAM-REQ-F-088, CAPAM-REQ-F-089)
- **CAPAM-C11-N-03**: The system shall show the next five authorizations when a further page exists, and 'You are already at the bottom of the page...' when it does not. (restates CAPAM-REQ-F-092, CAPAM-REQ-F-093)
- **CAPAM-C11-N-04**: The system shall show the previous page's five authorizations when the operator is past the first page, and 'You are already at the top of the page...', leaving the list unchanged, when on the first page. (restates CAPAM-REQ-F-094, CAPAM-REQ-F-096)
- **CAPAM-C11-N-05**: The system shall stop filling the list and show ' System error while reading AUTH Details: Code:' or ' System error while repos. AUTH Details: Code:' with the code when the authorizations cannot be read. (restates CAPAM-REQ-F-091, CAPAM-REQ-F-098)

## Requirements

### Requirement 1: CAPAM-REQ-F-085 (legacy interaction)

**Business need (CAPAM-C11-N-01):** The system shall list an account's pending authorizations in order, five per page, and know whether a further page exists.

**As built today:** While no error is flagged, the system shall fill up to five rows with the account's pending authorizations in order, remember the first key of each page by page number for paging back and the last key shown for paging forward, and add 1 to the page number when the first row is filled.

#### Acceptance criteria

1. While no error is flagged, the system shall fill up to five rows with the account's pending authorizations in order, remember the first key of each page by page number for paging back and the last key shown for paging forward, and add 1 to the page number when the first row is filled. (rules CAPAM-BR-089)
2. GIVEN an account with 7 pending authorizations and the list on page 0 WHEN the first page is filled THEN the first 5 authorizations are shown in order, the page number becomes 1, the first authorization's key is saved as page 1's first key, and the 5th authorization's key is saved as the last key shown (CAPAM-C11-AC-10; CAPAM-BR-089)

### Requirement 2: CAPAM-REQ-F-086 (business rule)

**Business need (CAPAM-C11-N-01):** The system shall list an account's pending authorizations in order, five per page, and know whether a further page exists.

**As built today:** When five rows have been filled, the system shall read one more authorization ahead and set the next-page indicator to 'Y' if one exists, otherwise 'N', leaving it 'N' for a page with fewer than five rows.

#### Acceptance criteria

1. When five rows have been filled, the system shall read one more authorization ahead and set the next-page indicator to 'Y' if one exists, otherwise 'N', leaving it 'N' for a page with fewer than five rows. (rules CAPAM-BR-090)
2. GIVEN Pending authorizations: 7 WHEN the pending authorization list processes these inputs THEN Next-page indicator 'Y' (CAPAM-C11-AC-01; CAPAM-BR-090)
3. GIVEN Pending authorizations: 5 WHEN the pending authorization list processes these inputs THEN Next-page indicator 'N' (CAPAM-C11-AC-02; CAPAM-BR-090)

### Requirement 3: CAPAM-REQ-F-087 (formatting)

**Business need (CAPAM-C11-N-02):** The system shall show for each listed authorization its transaction id, date as MM/DD/YY, time as HH:MM:SS, authorization type, approval status ('A' for response code '00', 'D' otherwise), match status and approved amount with two decimals and a leading minus when negative, and let the operator select it.

**As built today:** When a pending authorization fills one of the five rows of the list, the system shall show its transaction id, date, time, authorization type, approval status, match status and amount, remember its key for that row, and open that row's selection field for input.

#### Acceptance criteria

1. When a pending authorization fills one of the five rows of the list, the system shall show its transaction id, date, time, authorization type, approval status, match status and amount, remember its key for that row, and open that row's selection field for input. (rules CAPAM-BR-091)
2. GIVEN authorizations read for the page: 3 WHEN the Authorization Summary screen processes these inputs THEN Rows 1 to 3 are filled and selectable; rows 4 and 5 stay blank and protected. (CAPAM-C11-AC-03; CAPAM-BR-091)

### Requirement 4: CAPAM-REQ-F-088 (formatting)

**Business need (CAPAM-C11-N-02):** The system shall show for each listed authorization its transaction id, date as MM/DD/YY, time as HH:MM:SS, authorization type, approval status ('A' for response code '00', 'D' otherwise), match status and approved amount with two decimals and a leading minus when negative, and let the operator select it.

**As built today:** When a pending authorization is shown as a row of the list, the system shall show its approved amount with a leading minus sign for negatives and two decimals, its original time as HH:MM:SS and its original date (stored as YYMMDD) as MM/DD/YY.

#### Acceptance criteria

1. When a pending authorization is shown as a row of the list, the system shall show its approved amount with a leading minus sign for negatives and two decimals, its original time as HH:MM:SS and its original date (stored as YYMMDD) as MM/DD/YY. (rules CAPAM-BR-092)
2. GIVEN a pending authorization with approved amount -45.5, original time 093015 and original date stored as 261204 WHEN it is shown as a row of the list THEN the row shows amount '-45.50', time '09:30:15' and date '12/04/26' (CAPAM-C11-AC-11; CAPAM-BR-092)

### Requirement 5: CAPAM-REQ-F-089 (business rule)

**Business need (CAPAM-C11-N-02):** The system shall show for each listed authorization its transaction id, date as MM/DD/YY, time as HH:MM:SS, authorization type, approval status ('A' for response code '00', 'D' otherwise), match status and approved amount with two decimals and a leading minus when negative, and let the operator select it.

**As built today:** When a listed pending authorization's response code is '00', the system shall show its approval status as 'A', and 'D' for any other response code.

#### Acceptance criteria

1. When a listed pending authorization's response code is '00', the system shall show its approval status as 'A', and 'D' for any other response code. (rules CAPAM-BR-093)
2. GIVEN response code: '00' WHEN the Authorization Summary screen processes these inputs THEN Approval status shows 'A'. (CAPAM-C11-AC-04; CAPAM-BR-093)
3. GIVEN response code: '05' WHEN the Authorization Summary screen processes these inputs THEN Approval status shows 'D'. (CAPAM-C11-AC-05; CAPAM-BR-093)

### Requirement 6: CAPAM-REQ-F-090 (design note)

**Business need (CAPAM-C11-N-01):** The system shall list an account's pending authorizations in order, five per page, and know whether a further page exists.

**As built today:** When the next pending authorization of the account is read (to fill a list row or to check whether a further page exists), the system shall treat a successful read as more authorizations remaining, and 'segment not found' or 'end of database' as the end of the list.

#### Acceptance criteria

1. When the next pending authorization of the account is read (to fill a list row or to check whether a further page exists), the system shall treat a successful read as more authorizations remaining, and 'segment not found' or 'end of database' as the end of the list. (rules CAPAM-BR-094)
2. GIVEN read status: 'GE' WHEN the Authorization Summary screen processes these inputs THEN The list ends; no further rows are filled. (CAPAM-C11-AC-06; CAPAM-BR-094)
3. GIVEN read status: spaces WHEN the Authorization Summary screen processes these inputs THEN The authorization is shown in the next row. (CAPAM-C11-AC-07; CAPAM-BR-094)

### Requirement 7: CAPAM-REQ-F-091 (error handling)

**Business need (CAPAM-C11-N-05):** The system shall stop filling the list and show ' System error while reading AUTH Details: Code:' or ' System error while repos. AUTH Details: Code:' with the code when the authorizations cannot be read.

**As built today:** If reading the next pending authorization returns any other status, then the system shall stop filling the list and show ' System error while reading AUTH Details: Code:' followed by the status code, with the cursor on the account number.

#### Acceptance criteria

1. If reading the next pending authorization returns any other status, then the system shall stop filling the list and show ' System error while reading AUTH Details: Code:' followed by the status code, with the cursor on the account number. (rules CAPAM-BR-095)
2. GIVEN reading the next pending authorization returns a status other than success, 'segment not found' or 'end of database', e.g. 'AI' WHEN the list is being filled THEN filling stops, ' System error while reading AUTH Details: Code:AI' is shown and the cursor is on the account number (CAPAM-C11-AC-12; CAPAM-BR-095)

### Requirement 8: CAPAM-REQ-F-092 (legacy interaction)

**Business need (CAPAM-C11-N-03):** The system shall show the next five authorizations when a further page exists, and 'You are already at the bottom of the page...' when it does not.

**As built today:** When the operator presses PF8 and a next page exists, the system shall reposition after the last shown authorization when one is held, clear the rows, and show the next page of up to five authorizations without a full screen clear.

#### Acceptance criteria

1. When the operator presses PF8 and a next page exists, the system shall reposition after the last shown authorization when one is held, clear the rows, and show the next page of up to five authorizations without a full screen clear. (rules CAPAM-BR-096, CAPAM-BR-097)
2. GIVEN page 1 shows authorizations 1 to 5 of 7 and a next page exists WHEN the operator selects Next THEN the rows are cleared and authorizations 6 and 7, the ones after the last one shown, are listed, with the account header kept on screen (CAPAM-C11-AC-13; CAPAM-BR-096, CAPAM-BR-097)

### Requirement 9: CAPAM-REQ-F-093 (legacy interaction)

**Business need (CAPAM-C11-N-03):** The system shall show the next five authorizations when a further page exists, and 'You are already at the bottom of the page...' when it does not.

**As built today:** If the operator presses PF8 and the last list shown found no further pending authorization after it, then the system shall show 'You are already at the bottom of the page...' without erasing the screen.

#### Acceptance criteria

1. If the operator presses PF8 and the last list shown found no further pending authorization after it, then the system shall show 'You are already at the bottom of the page...' without erasing the screen. (rules CAPAM-BR-098)
2. GIVEN the list shown found no further pending authorization after its last row WHEN the operator selects Next THEN 'You are already at the bottom of the page...' is shown and the list and header stay on screen (CAPAM-C11-AC-14; CAPAM-BR-098)

### Requirement 10: CAPAM-REQ-F-094 (legacy interaction)

**Business need (CAPAM-C11-N-04):** The system shall show the previous page's five authorizations when the operator is past the first page, and 'You are already at the top of the page...', leaving the list unchanged, when on the first page.

**As built today:** When the operator presses PF7 and the page number is greater than 1, the system shall step the page number back by one, reposition at that page's saved first authorization key, clear the rows and refill them with up to five authorizations without erasing the whole screen.

#### Acceptance criteria

1. When the operator presses PF7 and the page number is greater than 1, the system shall step the page number back by one, reposition at that page's saved first authorization key, clear the rows and refill them with up to five authorizations without erasing the whole screen. (rules CAPAM-BR-099, CAPAM-BR-100)
2. GIVEN the list is on page 2, and page 1 started with authorization 1 WHEN the operator selects Previous THEN the page number becomes 1 and the rows are refilled with up to five authorizations starting from authorization 1, with the account header kept on screen (CAPAM-C11-AC-15; CAPAM-BR-099, CAPAM-BR-100)

### Requirement 11: CAPAM-REQ-F-095 (design note)

**Business need (CAPAM-C11-N-01):** The system shall list an account's pending authorizations in order, five per page, and know whether a further page exists.

**As built today:** When the list is refilled after PF7, the system shall take its first row from the authorization at the saved first key of the target page, and the following rows in order after it.

#### Acceptance criteria

1. When the list is refilled after PF7, the system shall take its first row from the authorization at the saved first key of the target page, and the following rows in order after it. (rules CAPAM-BR-101)
2. GIVEN Key: PF7; Saved first key of page 1: key of authorization 1 WHEN the pending authorization list processes these inputs THEN Row 1 shows authorization 1, rows 2-5 the next four (CAPAM-C11-AC-08; CAPAM-BR-101) *Legacy interaction: PF7. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: CAPAM-REQ-F-096 (legacy interaction)

**Business need (CAPAM-C11-N-04):** The system shall show the previous page's five authorizations when the operator is past the first page, and 'You are already at the top of the page...', leaving the list unchanged, when on the first page.

**As built today:** If the operator presses PF7 and the page number is 1 or less, then the system shall stay on the current page, leave the list on screen unchanged and show 'You are already at the top of the page...'.

#### Acceptance criteria

1. If the operator presses PF7 and the page number is 1 or less, then the system shall stay on the current page, leave the list on screen unchanged and show 'You are already at the top of the page...'. (rules CAPAM-BR-102, CAPAM-BR-103)
2. GIVEN the list is on page 1 WHEN the operator selects Previous THEN the list stays on page 1 unchanged and 'You are already at the top of the page...' is shown (CAPAM-C11-AC-16; CAPAM-BR-102, CAPAM-BR-103)

### Requirement 13: CAPAM-REQ-F-097 (design note)

**Business need (CAPAM-C11-N-01):** The system shall list an account's pending authorizations in order, five per page, and know whether a further page exists.

**As built today:** When paging needs to start from a saved authorization key, the system shall read the account's pending authorization with that key, marking more authorizations remaining when found and the end of the list when not found or the database is exhausted.

#### Acceptance criteria

1. When paging needs to start from a saved authorization key, the system shall read the account's pending authorization with that key, marking more authorizations remaining when found and the end of the list when not found or the database is exhausted. (rules CAPAM-BR-104)
2. GIVEN Saved key: key of authorization 6; Authorization on file: yes WHEN the pending authorization lookup processes these inputs THEN Positioned at authorization 6; list continues (CAPAM-C11-AC-09; CAPAM-BR-104)

### Requirement 14: CAPAM-REQ-F-098 (error handling)

**Business need (CAPAM-C11-N-05):** The system shall stop filling the list and show ' System error while reading AUTH Details: Code:' or ' System error while repos. AUTH Details: Code:' with the code when the authorizations cannot be read.

**As built today:** If the repositioning read returns any other status, then the system shall flag an error and show ' System error while repos. AUTH Details: Code:' followed by the status code.

#### Acceptance criteria

1. If the repositioning read returns any other status, then the system shall flag an error and show ' System error while repos. AUTH Details: Code:' followed by the status code. (rules CAPAM-BR-105)
2. GIVEN reading the pending authorization at a saved key returns a status other than found, not found or end of database, e.g. 'AI' WHEN the list is repositioned to page from that key THEN an error is flagged and ' System error while repos. AUTH Details: Code:AI' is shown (CAPAM-C11-AC-17; CAPAM-BR-105)
