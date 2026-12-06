# Requirements: Main menu routing (SOAA-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Technical · System Operations and Application Administration · runs as online · risk high

## Introduction

The Main Menu is the home screen for a signed-on user. It lists the 11 business functions, from Account View to Pending Authorization View, and takes the user to the one they choose. It must never show the menu without a signed-on session, never let a regular user into an admin-only option, and must say clearly when the Pending Authorization View is not installed.

**User story:** As a signed-on user, I want to choose a business function from the Main Menu, so that I am taken to the function I need.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SOAA-C02-N-01**: The system shall show the Main Menu only to a signed-on user. Anyone arriving without a session is sent to the sign-on screen. (restates SOAA-REQ-F-009)
- **SOAA-C02-N-02**: The system shall open the Main Menu without a message, listing its 11 options as two-digit number, '. ' and name, from '01. Account View' to '11. Pending Authorization View'. (restates SOAA-REQ-F-010, SOAA-REQ-F-011)
- **SOAA-C02-N-03**: The system shall let the user choose a function by its option number. Blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 11 is refused with 'Please enter a valid option number...'. (restates SOAA-REQ-F-012, SOAA-REQ-F-013, SOAA-REQ-F-016)
- **SOAA-C02-N-04**: The system shall let the user leave the Main Menu and return to the sign-on screen. (restates SOAA-REQ-F-014)
- **SOAA-C02-N-05**: The system shall refuse any action on the Main Menu other than choosing an option or leaving, with the message 'Invalid key pressed. Please see below...'. (restates SOAA-REQ-F-015)
- **SOAA-C02-N-06**: The system shall refuse an admin-only option to a regular user (user type 'U') with 'No access - Admin Only option... ' and keep them on the menu. (restates SOAA-REQ-F-017)
- **SOAA-C02-N-07**: The system shall take the user to the function they chose, including the Pending Authorization View when it is installed, starting it afresh and remembering the Main Menu as where the user came from. (restates SOAA-REQ-F-018, SOAA-REQ-F-019)
- **SOAA-C02-N-08**: When the Pending Authorization View is not installed, the system shall keep the user on the Main Menu with the message 'This option Pending Authorization View is not installed...' shown as an error. (restates SOAA-REQ-F-020)

## Requirements

### Requirement 1: SOAA-REQ-F-009 (legacy interaction)

**Business need (SOAA-C02-N-01):** The system shall show the Main Menu only to a signed-on user. Anyone arriving without a session is sent to the sign-on screen.

**As built today:** If the Main Menu is started without any session context (no data passed from a previous screen), then the system shall transfer the user to the sign-on screen (COSGN00C) instead of showing the menu.

#### Acceptance criteria

1. If the Main Menu is started without any session context (no data passed from a previous screen), then the system shall transfer the user to the sign-on screen (COSGN00C) instead of showing the menu. (rules SOAA-BR-010)
2. GIVEN A visitor with no signed-on session WHEN They try to open the Main Menu directly THEN They are taken to the sign-on screen and the Main Menu is not shown (SOAA-C02-AC-10; SOAA-BR-010)

### Requirement 2: SOAA-REQ-F-010 (formatting)

**Business need (SOAA-C02-N-02):** The system shall open the Main Menu without a message, listing its 11 options as two-digit number, '. ' and name, from '01. Account View' to '11. Pending Authorization View'.

**As built today:** When the Main Menu is reached with session context and is not being re-entered (program context not 1), the system shall mark the context as re-entered, clear any message, display the main menu with its options and wait for input under transaction CM00.

#### Acceptance criteria

1. When the Main Menu is reached with session context and is not being re-entered (program context not 1), the system shall mark the context as re-entered, clear any message, display the main menu with its options and wait for input under transaction CM00. (rules SOAA-BR-011)
2. GIVEN arriving from: sign-on as a regular user (type 'U'); program context: 0 WHEN the Main Menu processes these inputs THEN The main menu is shown with no message; the next key press is handled by transaction CM00 with context 1. (SOAA-C02-AC-01; SOAA-BR-011) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: SOAA-REQ-F-011 (formatting)

**Business need (SOAA-C02-N-02):** The system shall open the Main Menu without a message, listing its 11 options as two-digit number, '. ' and name, from '01. Account View' to '11. Pending Authorization View'.

**As built today:** The system shall list the Main Menu's 11 options, each as its two-digit number, '. ' and its name, from '01. Account View' to '11. Pending Authorization View'.

#### Acceptance criteria

1. The system shall list the Main Menu's 11 options, each as its two-digit number, '. ' and its name, from '01. Account View' to '11. Pending Authorization View'. (rules SOAA-BR-012)
2. GIVEN A signed-on user WHEN The Main Menu is displayed THEN It lists exactly 11 options, each written as two-digit number, '. ' and name, the first being '01. Account View' and the last '11. Pending Authorization View' (SOAA-C02-AC-11; SOAA-BR-012)

### Requirement 4: SOAA-REQ-F-012 (legacy interaction)

**Business need (SOAA-C02-N-03):** The system shall let the user choose a function by its option number. Blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 11 is refused with 'Please enter a valid option number...'.

**As built today:** When the user presses Enter on the main menu, the system shall process the option number entered.

#### Acceptance criteria

1. When the user presses Enter on the main menu, the system shall process the option number entered. (rules SOAA-BR-013)
2. GIVEN A signed-on user on the Main Menu who has entered option 1 WHEN They submit the menu THEN The entered number is processed as the menu selection and the user is not left on an unchanged menu (SOAA-C02-AC-12; SOAA-BR-013)

### Requirement 5: SOAA-REQ-F-013 (design note)

**Business need (SOAA-C02-N-03):** The system shall let the user choose a function by its option number. Blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 11 is refused with 'Please enter a valid option number...'.

**As built today:** When the user submits an option with Enter, the system shall ignore trailing blanks, right-align the entry, fill blank positions with '0', read it as a two-digit option number and show that number back in the option field.

#### Acceptance criteria

1. When the user submits an option with Enter, the system shall ignore trailing blanks, right-align the entry, fill blank positions with '0', read it as a two-digit option number and show that number back in the option field. (rules SOAA-BR-014)
2. GIVEN option entered: '6 ' WHEN the Main Menu processes these inputs THEN The option is read as 06 and '06' is shown in the option field. (SOAA-C02-AC-02; SOAA-BR-014) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN option entered: ' ' WHEN the Main Menu processes these inputs THEN The option is read as 00 (then rejected as not a valid option). (SOAA-C02-AC-03; SOAA-BR-014) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: SOAA-REQ-F-014 (legacy interaction)

**Business need (SOAA-C02-N-04):** The system shall let the user leave the Main Menu and return to the sign-on screen.

**As built today:** When the user presses PF3 on the main menu, the system shall return the user to the sign-on screen (COSGN00C).

#### Acceptance criteria

1. When the user presses PF3 on the main menu, the system shall return the user to the sign-on screen (COSGN00C). (rules SOAA-BR-015)
2. GIVEN A signed-on user on the Main Menu WHEN They choose the Exit / Sign off control THEN They are returned to the sign-on screen (SOAA-C02-AC-13; SOAA-BR-015)

### Requirement 7: SOAA-REQ-F-015 (legacy interaction)

**Business need (SOAA-C02-N-05):** The system shall refuse any action on the Main Menu other than choosing an option or leaving, with the message 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses any key other than Enter or PF3 on the main menu, then the system shall redisplay the menu with the message 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 8: SOAA-REQ-F-016 (business rule)

**Business need (SOAA-C02-N-03):** The system shall let the user choose a function by its option number. Blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 11 is refused with 'Please enter a valid option number...'.

**As built today:** If the option number is not numeric, is greater than the option count (11), or is zero, then the system shall flag the error and redisplay the menu with 'Please enter a valid option number...'.

#### Acceptance criteria

1. If the option number is not numeric, is greater than the option count (11), or is zero, then the system shall flag the error and redisplay the menu with 'Please enter a valid option number...'. (rules SOAA-BR-017)
2. GIVEN User type: U; Option entered: 12 WHEN the Menu Option Selection processes these inputs THEN The main menu is shown again with 'Please enter a valid option number...' and no program is started. (SOAA-C02-AC-04; SOAA-BR-017) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN User type: U; Option entered: 0 WHEN the Menu Option Selection processes these inputs THEN The main menu is shown again with 'Please enter a valid option number...'. (SOAA-C02-AC-05; SOAA-BR-017) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: SOAA-REQ-F-017 (historical artifact)

**Business need (SOAA-C02-N-06):** The system shall refuse an admin-only option to a regular user (user type 'U') with 'No access - Admin Only option... ' and keep them on the menu.

**As built today:** If a regular user ('U') selects an option whose user type is 'A', then the system shall deny access, flag the error and redisplay the menu with 'No access - Admin Only option... '.

#### Acceptance criteria

1. If a regular user ('U') selects an option whose user type is 'A', then the system shall deny access, flag the error and redisplay the menu with 'No access - Admin Only option... '. (rules SOAA-BR-018)
2. GIVEN User type: U; Option user type in menu table: A (no such option exists today) WHEN the Menu Access Control processes these inputs THEN The menu would be shown again with 'No access - Admin Only option... ' and no program would be started. (SOAA-C02-AC-06; SOAA-BR-018)

### Requirement 10: SOAA-REQ-F-018 (business rule)

**Business need (SOAA-C02-N-07):** The system shall take the user to the function they chose, including the Pending Authorization View when it is installed, starting it afresh and remembering the Main Menu as where the user came from.

**As built today:** When a user selects a valid menu option without any earlier error, and its program is neither the Pending Authorization View nor a placeholder, the system shall record the Main Menu as the origin (transaction 'CM00', program 'COMEN01C'), reset the program context to 0 and transfer the user to that option's program with the session context.

#### Acceptance criteria

1. When a user selects a valid menu option without any earlier error, and its program is neither the Pending Authorization View nor a placeholder, the system shall record the Main Menu as the origin (transaction 'CM00', program 'COMEN01C'), reset the program context to 0 and transfer the user to that option's program with the session context. (rules SOAA-BR-019)
2. GIVEN option: 6; user type: U WHEN the Main Menu processes these inputs THEN The Transaction List program COTRN00C starts as a first entry (context 0), with origin CM00 / COMEN01C. (SOAA-C02-AC-07; SOAA-BR-019)
3. GIVEN option: 1 WHEN the Main Menu processes these inputs THEN The Account View program COACTVWC starts. (SOAA-C02-AC-08; SOAA-BR-019)

### Requirement 11: SOAA-REQ-F-019 (business rule)

**Business need (SOAA-C02-N-07):** The system shall take the user to the function they chose, including the Pending Authorization View when it is installed, starting it afresh and remembering the Main Menu as where the user came from.

**As built today:** When a user selects option 11 'Pending Authorization View' without any earlier error, while the program COPAUS0C is installed in the region, the system shall transfer the user to the Pending Authorization View with the session context, recording the menu (CM00, COMEN01C) as the origin.

#### Acceptance criteria

1. When a user selects option 11 'Pending Authorization View' without any earlier error, while the program COPAUS0C is installed in the region, the system shall transfer the user to the Pending Authorization View with the session context, recording the menu (CM00, COMEN01C) as the origin. (rules SOAA-BR-020)
2. GIVEN option: 11; COPAUS0C installed: yes WHEN the Main Menu processes these inputs THEN The Pending Authorization View screen is shown. (SOAA-C02-AC-09; SOAA-BR-020)

### Requirement 12: SOAA-REQ-F-020 (error handling)

**Business need (SOAA-C02-N-08):** When the Pending Authorization View is not installed, the system shall keep the user on the Main Menu with the message 'This option Pending Authorization View is not installed...' shown as an error.

**As built today:** If a user selects option 11 'Pending Authorization View' and the program COPAUS0C is not installed, then the system shall stay on the menu and show in red 'This option Pending Authorization View is not installed...'.

#### Acceptance criteria

1. If a user selects option 11 'Pending Authorization View' and the program COPAUS0C is not installed, then the system shall stay on the menu and show in red 'This option Pending Authorization View is not installed...'. (rules SOAA-BR-021)
2. GIVEN A signed-on user on the Main Menu and the Pending Authorization View is not installed WHEN They choose option 11 THEN They stay on the Main Menu and the error message 'This option Pending Authorization View is not installed...' is shown (SOAA-C02-AC-14; SOAA-BR-021)
