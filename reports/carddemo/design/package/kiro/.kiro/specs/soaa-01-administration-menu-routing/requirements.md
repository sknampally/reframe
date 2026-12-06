# Requirements: Administration menu routing (SOAA-C01)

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
