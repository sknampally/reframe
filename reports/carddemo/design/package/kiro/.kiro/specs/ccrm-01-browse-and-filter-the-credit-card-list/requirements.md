# Requirements: Browse and filter the credit card list (CCRM-C01)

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
