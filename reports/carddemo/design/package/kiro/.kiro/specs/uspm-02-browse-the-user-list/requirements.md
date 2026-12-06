# Requirements: Browse the user list (USPM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Gives administrators a list of all users, ten per page, in User ID order, starting from a User ID they search for. They page forward and back through it to find the user to manage. The list must only ever be reached by a signed-on user from the administrator menu. Paging must never skip or repeat a user.

**User story:** As an administrator, I want to see the users on file ten at a time and page forward and back, so that I can find the user I need to manage.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C02-N-01**: The system shall show the user list only within a signed-on session, offered only from the administrator menu, and shall send anyone without a session to sign-on. (restates USPM-REQ-F-015, USPM-REQ-N-001)
- **USPM-C02-N-02**: The system shall list users in User ID order, ten per page, each with User ID, first name, last name and user type. The list starts at the first user, or at the User ID searched for (that user included). (restates USPM-REQ-F-016, USPM-REQ-F-018, USPM-REQ-F-019)
- **USPM-C02-N-03**: The system shall let the administrator search, page forward and page back through the list, each page following on from the previous one without skipping or repeating a user, and shall tell whether a further page exists. (restates USPM-REQ-F-017, USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-024, USPM-REQ-F-027, USPM-REQ-F-028)
- **USPM-C02-N-04**: The system shall tell the administrator when the list ends ('You have reached the bottom of the page...', 'You have reached the top of the page...') and when they try to go past it ('You are already at the bottom of the page...', 'You are already at the top of the page...'), keeping the current list on screen. (restates USPM-REQ-F-023, USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-029)
- **USPM-C02-N-05**: The system shall show 'Unable to lookup User...' when the users cannot be read. (restates USPM-REQ-F-030)
- **USPM-C02-N-06**: The system shall let the administrator leave the list for the Admin menu, with the next screen knowing it was reached from the user list. (restates USPM-REQ-F-031, USPM-REQ-F-033)
- **USPM-C02-N-07**: The system shall answer any unsupported action on the list with 'Invalid key pressed. Please see below...', keeping the list as it was. (restates USPM-REQ-F-032)

## Requirements

### Requirement 1: USPM-REQ-F-015 (business rule)

**Business need (USPM-C02-N-01):** The system shall show the user list only within a signed-on session, offered only from the administrator menu, and shall send anyone without a session to sign-on.

**As built today:** When the user list transaction starts without session data, the system shall transfer the operator to the sign-on program.

#### Acceptance criteria

1. When the user list transaction starts without session data, the system shall transfer the operator to the sign-on program. (rules USPM-BR-016)
2. GIVEN Transaction: CU00 typed on a blank screen; Session data: none WHEN the User List processes these inputs THEN The sign-on screen (COSGN00C) is shown. (USPM-C02-AC-01; USPM-BR-016)

### Requirement 2: USPM-REQ-N-001 (business rule)

**Business need (USPM-C02-N-01):** The system shall show the user list only within a signed-on session, offered only from the administrator menu, and shall send anyone without a session to sign-on.

**As built today:** The system shall not check the signed-on user's type ('A' admin or 'U' regular) on the user list, so any session that reaches it with session data sees the list and can choose U or D, regular users being kept out only because sign-on sends them to the regular menu, which has no user-list option.

#### Acceptance criteria

1. The system shall not check the signed-on user's type ('A' admin or 'U' regular) on the user list, so any session that reaches it with session data sees the list and can choose U or D, regular users being kept out only because sign-on sends them to the regular menu, which has no user-list option. (rules USPM-BR-017)
2. GIVEN User type: U; Path: sign-on then the regular menu WHEN the User List processes these inputs THEN No option leads to the user list. (USPM-C02-AC-02; USPM-BR-017)
3. GIVEN User type: U; Session data: present, passed to CU00 WHEN the User List processes these inputs THEN The user list is shown and U/D selections are accepted; the program does not test the user type. (USPM-C02-AC-03; USPM-BR-017)

### Requirement 3: USPM-REQ-F-016 (business rule)

**Business need (USPM-C02-N-02):** The system shall list users in User ID order, ten per page, each with User ID, first name, last name and user type. The list starts at the first user, or at the User ID searched for (that user included).

**As built today:** When the user list is entered for the first time from another program, the system shall mark itself as re-entered and show the first page of users, starting from the first user on file.

#### Acceptance criteria

1. When the user list is entered for the first time from another program, the system shall mark itself as re-entered and show the first page of users, starting from the first user on file. (rules USPM-BR-018)
2. GIVEN Came from: Admin menu option 1 'User List (Security)' WHEN the User List processes these inputs THEN Page 1 with up to 10 users is shown. (USPM-C02-AC-04; USPM-BR-018)

### Requirement 4: USPM-REQ-F-017 (legacy interaction)

**Business need (USPM-C02-N-03):** The system shall let the administrator search, page forward and page back through the list, each page following on from the previous one without skipping or repeating a user, and shall tell whether a further page exists.

**As built today:** When the operator responds on the user list screen, the system shall treat Enter as a selection or search request, PF7 as page back and PF8 as page forward.

#### Acceptance criteria

1. When the operator responds on the user list screen, the system shall treat Enter as a selection or search request, PF7 as page back and PF8 as page forward. (rules USPM-BR-019)
2. GIVEN The user list is showing page 2 WHEN the administrator uses Back, then Next, then submits the search with User ID 'USER0003' THEN Back shows page 1, Next shows page 2 again, and the search shows the list starting at USER0003 (USPM-C02-AC-19; USPM-BR-019)

### Requirement 5: USPM-REQ-F-018 (business rule)

**Business need (USPM-C02-N-02):** The system shall list users in User ID order, ten per page, each with User ID, first name, last name and user type. The list starts at the first user, or at the User ID searched for (that user included).

**As built today:** When the list is built from Enter or on first entry, the system shall set the page number to 0, start at the user ID typed in the search field (or at the lowest user ID when it is blank) including that user, build the next page forward, and clear the user ID input when no error occurred.

#### Acceptance criteria

1. When the list is built from Enter or on first entry, the system shall set the page number to 0, start at the user ID typed in the search field (or at the lowest user ID when it is blank) including that user, build the next page forward, and clear the user ID input when no error occurred. (rules USPM-BR-020, USPM-BR-021)
2. GIVEN Key pressed: Enter; Search user ID: blank WHEN the User List processes these inputs THEN The list shows the first 10 users on file as page 1. (USPM-C02-AC-05; USPM-BR-021) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: Enter; Search user ID: USER0005 WHEN the User List processes these inputs THEN The list starts with USER0005 (or the next ID after it on file) in row 1. (USPM-C02-AC-06; USPM-BR-021) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: USPM-REQ-F-019 (formatting)

**Business need (USPM-C02-N-02):** The system shall list users in User ID order, ten per page, each with User ID, first name, last name and user type. The list starts at the first user, or at the User ID searched for (that user included).

**As built today:** The system shall clear all 10 rows of the user list and then fill them in order with the ID, first name, last name and user type of each user read, stopping after 10 users, at the end of the file or on a read error.

#### Acceptance criteria

1. The system shall clear all 10 rows of the user list and then fill them in order with the ID, first name, last name and user type of each user read, stopping after 10 users, at the end of the file or on a read error. (rules USPM-BR-022)
2. GIVEN Users left after the start point: 3 (users 21-23) WHEN the User List processes these inputs THEN Rows 1-3 show users 21-23 and rows 4-10 are blank. (USPM-C02-AC-07; USPM-BR-022) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: USPM-REQ-F-020 (design note)

**Business need (USPM-C02-N-03):** The system shall let the administrator search, page forward and page back through the list, each page following on from the previous one without skipping or repeating a user, and shall tell whether a further page exists.

**As built today:** When a user is placed in row 1 of the list, the system shall remember that user ID as the starting point for paging back with PF7.

#### Acceptance criteria

1. When a user is placed in row 1 of the list, the system shall remember that user ID as the starting point for paging back with PF7. (rules USPM-BR-023)
2. GIVEN User in row 1: USER0011; Key pressed next: PF7 WHEN the User List processes these inputs THEN The backward browse starts from USER0011. (USPM-C02-AC-08; USPM-BR-023) *Legacy interaction: PF7. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: USPM-REQ-F-021 (design note)

**Business need (USPM-C02-N-03):** The system shall let the administrator search, page forward and page back through the list, each page following on from the previous one without skipping or repeating a user, and shall tell whether a further page exists.

**As built today:** When a user is placed in row 10 of the list, the system shall remember that user ID as the starting point for the next PF8.

#### Acceptance criteria

1. When a user is placed in row 10 of the list, the system shall remember that user ID as the starting point for the next PF8. (rules USPM-BR-024)
2. GIVEN User in row 10: USER0010 WHEN the User List processes these inputs THEN The next PF8 starts reading after USER0010. (USPM-C02-AC-09; USPM-BR-024) *Legacy interaction: PF8. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: USPM-REQ-F-022 (business rule)

**Business need (USPM-C02-N-03):** The system shall let the administrator search, page forward and page back through the list, each page following on from the previous one without skipping or repeating a user, and shall tell whether a further page exists.

**As built today:** When all 10 rows are filled without reaching the end of the file, the system shall add 1 to the page number and read one user ahead, setting next-page to 'Y' if another user exists and to 'N' otherwise.

#### Acceptance criteria

1. When all 10 rows are filled without reaching the end of the file, the system shall add 1 to the page number and read one user ahead, setting next-page to 'Y' if another user exists and to 'N' otherwise. (rules USPM-BR-025)
2. GIVEN Users on file: 23; Page shown: users 11-20 WHEN the User List processes these inputs THEN Page becomes 2 and next-page is 'Y' because user 21 exists. (USPM-C02-AC-10; USPM-BR-025)
3. GIVEN Users on file: 20; Page shown: users 11-20 WHEN the User List processes these inputs THEN Page becomes 2, next-page is 'N' and the message 'You have reached the bottom of the page...' shows. (USPM-C02-AC-11; USPM-BR-025)

### Requirement 10: USPM-REQ-F-023 (business rule)

**Business need (USPM-C02-N-04):** The system shall tell the administrator when the list ends ('You have reached the bottom of the page...', 'You have reached the top of the page...') and when they try to go past it ('You are already at the bottom of the page...', 'You are already at the top of the page...'), keeping the current list on screen.

**As built today:** When the end of the user file is reached before row 10 is filled, the system shall set next-page to 'N', add 1 to the page number only if at least one row was filled, and display 'You have reached the bottom of the page...'.

#### Acceptance criteria

1. When the end of the user file is reached before row 10 is filled, the system shall set next-page to 'N', add 1 to the page number only if at least one row was filled, and display 'You have reached the bottom of the page...'. (rules USPM-BR-026)
2. GIVEN Users on file: 23; Current page: 2; Key pressed: PF8 WHEN the User List processes these inputs THEN Rows 1-3 show users 21-23, the page becomes 3 and next-page is 'N'. (USPM-C02-AC-12; USPM-BR-026)

### Requirement 11: USPM-REQ-F-024 (legacy interaction)

**Business need (USPM-C02-N-03):** The system shall let the administrator search, page forward and page back through the list, each page following on from the previous one without skipping or repeating a user, and shall tell whether a further page exists.

**As built today:** When the operator presses PF8 and a next page is available, the system shall restart reading the user security file at the last user ID shown on the current page and skip that user, so the new page begins with the next user.

#### Acceptance criteria

1. When the operator presses PF8 and a next page is available, the system shall restart reading the user security file at the last user ID shown on the current page and skip that user, so the new page begins with the next user. (rules USPM-BR-027)
2. GIVEN 12 users on file. Page 1 shows ADMIN001 to USER0005 with USER0005 in the last row, and a next page is available WHEN the administrator uses Next THEN page 2 starts with USER0006, and USER0005 is not shown again (USPM-C02-AC-20; USPM-BR-027)

### Requirement 12: USPM-REQ-F-025 (legacy interaction)

**Business need (USPM-C02-N-04):** The system shall tell the administrator when the list ends ('You have reached the bottom of the page...', 'You have reached the top of the page...') and when they try to go past it ('You are already at the bottom of the page...', 'You are already at the top of the page...'), keeping the current list on screen.

**As built today:** When the operator presses PF8 and the list has no next page (next-page indicator 'N'), the system shall leave the list as shown, display 'You are already at the bottom of the page...' and redisplay the current list without erasing the screen.

#### Acceptance criteria

1. When the operator presses PF8 and the list has no next page (next-page indicator 'N'), the system shall leave the list as shown, display 'You are already at the bottom of the page...' and redisplay the current list without erasing the screen. (rules USPM-BR-028, USPM-BR-029)
2. GIVEN The user list is showing its last page and no next page exists WHEN the administrator uses Next THEN the same users stay on screen and 'You are already at the bottom of the page...' is shown (USPM-C02-AC-21; USPM-BR-028, USPM-BR-029)

### Requirement 13: USPM-REQ-F-026 (legacy interaction)

**Business need (USPM-C02-N-04):** The system shall tell the administrator when the list ends ('You have reached the bottom of the page...', 'You have reached the top of the page...') and when they try to go past it ('You are already at the bottom of the page...', 'You are already at the top of the page...'), keeping the current list on screen.

**As built today:** When the operator presses PF7 on the user list while on page 1 or lower, the system shall show 'You are already at the top of the page...' and redisplay the current list without erasing the screen.

#### Acceptance criteria

1. When the operator presses PF7 on the user list while on page 1 or lower, the system shall show 'You are already at the top of the page...' and redisplay the current list without erasing the screen. (rules USPM-BR-030)
2. GIVEN The user list is showing page 1 WHEN the administrator uses Back THEN the same users stay on screen and 'You are already at the top of the page...' is shown (USPM-C02-AC-22; USPM-BR-030)

### Requirement 14: USPM-REQ-F-027 (legacy interaction)

**Business need (USPM-C02-N-03):** The system shall let the administrator search, page forward and page back through the list, each page following on from the previous one without skipping or repeating a user, and shall tell whether a further page exists.

**As built today:** When the operator presses PF7 on a page above 1, the system shall read the user security file backwards starting at the first user ID shown, skip that user, place up to 10 earlier users into rows 10 down to 1, and mark that a next page is available.

#### Acceptance criteria

1. When the operator presses PF7 on a page above 1, the system shall read the user security file backwards starting at the first user ID shown, skip that user, place up to 10 earlier users into rows 10 down to 1, and mark that a next page is available. (rules USPM-BR-031)
2. GIVEN 12 users on file. Page 2 starts with USER0006 WHEN the administrator uses Back THEN the page shows the 10 users before USER0006 (ADMIN001 to USER0005) in User ID order, USER0006 is not among them, and Next is available (USPM-C02-AC-23; USPM-BR-031)

### Requirement 15: USPM-REQ-F-028 (business rule)

**Business need (USPM-C02-N-03):** The system shall let the administrator search, page forward and page back through the list, each page following on from the previous one without skipping or repeating a user, and shall tell whether a further page exists.

**As built today:** When a backward page has filled all 10 rows, the system shall look for one more earlier user and lower the page number by 1 if one exists and the page is above 1, otherwise set the page number to 1.

#### Acceptance criteria

1. When a backward page has filled all 10 rows, the system shall look for one more earlier user and lower the page number by 1 if one exists and the page is above 1, otherwise set the page number to 1. (rules USPM-BR-032)
2. GIVEN Page number: 3; Earlier user exists before the new page: yes WHEN the User List processes these inputs THEN Page number shown becomes 2. (USPM-C02-AC-13; USPM-BR-032)
3. GIVEN Page number: 2; Earlier user exists before the new page: no WHEN the User List processes these inputs THEN Page number shown becomes 1. (USPM-C02-AC-14; USPM-BR-032)

### Requirement 16: USPM-REQ-F-029 (formatting)

**Business need (USPM-C02-N-04):** The system shall tell the administrator when the list ends ('You have reached the bottom of the page...', 'You have reached the top of the page...') and when they try to go past it ('You are already at the bottom of the page...', 'You are already at the top of the page...'), keeping the current list on screen.

**As built today:** When the backward read reaches the start of the user security file, the system shall show the message 'You have reached the top of the page...' with the users read so far.

#### Acceptance criteria

1. When the backward read reaches the start of the user security file, the system shall show the message 'You have reached the top of the page...' with the users read so far. (rules USPM-BR-033)
2. GIVEN Key pressed: PF7; Page number: 2; Users before page 2: exactly 10 WHEN the User List processes these inputs THEN Page 1 shows the first 10 users with 'You have reached the top of the page...'. (USPM-C02-AC-15; USPM-BR-033)

### Requirement 17: USPM-REQ-F-030 (error handling)

**Business need (USPM-C02-N-05):** The system shall show 'Unable to lookup User...' when the users cannot be read.

**As built today:** If the user security file cannot be browsed or read, forward or backward, for a reason other than end of file or key not found, then the system shall stop filling the page and display 'Unable to lookup User...'.

#### Acceptance criteria

1. If the user security file cannot be browsed or read, forward or backward, for a reason other than end of file or key not found, then the system shall stop filling the page and display 'Unable to lookup User...'. (rules USPM-BR-034, USPM-BR-035)
2. GIVEN User security file: unavailable WHEN the User List processes these inputs THEN The screen shows 'Unable to lookup User...' and no new page is built. (USPM-C02-AC-16; USPM-BR-034)
3. GIVEN User security file response: I/O error WHEN the User List processes these inputs THEN Message 'Unable to lookup User...' is shown. (USPM-C02-AC-17; USPM-BR-035)

### Requirement 18: USPM-REQ-F-031 (legacy interaction)

**Business need (USPM-C02-N-06):** The system shall let the administrator leave the list for the Admin menu, with the next screen knowing it was reached from the user list.

**As built today:** When the operator presses PF3 on the user list, the system shall return to the Admin menu.

#### Acceptance criteria

1. When the operator presses PF3 on the user list, the system shall return to the Admin menu. (rules USPM-BR-036)
2. GIVEN The user list is showing WHEN the administrator chooses to go back to the menu THEN the Admin menu is shown (USPM-C02-AC-24; USPM-BR-036)

### Requirement 19: USPM-REQ-F-032 (legacy interaction)

**Business need (USPM-C02-N-07):** The system shall answer any unsupported action on the list with 'Invalid key pressed. Please see below...', keeping the list as it was.

**As built today:** If the operator presses any key other than Enter, PF3, PF7 or PF8 on the user list, then the system shall show the list again as it was, with the message 'Invalid key pressed. Please see below...' and the cursor in the user ID search field.

#### Acceptance criteria

1. If the operator presses any key other than Enter, PF3, PF7 or PF8 on the user list, then the system shall show the list again as it was, with the message 'Invalid key pressed. Please see below...' and the cursor in the user ID search field. (rules USPM-BR-037)
2. GIVEN The user list is showing page 1 WHEN an action other than search/select, Next, Back or Back to menu is submitted (for example an unassigned keyboard shortcut) THEN the same list is shown with 'Invalid key pressed. Please see below...' and focus in the search User ID field (USPM-C02-AC-25; USPM-BR-037)

### Requirement 20: USPM-REQ-F-033 (design note)

**Business need (USPM-C02-N-06):** The system shall let the administrator leave the list for the Admin menu, with the next screen knowing it was reached from the user list.

**As built today:** When the user list returns control to another program, the system shall record transaction 'CU00' and program 'COUSR00C' as the caller, reset the program context to 0, and send the operator to the sign-on program if no target is set.

#### Acceptance criteria

1. When the user list returns control to another program, the system shall record transaction 'CU00' and program 'COUSR00C' as the caller, reset the program context to 0, and send the operator to the sign-on program if no target is set. (rules USPM-BR-038)
2. GIVEN Key pressed: PF3 WHEN the User List processes these inputs THEN COADM01C receives the session showing it came from 'CU00' / 'COUSR00C' with context 0. (USPM-C02-AC-18; USPM-BR-038)
