# Browse and filter the credit card list (CCRM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk high

## Introduction

Lets staff list credit cards, optionally narrowed by an 11-digit account number and/or a 16-digit card number, seven cards to a page in card-number order, so they can find a card to view or update. Every staff user sees every matching card. It must never show cards that fail an entered filter, and must never refresh the list on a filter it has rejected.

**User story:** As a staff user, I want to list credit cards filtered by account number and/or card number, so that I can find the card I need to view or update.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C01-N-01**: The system shall list the cards that match the entered account and/or card number, in card-number order, up to 7 per page, showing each card's number, account number and active status. (restates CCRM-REQ-F-001, CCRM-REQ-F-002)
- **CCRM-C01-N-02**: The system shall show every card that matches the entered filters to any staff user, whatever their user type, without limiting the list to accounts linked to that user, and shall treat a user with no session details as a regular user (type 'U'). (restates CCRM-REQ-F-003, CCRM-REQ-F-004)
- **CCRM-C01-N-03**: The system shall treat an account or card number filter left blank or entered as all zeros as not supplied, applying no restriction for it. (restates CCRM-REQ-F-005, CCRM-REQ-F-008)
- **CCRM-C01-N-04**: The system shall accept an account filter only as an 11-digit number and otherwise reject it, highlighting the filter, with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. (restates CCRM-REQ-F-006, CCRM-REQ-F-007)
- **CCRM-C01-N-05**: The system shall accept a card number filter only as a 16-digit number and otherwise reject it, highlighting the filter, with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless the account filter message is already shown. (restates CCRM-REQ-F-009, CCRM-REQ-F-010)
- **CCRM-C01-N-06**: The system shall, when a filter is rejected, keep the list as it was and show only that filter's message, with no paging message and no action hint, refreshing the list only when both filters are valid. (restates CCRM-REQ-F-011, CCRM-REQ-F-012)
- **CCRM-C01-N-07**: The system shall, when the user submits the list without paging, exiting or selecting a card, show the current page again from its first matching card with the filters applied, and number the first page shown as page 1. (restates CCRM-REQ-F-013, CCRM-REQ-F-014)
- **CCRM-C01-N-08**: The system shall show 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' when no card matches the filters, and otherwise the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' when no error or paging message applies. (restates CCRM-REQ-F-015, CCRM-REQ-F-016)
- **CCRM-C01-N-09**: The system shall show the current page number on the card list. (restates CCRM-REQ-F-017)

## Requirements

### Requirement 1: CCRM-REQ-F-001 (business rule)

**Business need (CCRM-C01-N-01):** The system shall list the cards that match the entered account and/or card number, in card-number order, up to 7 per page, showing each card's number, account number and active status.

**As built today:** When a page of the card list is built, the system shall read cards forward in card-number order from the page's start card, keep only cards matching the entered account and/or card number filters, and place up to 7 of them in rows showing card number, account number and active status.

#### Acceptance criteria

1. When a page of the card list is built, the system shall read cards forward in card-number order from the page's start card, keep only cards matching the entered account and/or card number filters, and place up to 7 of them in rows showing card number, account number and active status. (rules CCRM-BR-001)
2. GIVEN Account filter: blank; Card filter: blank; Cards on file: 10 WHEN the Card List processes these inputs THEN Cards 1 to 7 are shown on page 1 (CCRM-C01-AC-01; CCRM-BR-001)
3. GIVEN Account filter: 00000000011; Cards on file for that account: 2 of 10 WHEN the Card List processes these inputs THEN Only the 2 cards of account 00000000011 are shown (CCRM-C01-AC-02; CCRM-BR-001)

### Requirement 2: CCRM-REQ-F-002 (formatting)

**Business need (CCRM-C01-N-01):** The system shall list the cards that match the entered account and/or card number, in card-number order, up to 7 per page, showing each card's number, account number and active status.

**As built today:** When a card record is read during the browse, the system shall exclude the card when it does not match a valid account filter or a valid card number filter, and otherwise include it.

#### Acceptance criteria

1. When a card record is read during the browse, the system shall exclude the card when it does not match a valid account filter or a valid card number filter, and otherwise include it. (rules CCRM-BR-002)
2. GIVEN Account filter: 00000000001; Card number filter: blank; Card record account: 00000000002 WHEN the Card List Filtering processes these inputs THEN The card is left off the list (CCRM-C01-AC-03; CCRM-BR-002)
3. GIVEN Account filter: 00000000001; Card number filter: 4111111111111111; Card record: account 00000000001, card 4111111111111111 WHEN the Card List Filtering processes these inputs THEN The card is shown on the list (CCRM-C01-AC-04; CCRM-BR-002)
4. GIVEN Account filter: blank; Card number filter: blank WHEN the Card List Filtering processes these inputs THEN Every card read is shown, up to the page size (CCRM-C01-AC-05; CCRM-BR-002)

### Requirement 3: CCRM-REQ-F-003 (business rule)

**Business need (CCRM-C01-N-02):** The system shall show every card that matches the entered filters to any staff user, whatever their user type, without limiting the list to accounts linked to that user, and shall treat a user with no session details as a regular user (type 'U').

**As built today:** The system shall list every card in the card file that matches the account and card filters entered on the screen, whatever the signed-on user's type, without limiting it to any account linked to that user.

#### Acceptance criteria

1. The system shall list every card in the card file that matches the account and card filters entered on the screen, whatever the signed-on user's type, without limiting it to any account linked to that user. (rules CCRM-BR-003)
2. GIVEN signed-on user type: U (regular user); account filter: blank; card filter: blank WHEN the card list processes these inputs THEN Cards of all accounts in the card file are listed, 7 per page (CCRM-C01-AC-06; CCRM-BR-003)
3. GIVEN signed-on user type: U; account filter: 00000000005 WHEN the card list processes these inputs THEN Only cards of account 00000000005 are listed (CCRM-C01-AC-07; CCRM-BR-003)

### Requirement 4: CCRM-REQ-F-004 (business rule)

**Business need (CCRM-C01-N-02):** The system shall show every card that matches the entered filters to any staff user, whatever their user type, without limiting the list to accounts linked to that user, and shall treat a user with no session details as a regular user (type 'U').

**As built today:** If the card list is started with no session data (for example by entering transaction CCLI directly), then the system shall treat the user as a regular user (type 'U') and show the unrestricted list without checking who is signed on.

#### Acceptance criteria

1. If the card list is started with no session data (for example by entering transaction CCLI directly), then the system shall treat the user as a regular user (type 'U') and show the unrestricted list without checking who is signed on. (rules CCRM-BR-004)
2. GIVEN session data passed: none; transaction: CCLI WHEN the card list processes these inputs THEN User type is set to 'U' and all cards are listed (CCRM-C01-AC-08; CCRM-BR-004)

### Requirement 5: CCRM-REQ-F-005 (business rule)

**Business need (CCRM-C01-N-03):** The system shall treat an account or card number filter left blank or entered as all zeros as not supplied, applying no restriction for it.

**As built today:** When the user resubmits the card list screen with the account filter blank, spaces or all zeros, the system shall treat the account filter as not supplied and apply no account restriction (stored account set to zero).

#### Acceptance criteria

1. When the user resubmits the card list screen with the account filter blank, spaces or all zeros, the system shall treat the account filter as not supplied and apply no account restriction (stored account set to zero). (rules CCRM-BR-005)
2. GIVEN Account filter: (blank) WHEN the card list processes these inputs THEN No error; the list is not restricted by account. (CCRM-C01-AC-09; CCRM-BR-005)
3. GIVEN Account filter: 00000000000 WHEN the card list processes these inputs THEN Treated as not supplied; no error. (CCRM-C01-AC-10; CCRM-BR-005)

### Requirement 6: CCRM-REQ-F-006 (business rule)

**Business need (CCRM-C01-N-04):** The system shall accept an account filter only as an 11-digit number and otherwise reject it, highlighting the filter, with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.

**As built today:** If the account filter is supplied but is not entirely numeric (including fewer than 11 digits), then the system shall reject it with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', show the filter in red with the cursor on it, lock the row-selection fields and clear the stored account.

#### Acceptance criteria

1. If the account filter is supplied but is not entirely numeric (including fewer than 11 digits), then the system shall reject it with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', show the filter in red with the cursor on it, lock the row-selection fields and clear the stored account. (rules CCRM-BR-006)
2. GIVEN Account filter: 0000012345A WHEN the card list processes these inputs THEN Message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; filter red; row selections protected. (CCRM-C01-AC-11; CCRM-BR-006) *Legacy interaction: cursor, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account filter: 12345 WHEN the card list processes these inputs THEN Rejected with the same message, because the remaining positions are blank. (CCRM-C01-AC-12; CCRM-BR-006) *Legacy interaction: cursor, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: CCRM-REQ-F-007 (business rule)

**Business need (CCRM-C01-N-04):** The system shall accept an account filter only as an 11-digit number and otherwise reject it, highlighting the filter, with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.

**As built today:** When the account filter is an 11-digit number, the system shall accept it and keep that account as the session's account filter.

#### Acceptance criteria

1. When the account filter is an 11-digit number, the system shall accept it and keep that account as the session's account filter. (rules CCRM-BR-007)
2. GIVEN Account filter: 00000012345 WHEN the card list processes these inputs THEN Filter accepted; account 00000012345 is carried as the selected account. (CCRM-C01-AC-13; CCRM-BR-007)

### Requirement 8: CCRM-REQ-F-008 (business rule)

**Business need (CCRM-C01-N-03):** The system shall treat an account or card number filter left blank or entered as all zeros as not supplied, applying no restriction for it.

**As built today:** When the user resubmits the card list screen with the card number filter blank, spaces or all zeros, the system shall treat the card filter as not supplied and apply no card number restriction (stored card number set to zero).

#### Acceptance criteria

1. When the user resubmits the card list screen with the card number filter blank, spaces or all zeros, the system shall treat the card filter as not supplied and apply no card number restriction (stored card number set to zero). (rules CCRM-BR-008)
2. GIVEN Card filter: (blank) WHEN the card list processes these inputs THEN No error; the list is not restricted by card number. (CCRM-C01-AC-14; CCRM-BR-008)
3. GIVEN Card filter: 0000000000000000 WHEN the card list processes these inputs THEN Treated as not supplied; no error. (CCRM-C01-AC-15; CCRM-BR-008)

### Requirement 9: CCRM-REQ-F-009 (business rule)

**Business need (CCRM-C01-N-05):** The system shall accept a card number filter only as a 16-digit number and otherwise reject it, highlighting the filter, with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless the account filter message is already shown.

**As built today:** If the card number filter is supplied but is not entirely numeric (including fewer than 16 digits), then the system shall reject it, show the filter in red with the cursor on it, lock the row-selection fields, clear the stored card number and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an account filter message is already shown.

#### Acceptance criteria

1. If the card number filter is supplied but is not entirely numeric (including fewer than 16 digits), then the system shall reject it, show the filter in red with the cursor on it, lock the row-selection fields, clear the stored card number and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an account filter message is already shown. (rules CCRM-BR-009)
2. GIVEN Account filter: (blank); Card filter: 41111111111111X1 WHEN the card list processes these inputs THEN Message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'; card filter red; rows protected. (CCRM-C01-AC-16; CCRM-BR-009) *Legacy interaction: cursor, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account filter: 0000012345A; Card filter: 41111111111111X1 WHEN the card list processes these inputs THEN Both filters red, but only 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' is shown. (CCRM-C01-AC-17; CCRM-BR-009) *Legacy interaction: cursor, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: CCRM-REQ-F-010 (business rule)

**Business need (CCRM-C01-N-05):** The system shall accept a card number filter only as a 16-digit number and otherwise reject it, highlighting the filter, with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless the account filter message is already shown.

**As built today:** When the card number filter is a 16-digit number, the system shall accept it and keep that card number as the session's card filter.

#### Acceptance criteria

1. When the card number filter is a 16-digit number, the system shall accept it and keep that card number as the session's card filter. (rules CCRM-BR-010)
2. GIVEN Card filter: 4111111111111111 WHEN the card list processes these inputs THEN Filter accepted; card 4111111111111111 is carried as the selected card number. (CCRM-C01-AC-18; CCRM-BR-010)

### Requirement 11: CCRM-REQ-F-011 (legacy interaction)

**Business need (CCRM-C01-N-06):** The system shall, when a filter is rejected, keep the list as it was and show only that filter's message, with no paging message and no action hint, refreshing the list only when both filters are valid.

**As built today:** When input validation failed, the system shall reload the page forward only when neither filter is invalid, then redisplay the screen with the errors.

#### Acceptance criteria

1. When input validation failed, the system shall reload the page forward only when neither filter is invalid, then redisplay the screen with the errors. (rules CCRM-BR-011)
2. GIVEN The card list is shown and the user enters an account filter that fails validation WHEN The user submits the list THEN The card rows are not re-read; the screen is shown again with the filter's error (CCRM-C01-AC-27; CCRM-BR-011)
3. GIVEN Both filters are valid but the input failed validation for another reason (for example two rows marked for selection) WHEN The user submits the list THEN The page is re-read forward with the filters applied and the screen is shown again with the error (CCRM-C01-AC-28; CCRM-BR-011)

### Requirement 12: CCRM-REQ-F-012 (formatting)

**Business need (CCRM-C01-N-06):** The system shall, when a filter is rejected, keep the list as it was and show only that filter's message, with no paging message and no action hint, refreshing the list only when both filters are valid.

**As built today:** When the account or card filter failed validation, the system shall show only that filter's validation message, with no paging message and no action hint.

#### Acceptance criteria

1. When the account or card filter failed validation, the system shall show only that filter's validation message, with no paging message and no action hint. (rules CCRM-BR-012)
2. GIVEN account filter: 12AB; key pressed: Enter WHEN the card list processes these inputs THEN The screen shows 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' and no 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' hint (CCRM-C01-AC-19; CCRM-BR-012)

### Requirement 13: CCRM-REQ-F-013 (legacy interaction)

**Business need (CCRM-C01-N-07):** The system shall, when the user submits the list without paging, exiting or selecting a card, show the current page again from its first matching card with the filters applied, and number the first page shown as page 1.

**As built today:** When the screen input passed validation and the request is none of exit, page up, page down with a next page, or a row selected with S or U, the system shall re-read the list forward from the first card on the current page, apply the filters, and display it.

#### Acceptance criteria

1. When the screen input passed validation and the request is none of exit, page up, page down with a next page, or a row selected with S or U, the system shall re-read the list forward from the first card on the current page, apply the filters, and display it. (rules CCRM-BR-013)
2. GIVEN Page 2 of the card list is shown with valid filters and no row marked WHEN The user submits the list without choosing Next, Back or Exit THEN The list is read again from the first card of page 2 with the filters applied and page 2 is shown again (CCRM-C01-AC-29; CCRM-BR-013)

### Requirement 14: CCRM-REQ-F-014 (design note)

**Business need (CCRM-C01-N-07):** The system shall, when the user submits the list without paging, exiting or selecting a card, show the current page again from its first matching card with the filters applied, and number the first page shown as page 1.

**As built today:** When the first card that passes the filters is placed on the page, the system shall remember it as the page's first card, used to redisplay the page or page back from it, and set the page number to 1 if no page number has been set yet (page number 0).

#### Acceptance criteria

1. When the first card that passes the filters is placed on the page, the system shall remember it as the page's first card, used to redisplay the page or page back from it, and set the page number to 1 if no page number has been set yet (page number 0). (rules CCRM-BR-014, CCRM-BR-015)
2. GIVEN page number: 0 (fresh entry from the menu); first matching card: 4111111111110001 WHEN the card list processes these inputs THEN The page number becomes 1 and the screen shows page 1 (CCRM-C01-AC-20; CCRM-BR-014)
3. GIVEN page number: 3 WHEN the card list processes these inputs THEN The page number stays 3 (CCRM-C01-AC-21; CCRM-BR-014)
4. GIVEN First matching card: 4111111111111111 WHEN the Card List processes these inputs THEN 4111111111111111 is remembered as the first card of the page (CCRM-C01-AC-22; CCRM-BR-015)

### Requirement 15: CCRM-REQ-F-015 (formatting)

**Business need (CCRM-C01-N-08):** The system shall show 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' when no card matches the filters, and otherwise the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' when no error or paging message applies.

**As built today:** When the card file ends on page 1 before any card matches the filters, the system shall show 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.'

#### Acceptance criteria

1. When the card file ends on page 1 before any card matches the filters, the system shall show 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' (rules CCRM-BR-016)
2. GIVEN Card filter: 9999999999999999; Matching cards: none WHEN the Card List processes these inputs THEN Empty list with 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' (CCRM-C01-AC-23; CCRM-BR-016)

### Requirement 16: CCRM-REQ-F-016 (formatting)

**Business need (CCRM-C01-N-08):** The system shall show 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' when no card matches the filters, and otherwise the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' when no error or paging message applies.

**As built today:** When none of the filter-error or paging-limit cases applies, the system shall show the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', unless the search found no cards ('NO RECORDS FOUND FOR THIS SEARCH CONDITION.'), in which case no hint is shown.

#### Acceptance criteria

1. When none of the filter-error or paging-limit cases applies, the system shall show the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', unless the search found no cards ('NO RECORDS FOUND FOR THIS SEARCH CONDITION.'), in which case no hint is shown. (rules CCRM-BR-017)
2. GIVEN key pressed: Enter; cards matching filter: 12 WHEN the card list processes these inputs THEN The first 7 cards are listed with the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' (CCRM-C01-AC-24; CCRM-BR-017)
3. GIVEN account filter: 99999999999; cards matching filter: 0 WHEN the card list processes these inputs THEN 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' is shown and no hint (CCRM-C01-AC-25; CCRM-BR-017)

### Requirement 17: CCRM-REQ-F-017 (formatting)

**Business need (CCRM-C01-N-09):** The system shall show the current page number on the card list.

**As built today:** The system shall show the current page number on the card list screen.

#### Acceptance criteria

1. The system shall show the current page number on the card list screen. (rules CCRM-BR-018)
2. GIVEN Page: 4 WHEN the Card List processes these inputs THEN Page number 4 is displayed (CCRM-C01-AC-26; CCRM-BR-018)

## Screens and components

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
| CCRM-BR-001 | Place filtered card into next page row | business rule | WHEN a page of the card list is built, THE Card List SHALL read cards forward in card-number order from the page's start card, keep only cards matching the entered account and/or card number filters, and place up to 7 of them in rows showing card number, account number and active status. | high | app/cbl/COCRDLIC.cbl:1123-1260, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:121-122, app/cbl/COCRDLIC.cbl:177-178 |
| CCRM-BR-002 | Filter cards by account and card number | formatting | WHEN a card record is read during the browse, THE Card List Filtering SHALL exclude the card when it does not match a valid account filter or a valid card number filter, otherwise include it | medium | app/cbl/COCRDLIC.cbl:1382-1383,1385-1394,1396-1405, app/cbl/COCRDLIC.cbl:1382-1411 |
| CCRM-BR-003 | Card list is not restricted by the signed-on user's type or account | business rule | THE card list SHALL list every card in the card file that matches the account and card filters entered on the screen, whatever the signed-on user's type, without limiting it to any account linked to that user. | medium | app/cbl/COCRDLIC.cbl:315-325, app/cbl/COCRDLIC.cbl:1382-1409, app/cbl/COCRDLIC.cbl:1159-1163, app/cpy/CSUSR01Y.cpy:1-8 |
| CCRM-BR-004 | Card list is not restricted by the signed-on user's type or account | business rule | WHEN the card list is started with no session data (for example by entering transaction CCLI directly), THE card list SHALL treat the user as a regular user (type 'U') and show the unrestricted list without checking who is signed on. | medium | app/cbl/COCRDLIC.cbl:315-325, app/cbl/COCRDLIC.cbl:1382-1409, app/cbl/COCRDLIC.cbl:1159-1163, app/cpy/CSUSR01Y.cpy:1-8 |
| CCRM-BR-005 | Treat blank account filter as none | business rule | WHEN the user resubmits the card list screen with the account filter blank, spaces or all zeros, THE card list SHALL treat the account filter as not supplied and apply no account restriction (stored account set to zero). | high | app/cbl/COCRDLIC.cbl:1003-1030, app/cbl/COCRDLIC.cbl:969, app/cpy/CVCRD01Y.cpy:34-36, app/cbl/COCRDLIC.cbl:870-879 |
| CCRM-BR-006 | Validate account filter is numeric | business rule | WHEN the account filter is supplied but is not entirely numeric (including fewer than 11 digits, since the unused positions are blank), THE card list SHALL reject it with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', show the filter in red with the cursor on it, lock the row-selection fields and clear the stored account. | high | app/cbl/COCRDLIC.cbl:1003-1030, app/cbl/COCRDLIC.cbl:969, app/cpy/CVCRD01Y.cpy:34-36, app/cbl/COCRDLIC.cbl:870-879 |
| CCRM-BR-007 | Validate account filter is numeric | business rule | WHEN the account filter is an 11-digit number, THE card list SHALL accept it and keep that account as the session's account filter. | high | app/cbl/COCRDLIC.cbl:1003-1030, app/cbl/COCRDLIC.cbl:969, app/cpy/CVCRD01Y.cpy:34-36, app/cbl/COCRDLIC.cbl:870-879 |
| CCRM-BR-008 | Treat blank card filter as none | business rule | WHEN the user resubmits the card list screen with the card number filter blank, spaces or all zeros, THE card list SHALL treat the card filter as not supplied and apply no card number restriction (stored card number set to zero). | high | app/cbl/COCRDLIC.cbl:1036-1067, app/cbl/COCRDLIC.cbl:970, app/cpy/CVCRD01Y.cpy:37-39, app/cbl/COCRDLIC.cbl:876-879 |
| CCRM-BR-009 | Validate card filter is numeric | business rule | WHEN the card number filter is supplied but is not entirely numeric (including fewer than 16 digits), THE card list SHALL reject it, show the filter in red with the cursor on it, lock the row-selection fields, clear the stored card number and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an account filter message is already shown. | high | app/cbl/COCRDLIC.cbl:1036-1067, app/cbl/COCRDLIC.cbl:970, app/cpy/CVCRD01Y.cpy:37-39, app/cbl/COCRDLIC.cbl:876-879 |
| CCRM-BR-010 | Validate card filter is numeric | business rule | WHEN the card number filter is a 16-digit number, THE card list SHALL accept it and keep that card number as the session's card filter. | high | app/cbl/COCRDLIC.cbl:1036-1067, app/cbl/COCRDLIC.cbl:970, app/cpy/CVCRD01Y.cpy:37-39, app/cbl/COCRDLIC.cbl:876-879 |
| CCRM-BR-011 | Redisplay list after input errors | legacy interaction | WHEN input validation failed ('1'), THE Card List Dispatcher SHALL reload the page forward only when neither filter is invalid ('0'), then redisplay the screen with the errors | medium | app/cbl/COCRDLIC.cbl:418-419,424,431-438, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-012 | Choose paging and guidance messages | formatting | WHEN the account or card filter failed validation, THE card list SHALL show only that filter's validation message, with no paging message and no action hint. | high | app/cbl/COCRDLIC.cbl:410-414, app/cbl/COCRDLIC.cbl:895-930, app/cbl/COCRDLIC.cbl:669-670, app/cbl/COCRDLIC.cbl:112-122 |
| CCRM-BR-013 | Show current page by default | legacy interaction | WHEN the screen input passed validation and the request is none of exit, page up, page down with a next page, or a row selected with S or U, THE card list SHALL re-read the list forward from the first card on the current page, apply the filters, and display it. | medium | app/cbl/COCRDLIC.cbl:417-418, app/cbl/COCRDLIC.cbl:572-583, app/cbl/COCRDLIC.cbl:1123-1136, app/cbl/COCRDLIC.cbl:367-378 |
| CCRM-BR-014 | Assign first page number on first row | design note | WHEN the first card that passes the filters is placed on the page and no page number has been set yet (page number 0), THE card list SHALL set the page number to 1. | medium | app/cbl/COCRDLIC.cbl:1162-1184, app/cbl/COCRDLIC.cbl:237-238, app/cbl/COCRDLIC.cbl:667 |
| CCRM-BR-015 | Forward page fill: 7 cards per page with look-ahead to detect a next page | design note | WHEN the first matching card of a page is placed, THE Card List SHALL remember it as the page's first card, used to redisplay the page or page back from it, and SHALL set the page number to 1 if none is set yet. | high | app/cbl/COCRDLIC.cbl:1123-1260, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:121-122, app/cbl/COCRDLIC.cbl:177-178 |
| CCRM-BR-016 | Handle end of card data | formatting | WHEN the card file ends on page 1 before any card matches the filters, THE Card List SHALL show 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' | high | app/cbl/COCRDLIC.cbl:1123-1260, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:121-122, app/cbl/COCRDLIC.cbl:177-178 |
| CCRM-BR-017 | Choose paging and guidance messages | formatting | WHEN none of the filter-error or paging-limit cases applies, THE card list SHALL show the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', unless the search found no cards ('NO RECORDS FOUND FOR THIS SEARCH CONDITION.'), in which case no hint is shown. | high | app/cbl/COCRDLIC.cbl:410-414, app/cbl/COCRDLIC.cbl:895-930, app/cbl/COCRDLIC.cbl:669-670, app/cbl/COCRDLIC.cbl:112-122 |
| CCRM-BR-018 | Paging key handling and page-number tracking | formatting | THE Card List SHALL show the current page number on the screen. | high | app/cbl/COCRDLIC.cbl:410-513, app/cbl/COCRDLIC.cbl:237-244, app/cbl/COCRDLIC.cbl:1191-1214, app/cbl/COCRDLIC.cbl:898-904 |

### Worked examples

- CCRM-BR-001: Account filter = blank; Card filter = blank; Cards on file = 10 → Cards 1 to 7 are shown on page 1
- CCRM-BR-001: Account filter = 00000000011; Cards on file for that account = 2 of 10 → Only the 2 cards of account 00000000011 are shown
- CCRM-BR-002: Account filter = 00000000001; Card number filter = blank; Card record account = 00000000002 → The card is left off the list
- CCRM-BR-002: Account filter = 00000000001; Card number filter = 4111111111111111; Card record = account 00000000001, card 4111111111111111 → The card is shown on the list
- CCRM-BR-002: Account filter = blank; Card number filter = blank → Every card read is shown, up to the page size
- CCRM-BR-003: signed-on user type = U (regular user); account filter = blank; card filter = blank → Cards of all accounts in the card file are listed, 7 per page
- CCRM-BR-003: signed-on user type = U; account filter = 00000000005 → Only cards of account 00000000005 are listed
- CCRM-BR-004: session data passed = none; transaction = CCLI → User type is set to 'U' and all cards are listed
- CCRM-BR-005: Account filter = (blank) → No error; the list is not restricted by account.
- CCRM-BR-005: Account filter = 00000000000 → Treated as not supplied; no error.
- CCRM-BR-006: Account filter = 0000012345A → Message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; filter red; row selections protected.
- CCRM-BR-006: Account filter = 12345 → Rejected with the same message, because the remaining positions are blank.
- CCRM-BR-007: Account filter = 00000012345 → Filter accepted; account 00000012345 is carried as the selected account.
- CCRM-BR-008: Card filter = (blank) → No error; the list is not restricted by card number.
- CCRM-BR-008: Card filter = 0000000000000000 → Treated as not supplied; no error.
- CCRM-BR-009: Account filter = (blank); Card filter = 41111111111111X1 → Message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'; card filter red; rows protected.
- CCRM-BR-009: Account filter = 0000012345A; Card filter = 41111111111111X1 → Both filters red, but only 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' is shown.
- CCRM-BR-010: Card filter = 4111111111111111 → Filter accepted; card 4111111111111111 is carried as the selected card number.
- CCRM-BR-011: Account filter = 12AB → The list is not re-read; the screen is redisplayed with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'
- CCRM-BR-011: Card number filter = 4111 → The list is not re-read; the screen is redisplayed with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'
- CCRM-BR-011: Filters = valid; Row selections = 'S' on two rows → The page is re-read forward and redisplayed with both selections marked in error
- CCRM-BR-012: account filter = 12AB; key pressed = Enter → The screen shows 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' and no 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' hint
- CCRM-BR-013: key pressed = Enter; row selections = none; first card on page = 4111111111110008 → The page is shown again starting at card 4111111111110008, with any filter applied
- CCRM-BR-013: key pressed = PF8; next page exists = no → The current page is re-read and shown again
- CCRM-BR-014: page number = 0 (fresh entry from the menu); first matching card = 4111111111110001 → The page number becomes 1 and the screen shows page 1
- CCRM-BR-014: page number = 3 → The page number stays 3
- CCRM-BR-015: First matching card = 4111111111111111 → 4111111111111111 is remembered as the first card of the page
- CCRM-BR-016: Card filter = 9999999999999999; Matching cards = none → Empty list with 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.'
- CCRM-BR-017: key pressed = Enter; cards matching filter = 12 → The first 7 cards are listed with the hint 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD'
- CCRM-BR-017: account filter = 99999999999; cards matching filter = 0 → 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' is shown and no hint
- CCRM-BR-018: Page = 4 → Page number 4 is displayed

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


## Design notes

- CCRM-BR-014: The list's paging state needs a page number that starts at 1 when the first matching card of a new search is placed; keep it in the screen's view state (or query parameters) rather than a server conversation area.
- CCRM-BR-015: Use keyset pagination: keep the first card number of the page shown as the anchor for redisplaying the page or going back, and query by card number with the filters applied (an indexed range read ordered by card number, limit 7).

## Open questions

- SME-097: On the card list screen, PF3 goes back to the main menu only when the session started from the card list function. Otherwise it restarts the list at the first page. Should the new system keep this difference? (Product owner) On CCRM-BR-002, CCRM-BR-011, CCRM-BR-013, CCRM-BR-014, CCRM-BR-001, CCRM-BR-016, CCRM-BR-005, CCRM-BR-007, CCRM-BR-008, CCRM-BR-010, CCRM-BR-017.
- SME-098: The card list has two end-of-data messages: 'NO MORE RECORDS (CARDDAT) TO SHOW' and 'NO MORE RECORDS TO SHOW'. Should the new system use one message, without the internal file name? (Product owner) On CCRM-BR-002, CCRM-BR-011, CCRM-BR-013, CCRM-BR-014, CCRM-BR-001, CCRM-BR-016, CCRM-BR-005, CCRM-BR-007, CCRM-BR-008, CCRM-BR-010, CCRM-BR-017.
- SME-099: While paging through the card list, what should the user see when a read fails, for example when the first backward read fails? (Application team) On CCRM-BR-002, CCRM-BR-011, CCRM-BR-013, CCRM-BR-014, CCRM-BR-001, CCRM-BR-016, CCRM-BR-005, CCRM-BR-007, CCRM-BR-008, CCRM-BR-010, CCRM-BR-017.
- SME-100: When a user selects a card in the list with 'S' (view) or 'U' (update), what data must be passed to the view or update screen, and under what conditions does the transfer happen? (Application team) On CCRM-BR-002, CCRM-BR-011, CCRM-BR-013, CCRM-BR-014, CCRM-BR-001, CCRM-BR-016, CCRM-BR-005, CCRM-BR-007, CCRM-BR-008, CCRM-BR-010, CCRM-BR-017.
- SME-101: Should users who are not administrators see only the cards on their own account in the card list? If so, which account field identifies the user's account? Or does the menu already enforce this access control? (Information security officer) On CCRM-BR-004.
- SME-102: How critical is the card list filter by account and/or card number? Is it core to the system's purpose, or a rule that would be costly if wrong (top priority, P0)? (Card operations business owner) On CCRM-BR-002.
- SME-103: On the card list screen, the protection setting for row 4 has a stray token in the code, and row 1 is protected differently from rows 2–7. Does the deployed version compile, and should every row be protected in the same way when the filter is invalid? (Mainframe application SME) On CCRM-BR-011.
- DEF-012: Is this intended? The card read ahead after the seventh row is not checked against the filters, so with a filter active the list can say a next page exists when no further card matches; PF8 then shows an empty page with a higher page number and 'NO MORE RECORDS TO SHOW'. (Subject-matter expert) On CCRM-BR-001, CCRM-BR-015, CCRM-BR-016.
- DEF-076: Is this intended? The page number holds a single digit, so PF8 from page 9 rolls it to 0. The forward read then resets it to 1, so the tenth page is shown as page 1, and PF7 from there re-reads that page instead of going back. (Subject-matter expert) On CCRM-BR-018.
- DEF-132: Is this intended? The page number holds only one digit (PIC 9(1)). Pressing PF8 on page 9 adds 1, which truncates to 0, and the read then resets it to 1. Page 10 is therefore treated as the first page: it shows as page 1, and PF7 there gives 'NO PREVIOUS PAGES TO DISPLAY'. (Subject-matter expert) On CCRM-BR-014.
- DEF-165: Is this intended? The program header says non-admin users should see only the cards of the account passed in the session, but the code applies no such restriction. Any signed-on user, or anyone starting CCLI without a session, can list every customer's card numbers. (Subject-matter expert) On CCRM-BR-004.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (29 in all).
