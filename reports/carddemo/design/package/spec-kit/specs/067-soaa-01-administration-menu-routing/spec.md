# Feature specification: Administration menu routing

**Feature:** SOAA-C01 · System Operations and Application Administration · Technical

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (SOAA-C01)

As an administrator, I want to choose an administration function from the Admin Menu, so that I can reach user and transaction-type maintenance.

The Administration menu is where an administrator chooses one of six administration functions: user maintenance or transaction-type maintenance. It must take the administrator to the exact function whose number they chose. It must refuse numbers outside 1–6 and say plainly when a function is not installed. It must never let a regular user reach these functions.

**Acceptance scenarios:**

1. **Given** Menu already shown: yes; Key pressed: Enter; Option entered: 2, **when** the Admin Menu processes these inputs, **then** The option is processed and control passes to the User Add program (COUSR01C). (SOAA-C01-AC-01)
2. **Given** Option entered: 3 (followed by a blank), **when** the Admin Menu processes these inputs, **then** The option is read as 03 and shown back as 03. (SOAA-C01-AC-02)
3. **Given** Option entered: (blank), **when** the Admin Menu processes these inputs, **then** The option is read as 00 and fails the valid-option check. (SOAA-C01-AC-03)
4. **Given** Option entered: 7, **when** the Admin Menu processes these inputs, **then** Menu redisplayed with 'Please enter a valid option number...'. (SOAA-C01-AC-04)
5. **Given** Option entered: (blank), **when** the Admin Menu processes these inputs, **then** Blank becomes 00, which is zero, so 'Please enter a valid option number...' is shown. (SOAA-C01-AC-05)
6. **Given** Option entered: A, **when** the Admin Menu processes these inputs, **then** Not numeric, so 'Please enter a valid option number...' is shown. (SOAA-C01-AC-06)
7. **Given** Option entered: 4, **when** the Admin Menu processes these inputs, **then** Control passes to User Delete (COUSR03C) with 'COADM01C' as the calling program and 'CA00' as the calling transaction. (SOAA-C01-AC-07)
8. **Given** Option entered: 1, **when** the Admin Menu processes these inputs, **then** Control passes to User List (COUSR00C). (SOAA-C01-AC-08)
9. **Given** Option entered: 6; Program COTRTUPC defined in region: yes, **when** the Admin Menu processes these inputs, **then** Control passes to the Transaction Type Maintenance program; no message. (SOAA-C01-AC-09)
10. **Given** Option entered: 1; Option program: COUSR00C, **when** the Admin Menu processes these inputs, **then** The DUMMY check does not apply; control passes to the User List program. (SOAA-C01-AC-10)
11. **Given** User type in session context: U; Arrives at: Admin Menu (CA00) with session context, **when** the Admin Menu processes these inputs, **then** The Admin Menu is shown and options 1 to 6 can be selected; no access error is given. (SOAA-C01-AC-11)
12. **Given** User type: A; Signs on: yes, **when** the Admin Menu processes these inputs, **then** Sign-on sends the user to the Admin Menu (COADM01C). (SOAA-C01-AC-12)
13. **Given** User type: U; Signs on: yes, **when** the Admin Menu processes these inputs, **then** Sign-on sends the user to the regular Main Menu (COMEN01C), not the Admin Menu. (SOAA-C01-AC-13)
14. **Given** A signed-on administrator who has not yet opened the Administration menu in this visit, **when** They open the Administration menu from another screen, **then** The menu shows its title, the current date and time and the list of administration options, with the option field empty and no message (SOAA-C01-AC-14)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SOAA-C01-N-01**: The system shall open the Administration menu with no option entered and no message, showing its title, the current date and time and the list of administration options. (restates SOAA-REQ-F-001)
- **SOAA-C01-N-02**: The system shall let the administrator choose an administration function by its option number. Leading or trailing blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 6 is refused with 'Please enter a valid option number...' and the administrator stays on the menu. (restates SOAA-REQ-F-002, SOAA-REQ-F-003, SOAA-REQ-F-004)
- **SOAA-C01-N-03**: The system shall refuse any action on the Administration menu other than choosing an option or leaving, with the message 'Invalid key pressed. Please see below...'. (restates SOAA-REQ-F-005)
- **SOAA-C01-N-04**: The system shall take the administrator to the chosen user or transaction-type maintenance function (options 1 to 6), starting it afresh and remembering the Administration menu as where the administrator came from. (restates SOAA-REQ-F-006)
- **SOAA-C01-N-05**: When the chosen function is not installed, the system shall keep the administrator on the Administration menu with the message 'This option is not installed ...'. (restates SOAA-REQ-F-007, SOAA-REQ-F-008)
- **SOAA-C01-N-06**: The system shall allow only administrators (user type 'A') to reach the Administration menu and its user and transaction-type maintenance, and shall keep regular users (user type 'U') out. (restates SOAA-REQ-N-001)

## Requirements

### Functional requirements

- **SOAA-REQ-F-001** (legacy interaction): The system shall open the Administration menu with no option entered and no message, showing its title, the current date and time and the list of administration options. *As built today:* When the Admin Menu is entered from another program with session context for the first time (not a re-entry), the system shall mark the session as re-entering and display the menu with empty input and no message, showing the title, current date and time, and the list of admin options. Rules: SOAA-BR-001.
- **SOAA-REQ-F-002** (design note): The system shall let the administrator choose an administration function by its option number. Leading or trailing blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 6 is refused with 'Please enter a valid option number...' and the administrator stays on the menu. *As built today:* When the operator presses Enter on the Admin Menu after it has been displayed, the system shall read the option entered on the screen and process it as a menu selection. Rules: SOAA-BR-002.
- **SOAA-REQ-F-003** (design note): The system shall let the administrator choose an administration function by its option number. Leading or trailing blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 6 is refused with 'Please enter a valid option number...' and the administrator stays on the menu. *As built today:* When the operator submits an option with Enter, the system shall ignore trailing blanks, right-align the entry in two digits with blanks turned into '0', treat it as the option number, and show that number back in the option field. Rules: SOAA-BR-003.
- **SOAA-REQ-F-004** (business rule): The system shall let the administrator choose an administration function by its option number. Leading or trailing blanks are ignored and the number is shown back as two digits. Any entry that is not a number from 1 to 6 is refused with 'Please enter a valid option number...' and the administrator stays on the menu. *As built today:* If the option entered is not a number, is zero, or is greater than the number of admin options (6), then the system shall redisplay the Admin Menu with the message 'Please enter a valid option number...' and not transfer anywhere. Rules: SOAA-BR-004.
- **SOAA-REQ-F-005** (legacy interaction): The system shall refuse any action on the Administration menu other than choosing an option or leaving, with the message 'Invalid key pressed. Please see below...'. *As built today:* If the operator presses any key other than Enter or PF3 on the Admin Menu, then the system shall redisplay the menu with the message 'Invalid key pressed. Please see below...'. Rules: SOAA-BR-005.
- **SOAA-REQ-F-006** (business rule): The system shall take the administrator to the chosen user or transaction-type maintenance function (options 1 to 6), starting it afresh and remembering the Administration menu as where the administrator came from. *As built today:* When a valid option is selected, the system shall transfer control to that option's program (1 'COUSR00C', 2 'COUSR01C', 3 'COUSR02C', 4 'COUSR03C', 5 'COTRTLIC', 6 'COTRTUPC'), passing the session context with the Admin Menu (CA00, COADM01C) recorded as where the user came from and the program context reset to zero. Rules: SOAA-BR-006.
- **SOAA-REQ-F-007** (error handling): When the chosen function is not installed, the system shall keep the administrator on the Administration menu with the message 'This option is not installed ...'. *As built today:* If an administrator picks a valid option whose program is not defined in the CICS region (in practice options 5 or 6, whose Db2 programs COTRTLIC and COTRTUPC come from an optional add-on), then the system shall redisplay the Admin Menu with the green message 'This option is not installed ...' and wait for the next entry under transaction CA00. Rules: SOAA-BR-007.
- **SOAA-REQ-F-008** (historical artifact): When the chosen function is not installed, the system shall keep the administrator on the Administration menu with the message 'This option is not installed ...'. *As built today:* When a valid option's program name begins with 'DUMMY', the system shall redisplay the Admin Menu with the green message 'This option is not installed ...' instead of transferring (no option in today's admin option table has such a name). Rules: SOAA-BR-008.
- **SOAA-REQ-N-001** (business rule): The system shall allow only administrators (user type 'A') to reach the Administration menu and its user and transaction-type maintenance, and shall keep regular users (user type 'U') out. *As built today:* The system shall show the Admin Menu and allow user and transaction-type maintenance to whoever arrives with session context, without checking that the user type is admin ('A'), relying only on the sign-on step's routing of admin users to keep regular users ('U') out. Rules: SOAA-BR-009.

### Business rules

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

### Key entities

- COADM02Y (working storage)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSUSR01Y (working storage)

### Needs clarification

- SME-080: What should happen when an operator presses PF3 on the administrator menu: go back to the previous menu, or sign off? (Business analyst) On SOAA-BR-004, SOAA-BR-002, SOAA-BR-005, SOAA-BR-001, SOAA-BR-006, SOAA-BR-003, SOAA-BR-008.
- SME-081: How should the administrator menu behave when it is opened without coming from another screen (no caller context)? (Business analyst) On SOAA-BR-004, SOAA-BR-002, SOAA-BR-005, SOAA-BR-001, SOAA-BR-006, SOAA-BR-003, SOAA-BR-008.
- SME-082: If an option on the administrator menu points to a function that cannot be reached, what should the system do, and what message should the operator see? (Application architect) On SOAA-BR-004, SOAA-BR-002, SOAA-BR-005, SOAA-BR-001, SOAA-BR-006, SOAA-BR-003, SOAA-BR-008.
- SME-083: Should the administrator menu turn away users who are not administrators, or is routing at sign-on the only intended access control? Could a regular user open the admin menu (transaction CA00) directly? (Security officer) On SOAA-BR-009.
- DEF-101: Confirm this is deliberate: The 'DUMMY' placeholder check can never be true with the current option table, and both paths build the message with the option name commented out, so the user is not told which option is missing. (Subject-matter expert) On SOAA-BR-007, SOAA-BR-008.
- DEF-174: Is this intended? The Admin Menu does not recheck that the user is an admin before offering security (user) and transaction-type maintenance, unlike the regular menu, which blocks admin-only options for type 'U' users. (Subject-matter expert) On SOAA-BR-009.

### Decision table gaps

- Admin Menu key handling: No rule says what the Admin Menu does when PF3 is pressed; R3 only excludes it from the invalid-key handling.
