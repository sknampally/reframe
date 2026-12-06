# Page through an account's pending authorizations (CAPAM-C11)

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

## Screens and components

### Pending authorizations (S-PENDING-AUTHS)

Look up an account and see together its customer, limits, balances, approved/declined totals and its pending authorizations in a paged table; open one with a row action.

Prototype: `ui-reference/index.html#/S-PENDING-AUTHS`. Replaces the legacy screens COPAU0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Pending authorizations | table | Transaction ID, Date, Time, Type, Approval (Approved/Declined in words and colour), Status, Amount; paged with Previous / Next and page indicator | Previous on the first page is disabled with 'You are already at the top of the page...'; Next on the last page is disabled with 'You are already at the bottom of the page...'. |  | CAPAM-REQ-F-085, CAPAM-REQ-F-087, CAPAM-REQ-F-089, CAPAM-REQ-F-092, CAPAM-REQ-F-093, CAPAM-REQ-F-094, CAPAM-REQ-F-096 |

Also in its journeys, with nothing of this capability: Authorization details (S-AUTH-DETAIL).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CAPAM-BR-089 Fill one page of five authorizations: a paging key.
- CAPAM-BR-096 Page forward through authorizations: a paging key.
- CAPAM-BR-097 Warn already at last page: a paging key.
- CAPAM-BR-098 Warn already at last page: a paging key.
- CAPAM-BR-099 Page backward through authorizations: a paging key.
- CAPAM-BR-100 Warn already at first page: a paging key.
- CAPAM-BR-102 Page backward through authorizations: a paging key.
- CAPAM-BR-103 Warn already at first page: a paging key.

## Data models

#### CVACT01Y

File record of COPAUS0C. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

#### CVACT03Y

File record of COPAUS0C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COPAUS0C. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |

- CIPAUDTY (working storage of COPAUS0C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS0C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS0C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS0C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS0C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS0C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS0C): see data-contracts.md.
- CVACT02Y (working storage of COPAUS0C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-089 | Fill one page of five authorizations | legacy interaction | WHILE no error is flagged, THE pending authorization list SHALL fill up to five rows with the account's pending authorizations in order, remember the first key of each page by page number for paging back and the last key shown for paging forward, and add 1 to the page number when the first row is filled. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-357, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-454, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:608-662, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-808 |
| CAPAM-BR-090 | Fill one page of five authorizations | business rule | WHEN five rows have been filled, THE pending authorization list SHALL read one more authorization ahead and set the next-page indicator to 'Y' if one exists, otherwise 'N'; a page with fewer than five rows leaves the indicator 'N'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-357, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-454, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:608-662, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-808 |
| CAPAM-BR-091 | Format authorization row values | formatting | WHEN a pending authorization fills one of the five rows of the list, THE Authorization Summary screen SHALL show its transaction id, date, time, authorization type, approval status, match status and amount, remember its key for that row, and open that row's selection field for input. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:522-547, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:548-605, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:56-61, app/cpy/CSDAT01Y.cpy:30-35 |
| CAPAM-BR-092 | Format authorization row values | formatting | WHEN a pending authorization is shown as a row of the pending authorization list, THE Authorization Summary screen SHALL show its approved amount with a leading minus sign for negatives and two decimals, its original time as HH:MM:SS and its original date (stored as YYMMDD) as MM/DD/YY. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:522-547, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:548-605, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:56-61, app/cpy/CSDAT01Y.cpy:30-35 |
| CAPAM-BR-093 | Format authorization row values | business rule | WHEN a pending authorization's response code is '00', THE Authorization Summary screen SHALL show its approval status as 'A'; for any other response code it SHALL show 'D'. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:522-547, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:548-605, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:56-61, app/cpy/CSDAT01Y.cpy:30-35 |
| CAPAM-BR-094 | Read next pending authorization | design note | WHEN the next pending authorization of the account is read (to fill a list row or to check whether a further page exists), THE Authorization Summary screen SHALL treat a successful read as more authorizations remaining, and 'segment not found' or 'end of database' as the end of the list (pending authorization detail segment PAUTDTL1). | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:458-485, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:77-83, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:425-451 |
| CAPAM-BR-095 | Read next pending authorization | error handling | WHEN reading the next pending authorization returns any other status, THE Authorization Summary screen SHALL stop filling the list and show ' System error while reading AUTH Details: Code:' followed by the status code, with the cursor on the account number. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:458-485, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:77-83, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:425-451 |
| CAPAM-BR-096 | Page forward through authorizations | legacy interaction | WHEN the operator presses PF8 and a next page exists (`CDEMO-CPVS-NEXT-PAGE-FLG` = `'Y'`), THE Authorization List Paging SHALL reposition after the last shown authorization when one is held, clear the rows, and fill the next page without a full screen clear | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:388,391-394,396-398,400,402,404-405,407, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:388-412 |
| CAPAM-BR-097 | Warn already at last page | legacy interaction | WHEN the operator presses PF8 and a further pending authorization exists after the last one shown, THE Authorization Summary screen SHALL show the next page of up to five authorizations starting after the last one shown. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:388-412, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:444-451, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:123-125 |
| CAPAM-BR-098 | Warn already at last page | legacy interaction | WHEN the operator presses PF8 and the last list shown found no further pending authorization after it, THE Authorization Summary screen SHALL show 'You are already at the bottom of the page...' without erasing the screen. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:388-412, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:444-451, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:123-125 |
| CAPAM-BR-099 | Page backward through authorizations | legacy interaction | WHEN the operator presses PF7 and the page number is greater than 1, THE pending authorization list SHALL step the page number back by one, reposition at that page's saved first authorization key, clear the rows and refill them without erasing the whole screen. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:362-385, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:424-441 |
| CAPAM-BR-100 | Warn already at first page | legacy interaction | WHEN the operator presses PF7 and the page counter is above 1, THE Authorization Summary screen SHALL show up to five authorizations starting from the first authorization of the previous page. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:362-385, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:425-441, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:345-347 |
| CAPAM-BR-101 | Fill one page of five authorizations | design note | WHEN the list is refilled after PF7, THE pending authorization list SHALL take its first row from the authorization at the saved first key of the target page, and the following rows in order after it. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-357, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-454, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:608-662, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-808 |
| CAPAM-BR-102 | Page backward through authorizations | legacy interaction | WHEN the operator presses PF7 and the page number is 1 or less, THE pending authorization list SHALL stay on the current page and show 'You are already at the top of the page...'. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:362-385, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:424-441 |
| CAPAM-BR-103 | Warn already at first page | legacy interaction | WHEN the operator presses PF7 and the page counter is 1 or less, THE Authorization Summary screen SHALL show 'You are already at the top of the page...' and leave the list on screen unchanged (no erase). | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:362-385, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:425-441, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:345-347 |
| CAPAM-BR-104 | Reposition at saved authorization key | design note | WHEN paging needs to start from a saved authorization key, THE pending authorization lookup SHALL read the account's pending authorization with that key (PAUTDTL1); it marks more authorizations remaining when found, and the end of the list when not found or the database is exhausted. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:488-519 |
| CAPAM-BR-105 | Reposition at saved authorization key | error handling | WHEN that repositioning read returns any other status, THE pending authorization lookup SHALL flag an error and show ' System error while repos. AUTH Details: Code:' followed by the IMS status code. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:488-519 |

### Worked examples

- CAPAM-BR-089: Pending authorizations = 7; Action = Enter account → Rows 1-5 show authorizations 1-5; page number 1
- CAPAM-BR-090: Pending authorizations = 7 → Next-page indicator 'Y'
- CAPAM-BR-090: Pending authorizations = 5 → Next-page indicator 'N'
- CAPAM-BR-091: authorizations read for the page = 3 → Rows 1 to 3 are filled and selectable; rows 4 and 5 stay blank and protected.
- CAPAM-BR-093: response code = '00' → Approval status shows 'A'.
- CAPAM-BR-093: response code = '05' → Approval status shows 'D'.
- CAPAM-BR-094: read status = 'GE' → The list ends; no further rows are filled.
- CAPAM-BR-094: read status = spaces → The authorization is shown in the next row.
- CAPAM-BR-096: key pressed = PF8; CDEMO-CPVS-NEXT-PAGE-FLG = 'Y'; CDEMO-CPVS-PAUKEY-LAST = key of the 5th authorization shown → The list repositions after that authorization, the five rows are cleared and the next five authorizations are shown without erasing the whole screen
- CAPAM-BR-096: key pressed = PF8; CDEMO-CPVS-NEXT-PAGE-FLG = 'N' → The rows stay as they are and the message 'You are already at the bottom of the page...' is shown
- CAPAM-BR-096: key pressed = PF8; CDEMO-CPVS-NEXT-PAGE-FLG = 'Y'; CDEMO-CPVS-PAUKEY-LAST = spaces → No repositioning is done; the rows are cleared and filled from the current read position
- CAPAM-BR-097: authorizations on account = 8; page shown = first (1-5); key pressed = PF8 → Authorizations 6 to 8 are shown.
- CAPAM-BR-098: authorizations on account = 4; key pressed = PF8 → Screen shows 'You are already at the bottom of the page...'.
- CAPAM-BR-099: Key = PF7; Page number = 2 → Page 1 authorizations shown
- CAPAM-BR-100: page shown = second (6-10); key pressed = PF7 → Authorizations 1 to 5 are shown.
- CAPAM-BR-101: Key = PF7; Saved first key of page 1 = key of authorization 1 → Row 1 shows authorization 1, rows 2-5 the next four
- CAPAM-BR-102: Key = PF7; Page number = 1 → Message 'You are already at the top of the page...'
- CAPAM-BR-103: page shown = first page, just after Enter; key pressed = PF7 → Screen shows 'You are already at the top of the page...' and the same list.
- CAPAM-BR-104: Saved key = key of authorization 6; Authorization on file = yes → Positioned at authorization 6; list continues

## Decision tables

#### Paging keys on the pending authorization list

| Key pressed | Page number | Further authorization after last shown | List shown | Rule |
|---|---|---|---|---|
| PF8 | - | Yes | Next page of up to five authorizations after the last one shown | CAPAM-BR-096 |
| PF8 | - | Yes | Next page of up to five authorizations after the last one shown | CAPAM-BR-097 |
| PF8 | - | No | 'You are already at the bottom of the page...', screen not erased | CAPAM-BR-098 |
| PF7 | Greater than 1 | - | Previous page from its saved first key | CAPAM-BR-099 |
| PF7 | Greater than 1 | - | Up to five authorizations from the first of the previous page | CAPAM-BR-100 |
| PF7 | 1 or less | - | 'You are already at the top of the page...', list unchanged | CAPAM-BR-102 |
| PF7 | 1 or less | - | 'You are already at the top of the page...', list unchanged | CAPAM-BR-103 |


## Design notes

- CAPAM-BR-094: A keyset-paginated query of the account's authorization details in key order (newest first). It fetches page size plus one to know whether a next page exists, and treats no rows as the end of the list, not an error.
- CAPAM-BR-101: Going back re-queries from the saved first key of the target page (inclusive), so keep the first key of each page in the screen's paging state.
- CAPAM-BR-104: Start a page from a saved authorization key with a keyed range query, at or after the key for Previous and after it for Next, scoped to the account.

## Open questions

- SME-143: On the pending-authorization list screen, where should PF3 take the user, and what information should be passed along? (Business analyst) On CAPAM-BR-096, CAPAM-BR-102, CAPAM-BR-105, CAPAM-BR-093, CAPAM-BR-095, CAPAM-BR-098, CAPAM-BR-103, CAPAM-BR-101.
- SME-144: When the user selects an authorization with 'S' on the pending-authorization list, which function should open, and what should it display? (Business analyst) On CAPAM-BR-096, CAPAM-BR-102, CAPAM-BR-105, CAPAM-BR-093, CAPAM-BR-095, CAPAM-BR-098, CAPAM-BR-103, CAPAM-BR-101.
- SME-145: On the pending-authorization list, when the account cannot be found in the card cross-reference, account or customer file, should the screen still list the pending authorizations, or stop with the not-found message? (Fraud operations lead) On CAPAM-BR-096, CAPAM-BR-102, CAPAM-BR-105, CAPAM-BR-093, CAPAM-BR-095, CAPAM-BR-098, CAPAM-BR-103, CAPAM-BR-101.
- SME-146: On the pending-authorization list, after a full page is shown the system reads one record ahead. How should that read decide whether a 'next page' is available? (Technical lead) On CAPAM-BR-096, CAPAM-BR-102, CAPAM-BR-105, CAPAM-BR-093, CAPAM-BR-095, CAPAM-BR-098, CAPAM-BR-103, CAPAM-BR-101.
- SME-147: Before reading the authorization summary, the list screen checks it can access the authorization database. What should happen if that check fails? (Technical lead) On CAPAM-BR-096, CAPAM-BR-102, CAPAM-BR-105, CAPAM-BR-093, CAPAM-BR-095, CAPAM-BR-098, CAPAM-BR-103, CAPAM-BR-101.
- SME-148: When the user presses PF8 (next page) on the pending-authorization list with no saved position but the 'more pages' flag still set, should the screen show the first page again or an error? (Fraud operations lead) On CAPAM-BR-096.
- DEF-085: Is this intended? When an account is not found in the card cross-reference, account or customer file, the 'not found' message is sent but no error flag is set, so processing continues with stale keys and the screen can be sent more than once in one interaction. (Subject-matter expert) On CAPAM-BR-090, CAPAM-BR-101.
- DEF-116: Is this intended? After PF7 decrements the page number, the refill adds 1 again when it fills the first row and overwrites that page's saved key with the previous page's first key, so the page number never goes down: from page 3, PF7 shows page 2 and repeated PF7 keeps showing page 2; from page 2, PF7 shows page 1 but the 'already at the top' message never appears. (Subject-matter expert) On CAPAM-BR-102.
- DEF-120: Is this intended? The next-page flag is carried in the commarea and is only reset when a full page of five is followed by a look-ahead read; when a new account with fewer than five authorizations is entered after a page that had more, the flag stays 'Y', so PF8 shows an empty list instead of the bottom-of-page message. (Subject-matter expert) On CAPAM-BR-098.
- DEF-121: Is this intended? Paging back decrements the page counter, but redisplaying the page increments it again and overwrites that page's saved start key, so after one PF7 the counter stays at 2 while the first page is shown; further PF7 presses redisplay the first page instead of giving the top-of-page message. (Subject-matter expert) On CAPAM-BR-103.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (17 in all).
