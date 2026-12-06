# Requirements: Browse and filter the transaction type list (TTRDM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

Administrators get a paged list of transaction types, seven per page in type code order, that they can narrow by an exact two-digit type code and by description text, so they can find the type they want to review or maintain. It must never show types that don't match the filters, never page past the end without saying so, and never keep stale paging after the filters change.

**User story:** As an administrator, I want to page through transaction types and narrow the list by type code and description, so that I can find the transaction type I need to review or maintain.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C02-N-01**: The system shall list transaction types at most 7 per page, in ascending type code order, showing each type's code and description and numbering pages from 1, limited to the types that match any filter entered. (restates TTRDM-REQ-F-011, TTRDM-REQ-F-012)
- **TTRDM-C02-N-02**: The system shall show the list from its first page whenever an administrator arrives at it fresh, whether from the admin menu or back from adding or updating a transaction type. (restates TTRDM-REQ-F-013)
- **TTRDM-C02-N-03**: The system shall keep the administrator on the current page when the list is redisplayed for any other reason, including after an input error when both filters are valid. (restates TTRDM-REQ-F-014, TTRDM-REQ-F-015)
- **TTRDM-C02-N-04**: The system shall let the administrator move to the next page when more matching types exist, clearing any row selections, and shall say 'No more pages for these search conditions' and prompt 'Type U to update, D to delete any record' when there is no further page. (restates TTRDM-REQ-F-016, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020)
- **TTRDM-C02-N-05**: The system shall show 'No records found for this search condition.' when nothing matches the search on the first page. (restates TTRDM-REQ-F-021)
- **TTRDM-C02-N-06**: The system shall show an empty page when the transaction types cannot be read, and stop loading and show the database error when a read fails part-way. (restates TTRDM-REQ-F-022)
- **TTRDM-C02-N-07**: The system shall treat a blank type code filter, or one of all zeros or '00', as no filter, accept a two-digit number as an exact type code match, and reject anything else with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', highlighting the field and leaving the list as it was. (restates TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025)
- **TTRDM-C02-N-08**: The system shall check that the valid filters (type code exactly, description containing the text) match at least one transaction type, and when none match, or the check itself fails, shall highlight the filters, leave the list as it was and show 'No Records found for these filter conditions'. (restates TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029)
- **TTRDM-C02-N-09**: The system shall restart the list at page 1 from the first matching type whenever the type code or description filter is changed. (restates TTRDM-REQ-F-030)
- **TTRDM-C02-N-10**: The system shall always show the current message on the list: only the filter's error when a filter is invalid, otherwise 'Type U to update, D to delete any record' when no other message applies, and an empty message line when there is nothing to say. (restates TTRDM-REQ-F-031, TTRDM-REQ-F-032, TTRDM-REQ-F-033)

## Requirements

### Requirement 1: TTRDM-REQ-F-011 (formatting)

**Business need (TTRDM-C02-N-01):** The system shall list transaction types at most 7 per page, in ascending type code order, showing each type's code and description and numbering pages from 1, limited to the types that match any filter entered.

**As built today:** The system shall show at most 7 transaction types per page, in ascending type code order, starting at the page's start code, and only those matching the type code filter and the description filter when either has been entered.

#### Acceptance criteria

1. The system shall show at most 7 transaction types per page, in ascending type code order, starting at the page's start code, and only those matching the type code filter and the description filter when either has been entered. (rules TTRDM-BR-013)
2. GIVEN Transaction types on file: 01 to 10; Filters: none WHEN the transaction type list processes these inputs THEN The first page shows types 01 to 07 as page 1. (TTRDM-C02-AC-01; TTRDM-BR-013)
3. GIVEN Transaction types on file: 01 to 10; Type code filter: 03 WHEN the transaction type list processes these inputs THEN The page shows only type 03. (TTRDM-C02-AC-02; TTRDM-BR-013)

### Requirement 2: TTRDM-REQ-F-012 (design note)

**Business need (TTRDM-C02-N-01):** The system shall list transaction types at most 7 per page, in ascending type code order, showing each type's code and description and numbering pages from 1, limited to the types that match any filter entered.

**As built today:** When a transaction type is read for the page, the system shall place its code and description in the next screen row, remember the first row's code as the start of the current page, and set the page number to 1 if it is 0 when the first row is loaded.

#### Acceptance criteria

1. When a transaction type is read for the page, the system shall place its code and description in the next screen row, remember the first row's code as the start of the current page, and set the page number to 1 if it is 0 when the first row is loaded. (rules TTRDM-BR-014)
2. GIVEN Transaction types 01 'Purchase', 02 'Payment' and 03 'Credit' exist, no filters are entered and no page has been shown yet (page number 0) WHEN the administrator opens the transaction type list THEN the rows show 01 'Purchase', 02 'Payment' and 03 'Credit' in that order, the page number shown is 1, and the current page is recorded as starting at type code 01 (TTRDM-C02-AC-36; TTRDM-BR-014)

### Requirement 3: TTRDM-REQ-F-013 (business rule)

**Business need (TTRDM-C02-N-02):** The system shall show the list from its first page whenever an administrator arrives at it fresh, whether from the admin menu or back from adding or updating a transaction type.

**As built today:** When the user arrives at the transaction type list from another program (such as the admin menu), or returns to it with F3 from the add/update transaction 'CTTU', the system shall discard the previous listing state, treat the request as Enter and show the list from the first page.

#### Acceptance criteria

1. When the user arrives at the transaction type list from another program (such as the admin menu), or returns to it with F3 from the add/update transaction 'CTTU', the system shall discard the previous listing state, treat the request as Enter and show the list from the first page. (rules TTRDM-BR-015, TTRDM-BR-016)
2. GIVEN Arriving from: Add/update transaction 'CTTU'; Key pressed: F3 WHEN the Transaction Type List processes these inputs THEN The request is treated as Enter and the list is shown from the first page. (TTRDM-C02-AC-03; TTRDM-BR-016) *Legacy interaction: F3, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TTRDM-REQ-F-014 (formatting)

**Business need (TTRDM-C02-N-03):** The system shall keep the administrator on the current page when the list is redisplayed for any other reason, including after an input error when both filters are valid.

**As built today:** When a request is not an input error, a paging request that can be served, or a delete or update step, the system shall re-read and show the list starting from the first type code of the current page.

#### Acceptance criteria

1. When a request is not an input error, a paging request that can be served, or a delete or update step, the system shall re-read and show the list starting from the first type code of the current page. (rules TTRDM-BR-017)
2. GIVEN Key pressed: Enter; Rows marked: none; First type code on page: '03' WHEN the Transaction Type List processes these inputs THEN The page is shown again starting from type '03'. (TTRDM-C02-AC-04; TTRDM-BR-017)
3. GIVEN Key pressed: F8; Next page exists: no WHEN the Transaction Type List processes these inputs THEN The current page is shown again. (TTRDM-C02-AC-05; TTRDM-BR-017)

### Requirement 5: TTRDM-REQ-F-015 (error handling)

**Business need (TTRDM-C02-N-03):** The system shall keep the administrator on the current page when the list is redisplayed for any other reason, including after an input error when both filters are valid.

**As built today:** When the submitted list screen contains an input error, the system shall redisplay the screen with the error message, re-reading the current page from its first type code only when both the type code and description filters are valid.

#### Acceptance criteria

1. When the submitted list screen contains an input error, the system shall redisplay the screen with the error message, re-reading the current page from its first type code only when both the type code and description filters are valid. (rules TTRDM-BR-018)
2. GIVEN Row action: 'X'; Filters: valid WHEN the Transaction Type List processes these inputs THEN The page is re-read and shown with 'Action code selected is invalid'. (TTRDM-C02-AC-06; TTRDM-BR-018)
3. GIVEN Type code filter: invalid WHEN the Transaction Type List processes these inputs THEN The screen is shown again with the filter error, and the list is not re-read. (TTRDM-C02-AC-07; TTRDM-BR-018)

### Requirement 6: TTRDM-REQ-F-016 (business rule)

**Business need (TTRDM-C02-N-04):** The system shall let the administrator move to the next page when more matching types exist, clearing any row selections, and shall say 'No more pages for these search conditions' and prompt 'Type U to update, D to delete any record' when there is no further page.

**As built today:** When the 7th row of a page has been loaded and one more matching transaction type exists, the system shall record that a next page exists and remember that further type's code as where the next page starts.

#### Acceptance criteria

1. When the 7th row of a page has been loaded and one more matching transaction type exists, the system shall record that a next page exists and remember that further type's code as where the next page starts. (rules TTRDM-BR-019)
2. GIVEN Transaction types on file: 01 to 10; Page shown: 01 to 07 WHEN the transaction type list processes these inputs THEN A next page exists and it will start at type 08. (TTRDM-C02-AC-08; TTRDM-BR-019)

### Requirement 7: TTRDM-REQ-F-017 (legacy interaction)

**Business need (TTRDM-C02-N-04):** The system shall let the administrator move to the next page when more matching types exist, clearing any row selections, and shall say 'No more pages for these search conditions' and prompt 'Type U to update, D to delete any record' when there is no further page.

**As built today:** When no more matching transaction types remain while a page is being read, or a page has fewer than 7 matching types, or exactly 7 and no further match, the system shall stop reading and record that no next page exists.

#### Acceptance criteria

1. When no more matching transaction types remain while a page is being read, or a page has fewer than 7 matching types, or exactly 7 and no further match, the system shall stop reading and record that no next page exists. (rules TTRDM-BR-020, TTRDM-BR-021)
2. GIVEN Matching types left after row 4: none WHEN the Transaction Type List processes these inputs THEN The page shows 4 rows and paging down is not offered. (TTRDM-C02-AC-09; TTRDM-BR-020)

### Requirement 8: TTRDM-REQ-F-018 (legacy interaction)

**Business need (TTRDM-C02-N-04):** The system shall let the administrator move to the next page when more matching types exist, clearing any row selections, and shall say 'No more pages for these search conditions' and prompt 'Type U to update, D to delete any record' when there is no further page.

**As built today:** When the user presses PF8 and a next page exists, the system shall add 1 to the page number, load the next page starting at the remembered next-page code, and clear any row action selections.

#### Acceptance criteria

1. When the user presses PF8 and a next page exists, the system shall add 1 to the page number, load the next page starting at the remembered next-page code, and clear any row action selections. (rules TTRDM-BR-022)
2. GIVEN Page 1 shows types 01 to 07, a next page exists starting at type code 08, and row 3 is marked 'U' WHEN the administrator selects Next page THEN page 2 is shown starting at type code 08 and no row carries an action selection (TTRDM-C02-AC-37; TTRDM-BR-022)

### Requirement 9: TTRDM-REQ-F-019 (legacy interaction)

**Business need (TTRDM-C02-N-04):** The system shall let the administrator move to the next page when more matching types exist, clearing any row selections, and shall say 'No more pages for these search conditions' and prompt 'Type U to update, D to delete any record' when there is no further page.

**As built today:** When the matching types run out during a page-down (PF8) and no other message is pending, the system shall show 'No more pages for these search conditions'.

#### Acceptance criteria

1. When the matching types run out during a page-down (PF8) and no other message is pending, the system shall show 'No more pages for these search conditions'. (rules TTRDM-BR-023, TTRDM-BR-021)
2. GIVEN The current filters match only 5 transaction types, all shown on page 1, and no other message is pending WHEN the administrator selects Next page THEN the message 'No more pages for these search conditions' is shown and no next page is recorded as existing (TTRDM-C02-AC-38; TTRDM-BR-023, TTRDM-BR-021)

### Requirement 10: TTRDM-REQ-F-020 (legacy interaction)

**Business need (TTRDM-C02-N-04):** The system shall let the administrator move to the next page when more matching types exist, clearing any row selections, and shall say 'No more pages for these search conditions' and prompt 'Type U to update, D to delete any record' when there is no further page.

**As built today:** When the user pages down (F8), no further page exists and the last page has not yet been shown, the system shall show the prompt 'Type U to update, D to delete any record' if no other prompt is set, and record that the last page has been shown.

#### Acceptance criteria

1. When the user pages down (F8), no further page exists and the last page has not yet been shown, the system shall show the prompt 'Type U to update, D to delete any record' if no other prompt is set, and record that the last page has been shown. (rules TTRDM-BR-024)
2. GIVEN The list is on a page with no further page, the last page has not yet been recorded as shown, and no other prompt is set WHEN the administrator selects Next page THEN the prompt 'Type U to update, D to delete any record' is shown and the last page is recorded as shown (TTRDM-C02-AC-39; TTRDM-BR-024)

### Requirement 11: TTRDM-REQ-F-021 (formatting)

**Business need (TTRDM-C02-N-05):** The system shall show 'No records found for this search condition.' when nothing matches the search on the first page.

**As built today:** When the list is on page 1 and no transaction type matches the search, the system shall show 'No records found for this search condition.'.

#### Acceptance criteria

1. When the list is on page 1 and no transaction type matches the search, the system shall show 'No records found for this search condition.'. (rules TTRDM-BR-025)
2. GIVEN The list is on page 1 and no transaction type matches the search (for example, the transaction type table is empty) WHEN the list is shown THEN the message 'No records found for this search condition.' is shown and no rows are listed (TTRDM-C02-AC-40; TTRDM-BR-025)

### Requirement 12: TTRDM-REQ-F-022 (error handling)

**Business need (TTRDM-C02-N-06):** The system shall show an empty page when the transaction types cannot be read, and stop loading and show the database error when a read fails part-way.

**As built today:** If the transaction type table cannot be opened for reading, then the system shall show the page with no rows, and if a read fails with an unexpected database error, it shall stop loading and show the database error message.

#### Acceptance criteria

1. If the transaction type table cannot be opened for reading, then the system shall show the page with no rows, and if a read fails with an unexpected database error, it shall stop loading and show the database error message. (rules TTRDM-BR-026)
2. GIVEN Database read: fails with an unexpected error WHEN the transaction type list processes these inputs THEN Loading stops and a database error message naming 'C-TR-TYPE-FORWARD' is shown. (TTRDM-C02-AC-10; TTRDM-BR-026)

### Requirement 13: TTRDM-REQ-F-023 (business rule)

**Business need (TTRDM-C02-N-07):** The system shall treat a blank type code filter, or one of all zeros or '00', as no filter, accept a two-digit number as an exact type code match, and reject anything else with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', highlighting the field and leaving the list as it was.

**As built today:** When the type code filter is left blank, all spaces, all zeros or entered as '00', the system shall treat it as not supplied and list transaction types without filtering by type code.

#### Acceptance criteria

1. When the type code filter is left blank, all spaces, all zeros or entered as '00', the system shall treat it as not supplied and list transaction types without filtering by type code. (rules TTRDM-BR-027, TTRDM-BR-028)
2. GIVEN Type code filter: 00 WHEN the Transaction Type List processes these inputs THEN The filter counts as not supplied; no error is given and all types are eligible. (TTRDM-C02-AC-11; TTRDM-BR-027)
3. GIVEN Type code filter: (blank) WHEN the Transaction Type List processes these inputs THEN The filter counts as not supplied. (TTRDM-C02-AC-12; TTRDM-BR-027)
4. GIVEN Type code filter: 05 WHEN the Transaction Type List processes these inputs THEN The filter is accepted and only type 05 is matched. (TTRDM-C02-AC-13; TTRDM-BR-027)
5. GIVEN Type code filter: (blank) WHEN the transaction type list screen processes these inputs THEN All transaction types are listed, subject to any description filter (TTRDM-C02-AC-14; TTRDM-BR-028)
6. GIVEN Type code filter: 00 WHEN the transaction type list screen processes these inputs THEN Treated as no filter; all transaction types are listed (TTRDM-C02-AC-15; TTRDM-BR-028)

### Requirement 14: TTRDM-REQ-F-024 (business rule)

**Business need (TTRDM-C02-N-07):** The system shall treat a blank type code filter, or one of all zeros or '00', as no filter, accept a two-digit number as an exact type code match, and reject anything else with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', highlighting the field and leaving the list as it was.

**As built today:** If a type code filter is supplied that is not two digits, then the system shall reject it with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', show the field in red with the cursor on it, protect the row selection fields, and not re-read the list.

#### Acceptance criteria

1. If a type code filter is supplied that is not two digits, then the system shall reject it with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', show the field in red with the cursor on it, protect the row selection fields, and not re-read the list. (rules TTRDM-BR-029)
2. GIVEN Type code filter: 0A WHEN the transaction type list screen processes these inputs THEN Rejected with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', field shown red (TTRDM-C02-AC-16; TTRDM-BR-029) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Type code filter: "5 " WHEN the transaction type list screen processes these inputs THEN Rejected with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' (TTRDM-C02-AC-17; TTRDM-BR-029) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 15: TTRDM-REQ-F-025 (business rule)

**Business need (TTRDM-C02-N-07):** The system shall treat a blank type code filter, or one of all zeros or '00', as no filter, accept a two-digit number as an exact type code match, and reject anything else with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', highlighting the field and leaving the list as it was.

**As built today:** When a two-digit numeric type code filter is supplied, the system shall accept it and list only the transaction type with exactly that code.

#### Acceptance criteria

1. When a two-digit numeric type code filter is supplied, the system shall accept it and list only the transaction type with exactly that code. (rules TTRDM-BR-030)
2. GIVEN Type code filter: 05 WHEN the transaction type list screen processes these inputs THEN Only transaction type 05 is listed (TTRDM-C02-AC-18; TTRDM-BR-030)

### Requirement 16: TTRDM-REQ-F-026 (business rule)

**Business need (TTRDM-C02-N-08):** The system shall check that the valid filters (type code exactly, description containing the text) match at least one transaction type, and when none match, or the check itself fails, shall highlight the filters, leave the list as it was and show 'No Records found for these filter conditions'.

**As built today:** When at least one of the type code filter or the description filter has been accepted as valid, the system shall count the transaction types that match every valid filter (type code exactly, description containing the text).

#### Acceptance criteria

1. When at least one of the type code filter or the description filter has been accepted as valid, the system shall count the transaction types that match every valid filter (type code exactly, description containing the text). (rules TTRDM-BR-031)
2. GIVEN Type code filter: 01; Description filter: (blank) WHEN the transaction type list screen processes these inputs THEN The screen counts transaction types with type code 01 (TTRDM-C02-AC-19; TTRDM-BR-031)

### Requirement 17: TTRDM-REQ-F-027 (business rule)

**Business need (TTRDM-C02-N-08):** The system shall check that the valid filters (type code exactly, description containing the text) match at least one transaction type, and when none match, or the check itself fails, shall highlight the filters, leave the list as it was and show 'No Records found for these filter conditions'.

**As built today:** When neither the type code filter nor the description filter has been accepted as valid (both blank, or a supplied filter failed its own check), the system shall skip the check that the filters match at least one transaction type.

#### Acceptance criteria

1. When neither the type code filter nor the description filter has been accepted as valid (both blank, or a supplied filter failed its own check), the system shall skip the check that the filters match at least one transaction type. (rules TTRDM-BR-032, TTRDM-BR-031)
2. GIVEN Type code filter: (blank); Description filter: (blank) WHEN the transaction type list screen processes these inputs THEN No count is made; the full list is shown (TTRDM-C02-AC-20; TTRDM-BR-031)
3. GIVEN Type code filter: (blank); Description filter: (blank) WHEN the Transaction Type List processes these inputs THEN No match check is made, so 'No Records found for these filter conditions' cannot be raised; the list is shown unfiltered. (TTRDM-C02-AC-21; TTRDM-BR-032)
4. GIVEN Type code filter: AB; Description filter: (blank) WHEN the Transaction Type List processes these inputs THEN The type filter fails with 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' and the match check is skipped. (TTRDM-C02-AC-22; TTRDM-BR-032)

### Requirement 18: TTRDM-REQ-F-028 (business rule)

**Business need (TTRDM-C02-N-08):** The system shall check that the valid filters (type code exactly, description containing the text) match at least one transaction type, and when none match, or the check itself fails, shall highlight the filters, leave the list as it was and show 'No Records found for these filter conditions'.

**As built today:** If no transaction type matches the valid filters, then the system shall treat the input as in error, show each supplied filter in red with the cursor on it, protect the row selection fields, not re-read the list, and show 'No Records found for these filter conditions'.

#### Acceptance criteria

1. If no transaction type matches the valid filters, then the system shall treat the input as in error, show each supplied filter in red with the cursor on it, protect the row selection fields, not re-read the list, and show 'No Records found for these filter conditions'. (rules TTRDM-BR-033)
2. GIVEN Type code filter: 99; Transaction types with code 99: none WHEN the transaction type list screen processes these inputs THEN Type code filter shown red, row selections protected, message 'No Records found for these filter conditions' (TTRDM-C02-AC-23; TTRDM-BR-033) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Description filter: ZZZZ; Types whose description contains ZZZZ: none WHEN the transaction type list screen processes these inputs THEN Description filter shown red, message 'No Records found for these filter conditions' (TTRDM-C02-AC-24; TTRDM-BR-033) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 19: TTRDM-REQ-F-029 (error handling)

**Business need (TTRDM-C02-N-08):** The system shall check that the valid filters (type code exactly, description containing the text) match at least one transaction type, and when none match, or the check itself fails, shall highlight the filters, leave the list as it was and show 'No Records found for these filter conditions'.

**As built today:** If the count of matching transaction types fails in the database, then the system shall treat the input as in error and, if no message is set yet, build 'Error reading TRANSACTION_TYPE table ' with the SQL code, which is then replaced by 'No Records found for these filter conditions' because the count stays zero.

#### Acceptance criteria

1. If the count of matching transaction types fails in the database, then the system shall treat the input as in error and, if no message is set yet, build 'Error reading TRANSACTION_TYPE table ' with the SQL code, which is then replaced by 'No Records found for these filter conditions' because the count stays zero. (rules TTRDM-BR-034)
2. GIVEN Type code filter: 05; Database count result: SQLCODE -904 WHEN the transaction type list screen processes these inputs THEN Input treated as in error; the screen finally shows 'No Records found for these filter conditions' with the filter in red (TTRDM-C02-AC-25; TTRDM-BR-034)

### Requirement 20: TTRDM-REQ-F-030 (business rule)

**Business need (TTRDM-C02-N-09):** The system shall restart the list at page 1 from the first matching type whenever the type code or description filter is changed.

**As built today:** When the type code filter or the description filter entered differs from the one used for the list on screen, the system shall forget its paging position (first and last type codes, page number, next-page indicator) and list again from the first matching type code as page 1.

#### Acceptance criteria

1. When the type code filter or the description filter entered differs from the one used for the list on screen, the system shall forget its paging position (first and last type codes, page number, next-page indicator) and list again from the first matching type code as page 1. (rules TTRDM-BR-035, TTRDM-BR-036)
2. GIVEN Page shown: 3; Previous type code filter: (blank); Type code filter entered: 02 WHEN the transaction type list processes these inputs THEN The list is read again from the start with filter 02, and page 1 is shown. (TTRDM-C02-AC-26; TTRDM-BR-035)
3. GIVEN Previous type code filter: 02; Type code filter entered: 02 WHEN the transaction type list processes these inputs THEN The filter has not changed, so the paging position is kept. (TTRDM-C02-AC-27; TTRDM-BR-035)
4. GIVEN Page shown: 2; Previous description filter: (blank); Description filter entered: Pay WHEN the transaction type list processes these inputs THEN The list is read again from the start, showing only matching types, as page 1. (TTRDM-C02-AC-28; TTRDM-BR-036)
5. GIVEN Previous description filter: (blank); Description filter entered: (blank) WHEN the transaction type list processes these inputs THEN The filter has not changed, so the paging position is kept. (TTRDM-C02-AC-29; TTRDM-BR-036)

### Requirement 21: TTRDM-REQ-F-031 (formatting)

**Business need (TTRDM-C02-N-10):** The system shall always show the current message on the list: only the filter's error when a filter is invalid, otherwise 'Type U to update, D to delete any record' when no other message applies, and an empty message line when there is nothing to say.

**As built today:** When no delete or update has just completed and the type code filter or the description filter is invalid, the system shall show no action prompt, leaving only the filter's error message on the screen.

#### Acceptance criteria

1. When no delete or update has just completed and the type code filter or the description filter is invalid, the system shall show no action prompt, leaving only the filter's error message on the screen. (rules TTRDM-BR-037)
2. GIVEN Type code filter: invalid; Delete or update just done: no WHEN the Transaction Type List processes these inputs THEN The filter error message shows and no prompt such as 'Type U to update, D to delete any record' appears. (TTRDM-C02-AC-30; TTRDM-BR-037)

### Requirement 22: TTRDM-REQ-F-032 (formatting)

**Business need (TTRDM-C02-N-10):** The system shall always show the current message on the list: only the filter's error when a filter is invalid, otherwise 'Type U to update, D to delete any record' when no other message applies, and an empty message line when there is nothing to say.

**As built today:** When none of the earlier message cases applies (no delete or update just done, no filter error, no confirm prompt, no paging message), the system shall show the informational message 'Type U to update, D to delete any record'.

#### Acceptance criteria

1. When none of the earlier message cases applies (no delete or update just done, no filter error, no confirm prompt, no paging message), the system shall show the informational message 'Type U to update, D to delete any record'. (rules TTRDM-BR-038)
2. GIVEN Key pressed: Enter; Row actions: (none); Filters: valid, unchanged WHEN the Transaction Type List processes these inputs THEN The informational line shows 'Type U to update, D to delete any record'. (TTRDM-C02-AC-31; TTRDM-BR-038)
3. GIVEN Key pressed: F8; Next page: exists WHEN the Transaction Type List processes these inputs THEN The informational line shows 'Type U to update, D to delete any record'. (TTRDM-C02-AC-32; TTRDM-BR-038)

### Requirement 23: TTRDM-REQ-F-033 (formatting)

**Business need (TTRDM-C02-N-10):** The system shall always show the current message on the list: only the filter's error when a filter is invalid, otherwise 'Type U to update, D to delete any record' when no other message applies, and an empty message line when there is nothing to say.

**As built today:** The system shall always show the current error or return message (empty when there is none) in the screen's error message line each time the screen is sent.

#### Acceptance criteria

1. The system shall always show the current error or return message (empty when there is none) in the screen's error message line each time the screen is sent. (rules TTRDM-BR-039)
2. GIVEN Key pressed: F7; Page shown: first page WHEN the Transaction Type List processes these inputs THEN The error message line shows 'No previous pages to display'. (TTRDM-C02-AC-33; TTRDM-BR-039)
3. GIVEN Type code filter: XY WHEN the Transaction Type List processes these inputs THEN The error message line shows 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'. (TTRDM-C02-AC-34; TTRDM-BR-039)
4. GIVEN Input: valid, no problems WHEN the Transaction Type List processes these inputs THEN The error message line is empty. (TTRDM-C02-AC-35; TTRDM-BR-039)
