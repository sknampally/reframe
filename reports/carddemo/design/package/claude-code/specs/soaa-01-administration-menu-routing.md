# Administration menu routing (SOAA-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Technical · System Operations and Application Administration · runs as online · risk high

## Introduction

The Administration menu is where an administrator chooses one of six administration functions: user maintenance or transaction-type maintenance. It must take the administrator to the exact function whose number they chose. It must refuse numbers outside 1–6 and say plainly when a function is not installed. It must never let a regular user reach these functions.

**User story:** As an administrator, I want to choose an administration function from the Admin Menu, so that I can reach user and transaction-type maintenance.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SOAA-C01-N-01**: The system shall open the Administration menu with no option entered and no message, showing its title, the current date and time and the list of administration options. (restates SOAA-REQ-F-001)
- **SOAA-C01-N-02**: The system shall let the administrator choose an administration function by its option number. Leading or trailing blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 6 is refused with 'Please enter a valid option number...' and the administrator stays on the menu. (restates SOAA-REQ-F-002, SOAA-REQ-F-003, SOAA-REQ-F-004)
- **SOAA-C01-N-03**: The system shall refuse any action on the Administration menu other than choosing an option or leaving, with the message 'Invalid key pressed. Please see below...'. (restates SOAA-REQ-F-005)
- **SOAA-C01-N-04**: The system shall take the administrator to the chosen user or transaction-type maintenance function (options 1 to 6), starting it afresh and remembering the Administration menu as where the administrator came from. (restates SOAA-REQ-F-006)
- **SOAA-C01-N-05**: When the chosen function is not installed, the system shall keep the administrator on the Administration menu with the message 'This option is not installed ...'. (restates SOAA-REQ-F-007, SOAA-REQ-F-008)
- **SOAA-C01-N-06**: The system shall allow only administrators (user type 'A') to reach the Administration menu and its user and transaction-type maintenance, and shall keep regular users (user type 'U') out. (restates SOAA-REQ-N-001)

## Requirements

### Requirement 1: SOAA-REQ-F-001 (legacy interaction)

**Business need (SOAA-C01-N-01):** The system shall open the Administration menu with no option entered and no message, showing its title, the current date and time and the list of administration options.

**As built today:** When the Admin Menu is entered from another program with session context for the first time (not a re-entry), the system shall mark the session as re-entering and display the menu with empty input and no message, showing the title, current date and time, and the list of admin options.

#### Acceptance criteria

1. When the Admin Menu is entered from another program with session context for the first time (not a re-entry), the system shall mark the session as re-entering and display the menu with empty input and no message, showing the title, current date and time, and the list of admin options. (rules SOAA-BR-001)
2. GIVEN A signed-on administrator who has not yet opened the Administration menu in this visit WHEN They open the Administration menu from another screen THEN The menu shows its title, the current date and time and the list of administration options, with the option field empty and no message (SOAA-C01-AC-14; SOAA-BR-001)

### Requirement 2: SOAA-REQ-F-002 (design note)

**Business need (SOAA-C01-N-02):** The system shall let the administrator choose an administration function by its option number. Leading or trailing blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 6 is refused with 'Please enter a valid option number...' and the administrator stays on the menu.

**As built today:** When the operator presses Enter on the Admin Menu after it has been displayed, the system shall read the option entered on the screen and process it as a menu selection.

#### Acceptance criteria

1. When the operator presses Enter on the Admin Menu after it has been displayed, the system shall read the option entered on the screen and process it as a menu selection. (rules SOAA-BR-002)
2. GIVEN Menu already shown: yes; Key pressed: Enter; Option entered: 2 WHEN the Admin Menu processes these inputs THEN The option is processed and control passes to the User Add program (COUSR01C). (SOAA-C01-AC-01; SOAA-BR-002) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: SOAA-REQ-F-003 (design note)

**Business need (SOAA-C01-N-02):** The system shall let the administrator choose an administration function by its option number. Leading or trailing blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 6 is refused with 'Please enter a valid option number...' and the administrator stays on the menu.

**As built today:** When the operator submits an option with Enter, the system shall ignore trailing blanks, right-align the entry in two digits with blanks turned into '0', treat it as the option number, and show that number back in the option field.

#### Acceptance criteria

1. When the operator submits an option with Enter, the system shall ignore trailing blanks, right-align the entry in two digits with blanks turned into '0', treat it as the option number, and show that number back in the option field. (rules SOAA-BR-003)
2. GIVEN Option entered: 3 (followed by a blank) WHEN the Admin Menu processes these inputs THEN The option is read as 03 and shown back as 03. (SOAA-C01-AC-02; SOAA-BR-003) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Option entered: (blank) WHEN the Admin Menu processes these inputs THEN The option is read as 00 and fails the valid-option check. (SOAA-C01-AC-03; SOAA-BR-003) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: SOAA-REQ-F-004 (business rule)

**Business need (SOAA-C01-N-02):** The system shall let the administrator choose an administration function by its option number. Leading or trailing blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 6 is refused with 'Please enter a valid option number...' and the administrator stays on the menu.

**As built today:** If the option entered is not a number, is zero, or is greater than the number of admin options (6), then the system shall redisplay the Admin Menu with the message 'Please enter a valid option number...' and not transfer anywhere.

#### Acceptance criteria

1. If the option entered is not a number, is zero, or is greater than the number of admin options (6), then the system shall redisplay the Admin Menu with the message 'Please enter a valid option number...' and not transfer anywhere. (rules SOAA-BR-004)
2. GIVEN Option entered: 7 WHEN the Admin Menu processes these inputs THEN Menu redisplayed with 'Please enter a valid option number...'. (SOAA-C01-AC-04; SOAA-BR-004) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Option entered: (blank) WHEN the Admin Menu processes these inputs THEN Blank becomes 00, which is zero, so 'Please enter a valid option number...' is shown. (SOAA-C01-AC-05; SOAA-BR-004) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Option entered: A WHEN the Admin Menu processes these inputs THEN Not numeric, so 'Please enter a valid option number...' is shown. (SOAA-C01-AC-06; SOAA-BR-004) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: SOAA-REQ-F-005 (legacy interaction)

**Business need (SOAA-C01-N-03):** The system shall refuse any action on the Administration menu other than choosing an option or leaving, with the message 'Invalid key pressed. Please see below...'.

**As built today:** If the operator presses any key other than Enter or PF3 on the Admin Menu, then the system shall redisplay the menu with the message 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 6: SOAA-REQ-F-006 (business rule)

**Business need (SOAA-C01-N-04):** The system shall take the administrator to the chosen user or transaction-type maintenance function (options 1 to 6), starting it afresh and remembering the Administration menu as where the administrator came from.

**As built today:** When a valid option is selected, the system shall transfer control to that option's program (1 'COUSR00C', 2 'COUSR01C', 3 'COUSR02C', 4 'COUSR03C', 5 'COTRTLIC', 6 'COTRTUPC'), passing the session context with the Admin Menu (CA00, COADM01C) recorded as where the user came from and the program context reset to zero.

#### Acceptance criteria

1. When a valid option is selected, the system shall transfer control to that option's program (1 'COUSR00C', 2 'COUSR01C', 3 'COUSR02C', 4 'COUSR03C', 5 'COTRTLIC', 6 'COTRTUPC'), passing the session context with the Admin Menu (CA00, COADM01C) recorded as where the user came from and the program context reset to zero. (rules SOAA-BR-006)
2. GIVEN Option entered: 4 WHEN the Admin Menu processes these inputs THEN Control passes to User Delete (COUSR03C) with 'COADM01C' as the calling program and 'CA00' as the calling transaction. (SOAA-C01-AC-07; SOAA-BR-006)
3. GIVEN Option entered: 1 WHEN the Admin Menu processes these inputs THEN Control passes to User List (COUSR00C). (SOAA-C01-AC-08; SOAA-BR-006)

### Requirement 7: SOAA-REQ-F-007 (error handling)

**Business need (SOAA-C01-N-05):** When the chosen function is not installed, the system shall keep the administrator on the Administration menu with the message 'This option is not installed ...'.

**As built today:** If an administrator picks a valid option whose program is not defined in the CICS region (in practice options 5 or 6, whose Db2 programs COTRTLIC and COTRTUPC come from an optional add-on), then the system shall redisplay the Admin Menu with the green message 'This option is not installed ...' and wait for the next entry under transaction CA00.

#### Acceptance criteria

1. If an administrator picks a valid option whose program is not defined in the CICS region (in practice options 5 or 6, whose Db2 programs COTRTLIC and COTRTUPC come from an optional add-on), then the system shall redisplay the Admin Menu with the green message 'This option is not installed ...' and wait for the next entry under transaction CA00. (rules SOAA-BR-007)
2. GIVEN Option entered: 6; Program COTRTUPC defined in region: yes WHEN the Admin Menu processes these inputs THEN Control passes to the Transaction Type Maintenance program; no message. (SOAA-C01-AC-09; SOAA-BR-007)

### Requirement 8: SOAA-REQ-F-008 (historical artifact)

**Business need (SOAA-C01-N-05):** When the chosen function is not installed, the system shall keep the administrator on the Administration menu with the message 'This option is not installed ...'.

**As built today:** When a valid option's program name begins with 'DUMMY', the system shall redisplay the Admin Menu with the green message 'This option is not installed ...' instead of transferring (no option in today's admin option table has such a name).

#### Acceptance criteria

1. When a valid option's program name begins with 'DUMMY', the system shall redisplay the Admin Menu with the green message 'This option is not installed ...' instead of transferring (no option in today's admin option table has such a name). (rules SOAA-BR-008)
2. GIVEN Option entered: 1; Option program: COUSR00C WHEN the Admin Menu processes these inputs THEN The DUMMY check does not apply; control passes to the User List program. (SOAA-C01-AC-10; SOAA-BR-008)

### Requirement 9: SOAA-REQ-N-001 (business rule)

**Business need (SOAA-C01-N-06):** The system shall allow only administrators (user type 'A') to reach the Administration menu and its user and transaction-type maintenance, and shall keep regular users (user type 'U') out.

**As built today:** The system shall show the Admin Menu and allow user and transaction-type maintenance to whoever arrives with session context, without checking that the user type is admin ('A'), relying only on the sign-on step's routing of admin users to keep regular users ('U') out.

#### Acceptance criteria

1. The system shall show the Admin Menu and allow user and transaction-type maintenance to whoever arrives with session context, without checking that the user type is admin ('A'), relying only on the sign-on step's routing of admin users to keep regular users ('U') out. (rules SOAA-BR-009)
2. GIVEN User type in session context: U; Arrives at: Admin Menu (CA00) with session context WHEN the Admin Menu processes these inputs THEN The Admin Menu is shown and options 1 to 6 can be selected; no access error is given. (SOAA-C01-AC-11; SOAA-BR-009)
3. GIVEN User type: A; Signs on: yes WHEN the Admin Menu processes these inputs THEN Sign-on sends the user to the Admin Menu (COADM01C). (SOAA-C01-AC-12; SOAA-BR-009)
4. GIVEN User type: U; Signs on: yes WHEN the Admin Menu processes these inputs THEN Sign-on sends the user to the regular Main Menu (COMEN01C), not the Admin Menu. (SOAA-C01-AC-13; SOAA-BR-009)

## Screens and components

### Administration (S-ADMIN-HOME)

Administrator's starting page: open user and transaction-type maintenance directly, replacing the numbered Admin Menu. Header, date, time and sign-out come from the shared S-APP-SHELL.

Prototype: `ui-reference/index.html#/S-ADMIN-HOME`. Replaces the legacy screens COADM1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Administration | section | The six admin functions as links grouped by Users and Transaction types, instead of a numbered list with a typed option number |  |  | SOAA-REQ-F-001, SOAA-REQ-F-002 |
| Users | link | Admin function 1 User List |  | S-USER-LIST | SOAA-REQ-F-003, SOAA-REQ-F-004, SOAA-REQ-F-006 |
| Add user | link | Admin function 2 User Add |  | S-USER-ADD | SOAA-REQ-F-006 |
| Edit user | link | Admin function 3 User Update; opens Edit user (users are usually picked from the Users list row action) |  | S-USER-EDIT | SOAA-REQ-F-006 |
| Delete user | link | Admin function 4 User Delete; deleting is a row action on the Users list, which replaces the delete screen |  | S-USER-LIST | SOAA-REQ-F-006 |
| Transaction types | link | Admin function 5 Transaction Type List; shown disabled with the reason 'This option is not installed' when the optional add-on is not installed |  | S-TRAN-TYPE-LIST | SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008 |
| Maintain transaction type | link | Admin function 6 Transaction Type Maintenance; shown disabled with the reason 'This option is not installed' when the optional add-on is not installed |  | S-TRAN-TYPE-EDIT | SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008 |
| Admin menu message | message | Error or information message, announced to screen readers | A function not in the list shows 'Please enter a valid option number...' as 'That function is not available - choose one of the functions listed.'; a function that is not installed shows 'This option is not installed ...'; a key with no action shows 'Invalid key pressed. Please see below...' as 'That key has no action here - use a link or the shortcuts shown.' |  | SOAA-REQ-F-004, SOAA-REQ-F-005, SOAA-REQ-F-007, SOAA-REQ-F-008 |
| Access | display | Legacy relied only on sign-in routing (no admin-type check); the page is offered only to administrators through S-APP-SHELL/nav, and a session without one goes to Sign in |  | S-SIGN-IN | SOAA-REQ-N-001 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- SOAA-BR-001 Show administrator menu on first entry: session plumbing.
- SOAA-BR-005 Reject unsupported key on menu: an unsupported key.

## Data models

- COADM02Y (working storage of COADM01C): see data-contracts.md.
- COCOM01Y (working storage of COADM01C): see data-contracts.md.
- COTTL01Y (working storage of COADM01C): see data-contracts.md.
- CSDAT01Y (working storage of COADM01C): see data-contracts.md.
- CSMSG01Y (working storage of COADM01C): see data-contracts.md.
- CSUSR01Y (working storage of COADM01C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SOAA-BR-001 | Show administrator menu on first entry | legacy interaction | WHEN the Admin Menu is entered from another program with session context for the first time (not a re-entry), THE Admin Menu SHALL mark the session as re-entering and display the menu with empty input and no message, showing the title, current date and time, and the list of admin options. | medium | app/cbl/COADM01C.cbl:81-84, app/cbl/COADM01C.cbl:89-94, app/cbl/COADM01C.cbl:175-187, app/cbl/COADM01C.cbl:229-266 |
| SOAA-BR-002 | Process option on Enter at re-entry | design note | WHEN the operator presses Enter on the Admin Menu after it has been displayed, THE Admin Menu SHALL read the option entered on the screen and process it as a menu selection. | medium | app/cbl/COADM01C.cbl:91, app/cbl/COADM01C.cbl:95-99, app/cbl/COADM01C.cbl:192-200 |
| SOAA-BR-003 | Normalize entered option number | design note | WHEN the operator submits an option with Enter, THE Admin Menu SHALL ignore trailing blanks, right-align the entry in two digits with blanks turned into '0', treat it as the option number, and show that number back in the option field. | medium | app/cbl/COADM01C.cbl:121-129, app/cbl/COADM01C.cbl:44-45 |
| SOAA-BR-004 | Reject invalid option number | business rule | WHEN the option entered is not a number, is zero, or is greater than the number of admin options (6), THE Admin Menu SHALL redisplay the menu with the message 'Please enter a valid option number...' and not transfer anywhere. | medium | app/cbl/COADM01C.cbl:131-138, app/cbl/COADM01C.cbl:140, app/cpy/COADM02Y.cpy:22 |
| SOAA-BR-005 | Reject unsupported key on menu | legacy interaction | WHEN the operator presses any key other than Enter or PF3 on the Admin Menu, THE Admin Menu SHALL redisplay the menu with the message 'Invalid key pressed. Please see below...'. | medium | app/cbl/COADM01C.cbl:97-107, app/cpy/CSMSG01Y.cpy:20-21 |
| SOAA-BR-006 | Transfer to selected administration function | business rule | WHEN a valid option is selected, THE Admin Menu SHALL transfer control to that option's program (1 'COUSR00C', 2 'COUSR01C', 3 'COUSR02C', 4 'COUSR03C', 5 'COTRTLIC', 6 'COTRTUPC'), passing the session context with the Admin Menu (CA00, COADM01C) recorded as where the user came from and the program context reset to zero. | medium | app/cbl/COADM01C.cbl:140-149, app/cpy/COADM02Y.cpy:26-49 |
| SOAA-BR-007 | Admin Menu handling of placeholder or missing programs | error handling | WHEN an administrator picks a valid option whose program is not defined in the CICS region (in practice options 5 or 6, whose Db2 programs COTRTLIC and COTRTUPC come from an optional add-on), THE Admin Menu SHALL redisplay the menu with the green message 'This option is not installed ...' and wait for the next entry under transaction CA00. | high | app/cbl/COADM01C.cbl:77-79, app/cbl/COADM01C.cbl:140-158, app/cbl/COADM01C.cbl:270-283, app/cpy/COADM02Y.cpy:22-49 |
| SOAA-BR-008 | Report uninstalled placeholder option | historical artifact | WHEN a valid option's program name begins with 'DUMMY', THE Admin Menu SHALL redisplay the menu with the green message 'This option is not installed ...' instead of transferring; no option in today's admin option table has such a name, so this never happens. | high | app/cbl/COADM01C.cbl:77-79, app/cbl/COADM01C.cbl:140-158, app/cbl/COADM01C.cbl:270-283, app/cpy/COADM02Y.cpy:22-49 |
| SOAA-BR-009 | Admin Menu does not check the user's type | business rule | THE Admin Menu SHALL show the menu and allow user and transaction-type maintenance to whoever arrives with session context, without checking that the user type is admin ('A'); only the sign-on step's routing of admin users here keeps regular users ('U') out. | medium | app/cbl/COADM01C.cbl:86-114, app/cbl/COADM01C.cbl:140-149, app/cbl/COSGN00C.cbl:226-238, app/cbl/COMEN01C.cbl:136-137 |

### Worked examples

- SOAA-BR-001: Arrived from = Sign-on (COSGN00C) as an admin user; Re-entry flag = not set → The Admin Menu is shown with options 1 to 6 listed and a blank option field and message line.
- SOAA-BR-002: Menu already shown = yes; Key pressed = Enter; Option entered = 2 → The option is processed and control passes to the User Add program (COUSR01C).
- SOAA-BR-003: Option entered = 3 (followed by a blank) → The option is read as 03 and shown back as 03.
- SOAA-BR-003: Option entered = (blank) → The option is read as 00 and fails the valid-option check.
- SOAA-BR-004: Option entered = 7 → Menu redisplayed with 'Please enter a valid option number...'.
- SOAA-BR-004: Option entered = (blank) → Blank becomes 00, which is zero, so 'Please enter a valid option number...' is shown.
- SOAA-BR-004: Option entered = A → Not numeric, so 'Please enter a valid option number...' is shown.
- SOAA-BR-005: Key pressed = PF5 → Menu redisplayed with 'Invalid key pressed. Please see below...'.
- SOAA-BR-005: Key pressed = PF3 → No error; the user is returned to the sign-on screen (COSGN00C).
- SOAA-BR-006: Option entered = 4 → Control passes to User Delete (COUSR03C) with 'COADM01C' as the calling program and 'CA00' as the calling transaction.
- SOAA-BR-006: Option entered = 1 → Control passes to User List (COUSR00C).
- SOAA-BR-007: Option entered = 6; Program COTRTUPC defined in region = yes → Control passes to the Transaction Type Maintenance program; no message.
- SOAA-BR-008: Option entered = 1; Option program = COUSR00C → The DUMMY check does not apply; control passes to the User List program.
- SOAA-BR-009: User type in session context = U; Arrives at = Admin Menu (CA00) with session context → The Admin Menu is shown and options 1 to 6 can be selected; no access error is given.
- SOAA-BR-009: User type = A; Signs on = yes → Sign-on sends the user to the Admin Menu (COADM01C).
- SOAA-BR-009: User type = U; Signs on = yes → Sign-on sends the user to the regular Main Menu (COMEN01C), not the Admin Menu.

## Decision tables

#### Admin Menu option selection outcome

| Option valid (numeric, 1 to 6) | Program name begins with 'DUMMY' | Program defined in the CICS region | Admin Menu response | Rule |
|---|---|---|---|---|
| No | - | - | Redisplay menu with 'Please enter a valid option number...', no transfer | SOAA-BR-004 |
| Yes | No | Yes | Transfer to the option's program with origin CA00/COADM01C and program context 0 | SOAA-BR-006 |
| Yes | No | No | Redisplay menu with green 'This option is not installed ...' under CA00 | SOAA-BR-007 |
| Yes | Yes | - | Redisplay menu with green 'This option is not installed ...' | SOAA-BR-008 |

#### Admin Menu key handling

| Key pressed | Admin Menu response | Rule |
|---|---|---|
| Enter | Read and process the option entered | SOAA-BR-002 |
| Any key other than Enter or PF3 | Redisplay menu with 'Invalid key pressed. Please see below...' | SOAA-BR-005 |
| PF3 | **Gap:** No rule says what the Admin Menu does when PF3 is pressed; R3 only excludes it from the invalid-key handling. | |


## Design notes

- SOAA-BR-002: The menu screen needs a submit action that sends the entered option to the server as a menu selection. The first display of the menu must be told apart from a submission, so that opening the menu never acts as a selection.
- SOAA-BR-003: Trim the entered option, read it as an integer and show it back as two digits (for example '1' becomes '01'). Do this before checking it against the range 1–6; a numeric input or a list of options can replace this padding in the new screen.

## Open questions

- SME-080: What should happen when an operator presses PF3 on the administrator menu: go back to the previous menu, or sign off? (Business analyst) On SOAA-BR-004, SOAA-BR-002, SOAA-BR-005, SOAA-BR-001, SOAA-BR-006, SOAA-BR-003, SOAA-BR-008.
- SME-081: How should the administrator menu behave when it is opened without coming from another screen (no caller context)? (Business analyst) On SOAA-BR-004, SOAA-BR-002, SOAA-BR-005, SOAA-BR-001, SOAA-BR-006, SOAA-BR-003, SOAA-BR-008.
- SME-082: If an option on the administrator menu points to a function that cannot be reached, what should the system do, and what message should the operator see? (Application architect) On SOAA-BR-004, SOAA-BR-002, SOAA-BR-005, SOAA-BR-001, SOAA-BR-006, SOAA-BR-003, SOAA-BR-008.
- SME-083: Should the administrator menu turn away users who are not administrators, or is routing at sign-on the only intended access control? Could a regular user open the admin menu (transaction CA00) directly? (Security officer) On SOAA-BR-009.
- DEF-101: Confirm this is deliberate: The 'DUMMY' placeholder check can never be true with the current option table, and both paths build the message with the option name commented out, so the user is not told which option is missing. (Subject-matter expert) On SOAA-BR-007, SOAA-BR-008.
- DEF-174: Is this intended? The Admin Menu does not recheck that the user is an admin before offering security (user) and transaction-type maintenance, unlike the regular menu, which blocks admin-only options for type 'U' users. (Subject-matter expert) On SOAA-BR-009.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (14 in all).
