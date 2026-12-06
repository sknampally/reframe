# Feature specification: Main menu routing

**Feature:** SOAA-C02 · System Operations and Application Administration · Technical

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (SOAA-C02)

As a signed-on user, I want to choose a business function from the Main Menu, so that I am taken to the function I need.

The Main Menu is the home screen for a signed-on user. It lists the 11 business functions, from Account View to Pending Authorization View, and takes the user to the one they choose. It must never show the menu without a signed-on session, never let a regular user into an admin-only option, and must say clearly when the Pending Authorization View is not installed.

**Acceptance scenarios:**

1. **Given** arriving from: sign-on as a regular user (type 'U'); program context: 0, **when** the Main Menu processes these inputs, **then** The main menu is shown with no message; the next key press is handled by transaction CM00 with context 1. (SOAA-C02-AC-01)
2. **Given** option entered: '6 ', **when** the Main Menu processes these inputs, **then** The option is read as 06 and '06' is shown in the option field. (SOAA-C02-AC-02)
3. **Given** option entered: ' ', **when** the Main Menu processes these inputs, **then** The option is read as 00 (then rejected as not a valid option). (SOAA-C02-AC-03)
4. **Given** User type: U; Option entered: 12, **when** the Menu Option Selection processes these inputs, **then** The main menu is shown again with 'Please enter a valid option number...' and no program is started. (SOAA-C02-AC-04)
5. **Given** User type: U; Option entered: 0, **when** the Menu Option Selection processes these inputs, **then** The main menu is shown again with 'Please enter a valid option number...'. (SOAA-C02-AC-05)
6. **Given** User type: U; Option user type in menu table: A (no such option exists today), **when** the Menu Access Control processes these inputs, **then** The menu would be shown again with 'No access - Admin Only option... ' and no program would be started. (SOAA-C02-AC-06)
7. **Given** option: 6; user type: U, **when** the Main Menu processes these inputs, **then** The Transaction List program COTRN00C starts as a first entry (context 0), with origin CM00 / COMEN01C. (SOAA-C02-AC-07)
8. **Given** option: 1, **when** the Main Menu processes these inputs, **then** The Account View program COACTVWC starts. (SOAA-C02-AC-08)
9. **Given** option: 11; COPAUS0C installed: yes, **when** the Main Menu processes these inputs, **then** The Pending Authorization View screen is shown. (SOAA-C02-AC-09)
10. **Given** A visitor with no signed-on session, **when** They try to open the Main Menu directly, **then** They are taken to the sign-on screen and the Main Menu is not shown (SOAA-C02-AC-10)
11. **Given** A signed-on user, **when** The Main Menu is displayed, **then** It lists exactly 11 options, each written as two-digit number, '. ' and name, the first being '01. Account View' and the last '11. Pending Authorization View' (SOAA-C02-AC-11)
12. **Given** A signed-on user on the Main Menu who has entered option 1, **when** They submit the menu, **then** The entered number is processed as the menu selection and the user is not left on an unchanged menu (SOAA-C02-AC-12)
13. **Given** A signed-on user on the Main Menu, **when** They choose the Exit / Sign off control, **then** They are returned to the sign-on screen (SOAA-C02-AC-13)
14. **Given** A signed-on user on the Main Menu and the Pending Authorization View is not installed, **when** They choose option 11, **then** They stay on the Main Menu and the error message 'This option Pending Authorization View is not installed...' is shown (SOAA-C02-AC-14)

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

### Functional requirements

- **SOAA-REQ-F-009** (legacy interaction): The system shall show the Main Menu only to a signed-on user. Anyone arriving without a session is sent to the sign-on screen. *As built today:* If the Main Menu is started without any session context (no data passed from a previous screen), then the system shall transfer the user to the sign-on screen (COSGN00C) instead of showing the menu. Rules: SOAA-BR-010.
- **SOAA-REQ-F-010** (formatting): The system shall open the Main Menu without a message, listing its 11 options as two-digit number, '. ' and name, from '01. Account View' to '11. Pending Authorization View'. *As built today:* When the Main Menu is reached with session context and is not being re-entered (program context not 1), the system shall mark the context as re-entered, clear any message, display the main menu with its options and wait for input under transaction CM00. Rules: SOAA-BR-011.
- **SOAA-REQ-F-011** (formatting): The system shall open the Main Menu without a message, listing its 11 options as two-digit number, '. ' and name, from '01. Account View' to '11. Pending Authorization View'. *As built today:* The system shall list the Main Menu's 11 options, each as its two-digit number, '. ' and its name, from '01. Account View' to '11. Pending Authorization View'. Rules: SOAA-BR-012.
- **SOAA-REQ-F-012** (legacy interaction): The system shall let the user choose a function by its option number. Blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 11 is refused with 'Please enter a valid option number...'. *As built today:* When the user presses Enter on the main menu, the system shall process the option number entered. Rules: SOAA-BR-013.
- **SOAA-REQ-F-013** (design note): The system shall let the user choose a function by its option number. Blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 11 is refused with 'Please enter a valid option number...'. *As built today:* When the user submits an option with Enter, the system shall ignore trailing blanks, right-align the entry, fill blank positions with '0', read it as a two-digit option number and show that number back in the option field. Rules: SOAA-BR-014.
- **SOAA-REQ-F-014** (legacy interaction): The system shall let the user leave the Main Menu and return to the sign-on screen. *As built today:* When the user presses PF3 on the main menu, the system shall return the user to the sign-on screen (COSGN00C). Rules: SOAA-BR-015.
- **SOAA-REQ-F-015** (legacy interaction): The system shall refuse any action on the Main Menu other than choosing an option or leaving, with the message 'Invalid key pressed. Please see below...'. *As built today:* If the user presses any key other than Enter or PF3 on the main menu, then the system shall redisplay the menu with the message 'Invalid key pressed. Please see below...'. Rules: SOAA-BR-016.
- **SOAA-REQ-F-016** (business rule): The system shall let the user choose a function by its option number. Blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 11 is refused with 'Please enter a valid option number...'. *As built today:* If the option number is not numeric, is greater than the option count (11), or is zero, then the system shall flag the error and redisplay the menu with 'Please enter a valid option number...'. Rules: SOAA-BR-017.
- **SOAA-REQ-F-017** (historical artifact): The system shall refuse an admin-only option to a regular user (user type 'U') with 'No access - Admin Only option... ' and keep them on the menu. *As built today:* If a regular user ('U') selects an option whose user type is 'A', then the system shall deny access, flag the error and redisplay the menu with 'No access - Admin Only option... '. Rules: SOAA-BR-018.
- **SOAA-REQ-F-018** (business rule): The system shall take the user to the function they chose, including the Pending Authorization View when it is installed, starting it afresh and remembering the Main Menu as where the user came from. *As built today:* When a user selects a valid menu option without any earlier error, and its program is neither the Pending Authorization View nor a placeholder, the system shall record the Main Menu as the origin (transaction 'CM00', program 'COMEN01C'), reset the program context to 0 and transfer the user to that option's program with the session context. Rules: SOAA-BR-019.
- **SOAA-REQ-F-019** (business rule): The system shall take the user to the function they chose, including the Pending Authorization View when it is installed, starting it afresh and remembering the Main Menu as where the user came from. *As built today:* When a user selects option 11 'Pending Authorization View' without any earlier error, while the program COPAUS0C is installed in the region, the system shall transfer the user to the Pending Authorization View with the session context, recording the menu (CM00, COMEN01C) as the origin. Rules: SOAA-BR-020.
- **SOAA-REQ-F-020** (error handling): When the Pending Authorization View is not installed, the system shall keep the user on the Main Menu with the message 'This option Pending Authorization View is not installed...' shown as an error. *As built today:* If a user selects option 11 'Pending Authorization View' and the program COPAUS0C is not installed, then the system shall stay on the menu and show in red 'This option Pending Authorization View is not installed...'. Rules: SOAA-BR-021.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SOAA-BR-010 | Menu screen conversation lifecycle (first entry, re-entry, exit) | legacy interaction | WHEN the Main Menu is started without any session context (no data passed from a previous screen), THE Main Menu SHALL transfer the user to the sign-on screen (COSGN00C) instead of showing the menu. | high | app/cbl/COMEN01C.cbl:75-110, app/cbl/COMEN01C.cbl:196-203, app/cpy/COCOM01Y.cpy:29-31, app/cpy/CSMSG01Y.cpy:20-21 |
| SOAA-BR-011 | Show menu on first entry | formatting | WHEN the Main Menu is reached with session context and is not being re-entered (program context not 1), THE Main Menu SHALL mark the context as re-entered, clear any message, display the main menu with its options and wait for input under transaction CM00. | high | app/cbl/COMEN01C.cbl:75-110, app/cbl/COMEN01C.cbl:196-203, app/cpy/COCOM01Y.cpy:29-31, app/cpy/CSMSG01Y.cpy:20-21 |
| SOAA-BR-012 | Compose numbered option list | formatting | THE Main Menu SHALL list its 11 options, each as its two-digit number, '. ' and its name, from '01. Account View' to '11. Pending Authorization View'. | high | app/cbl/COMEN01C.cbl:262-303, app/cpy/COMEN02Y.cpy:21-98 |
| SOAA-BR-013 | Menu screen conversation lifecycle (first entry, re-entry, exit) | legacy interaction | WHEN the user presses Enter on the main menu, THE Main Menu SHALL process the option number entered. | high | app/cbl/COMEN01C.cbl:75-110, app/cbl/COMEN01C.cbl:196-203, app/cpy/COCOM01Y.cpy:29-31, app/cpy/CSMSG01Y.cpy:20-21 |
| SOAA-BR-014 | Normalize entered option number | design note | WHEN the user submits an option with Enter, THE Main Menu SHALL ignore trailing blanks, right-align the entry, fill blank positions with '0', read it as a two-digit option number and show that number back in the option field. | medium | app/cbl/COMEN01C.cbl:115-125, app/cbl/COMEN01C.cbl:45-46 |
| SOAA-BR-015 | Menu screen conversation lifecycle (first entry, re-entry, exit) | legacy interaction | WHEN the user presses PF3 on the main menu, THE Main Menu SHALL return the user to the sign-on screen (COSGN00C). | high | app/cbl/COMEN01C.cbl:75-110, app/cbl/COMEN01C.cbl:196-203, app/cpy/COCOM01Y.cpy:29-31, app/cpy/CSMSG01Y.cpy:20-21 |
| SOAA-BR-016 | Reject unsupported key press | legacy interaction | WHEN the user presses any key other than Enter or PF3 on the main menu, THE Main Menu SHALL redisplay the menu with the message 'Invalid key pressed. Please see below...'. | high | app/cbl/COMEN01C.cbl:75-110, app/cbl/COMEN01C.cbl:196-203, app/cpy/COCOM01Y.cpy:29-31, app/cpy/CSMSG01Y.cpy:20-21 |
| SOAA-BR-017 | Reject invalid option number | business rule | IF the option number is not numeric, is greater than the option count (11), or is zero, THEN THE Menu Option Selection SHALL flag the error and redisplay the menu with 'Please enter a valid option number...' | medium | app/cbl/COMEN01C.cbl:127-134, app/cbl/COMEN01C.cbl:115-134 |
| SOAA-BR-018 | Deny admin-only option to regular user | historical artifact | IF a regular user ('U') selects an option whose user type is 'A', THEN THE Menu Access Control SHALL deny access, flag the error and redisplay the menu with 'No access - Admin Only option... ' | medium | app/cbl/COMEN01C.cbl:136-138,140-143, app/cbl/COMEN01C.cbl:136-143 |
| SOAA-BR-019 | Transfer to selected business function | business rule | WHEN a user selects a valid menu option without any earlier error, and its program is neither the Pending Authorization View nor a placeholder, THE Main Menu SHALL record itself as the origin (transaction 'CM00', program 'COMEN01C'), reset the program context to 0 and transfer the user to that option's program with the session context. | high | app/cbl/COMEN01C.cbl:145-146, app/cbl/COMEN01C.cbl:177-188, app/cpy/COMEN02Y.cpy:55-59 |
| SOAA-BR-020 | Open pending authorization view if installed | business rule | WHEN a user selects option 11 'Pending Authorization View' without any earlier error and the program COPAUS0C is installed in the region, THE Main Menu SHALL transfer the user to the Pending Authorization View with the session context, recording the menu (CM00, COMEN01C) as the origin. | high | app/cbl/COMEN01C.cbl:145-168, app/cbl/COMEN01C.cbl:190, app/cpy/COMEN02Y.cpy:86-90 |
| SOAA-BR-021 | Report option not installed | error handling | WHEN a user selects option 11 'Pending Authorization View' and the program COPAUS0C is not installed, THE Main Menu SHALL stay on the menu and show in red 'This option Pending Authorization View is not installed...'. | high | app/cbl/COMEN01C.cbl:145-168, app/cbl/COMEN01C.cbl:190, app/cpy/COMEN02Y.cpy:86-90 |

### Key entities

- COCOM01Y (working storage)
- COMEN02Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSUSR01Y (working storage)

### Needs clarification

- SME-129: What should the main menu do when a user reaches it without an active session (no information passed from the previous screen)? (Application product owner) On SOAA-BR-017, SOAA-BR-018, SOAA-BR-014, SOAA-BR-019, SOAA-BR-011, SOAA-BR-016, SOAA-BR-020, SOAA-BR-021, SOAA-BR-012.
- SME-130: What should the PF3 key do on the main menu? (Application product owner) On SOAA-BR-017, SOAA-BR-018, SOAA-BR-014, SOAA-BR-019, SOAA-BR-011, SOAA-BR-016, SOAA-BR-020, SOAA-BR-021, SOAA-BR-012.
- SME-131: The main menu's 'coming soon' message shows only the first word of a multi-word option name and has no space before 'is coming soon'. Is that intended, or a legacy defect to fix? (Application product owner) On SOAA-BR-017, SOAA-BR-018, SOAA-BR-014, SOAA-BR-019, SOAA-BR-011, SOAA-BR-016, SOAA-BR-020, SOAA-BR-021, SOAA-BR-012.
- SME-132: Which of the 11 main-menu options should be restricted to administrators in the new system? (Security team) On SOAA-BR-017, SOAA-BR-018, SOAA-BR-014, SOAA-BR-019, SOAA-BR-011, SOAA-BR-016, SOAA-BR-020, SOAA-BR-021, SOAA-BR-012.
- SME-133: Is the rule that blocks regular users from admin-only main-menu options (showing 'No access - Admin Only option' and redisplaying the menu) critical to the system's core purpose, or costly if it is wrong? (Product owner) On SOAA-BR-018.
- SME-134: When the main menu passes the user to a selected function, what information (user, account, card, etc.) must be carried over to that function? (Application architect) On SOAA-BR-017, SOAA-BR-018, SOAA-BR-014, SOAA-BR-019, SOAA-BR-011, SOAA-BR-016, SOAA-BR-020, SOAA-BR-021, SOAA-BR-012.
- SME-135: How should the system decide whether an optional function, such as the Pending Authorization View, is installed and available from the menu? (Application architect) On SOAA-BR-017, SOAA-BR-018, SOAA-BR-014, SOAA-BR-019, SOAA-BR-011, SOAA-BR-016, SOAA-BR-020, SOAA-BR-021, SOAA-BR-012.

### Decision table gaps

- Main Menu option selection outcome: R13 excludes placeholder programs but no rule says what the Main Menu shows when a valid option's program is a placeholder.
