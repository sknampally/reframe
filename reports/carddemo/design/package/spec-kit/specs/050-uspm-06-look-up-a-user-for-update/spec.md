# Feature specification: Look up a user for update

**Feature:** USPM-C06 · User Security Profile Management · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C06)

As an administrator, I want to bring up an existing user's details on the Update User screen, so that I can see and edit their security profile.

Brings up an existing user's name, password and user type on the Update User screen so that an administrator can edit them. The user is either chosen from the user list or typed in. It must never display the stored password on screen.

**Acceptance scenarios:**

1. **Given** Entry: transaction CU02 typed directly, no session data, **when** the system processes these inputs, **then** Sign-on screen is shown (USPM-C06-AC-01)
2. **Given** Entry: Admin menu option 3 'User Update (Security)', **when** the Update User screen processes these inputs, **then** Empty Update User screen, cursor on User ID (USPM-C06-AC-02)
3. **Given** User ID: USER0001; Key: Enter, **when** the Update User screen processes these inputs, **then** First name, last name, user type and the (hidden) password of USER0001 are shown, ready to edit (USPM-C06-AC-03)
4. **Given** User ID: USER0001; Key: Enter, **when** the Update User screen processes these inputs, **then** 'Press PF5 key to save your updates ...' shown in neutral colour (USPM-C06-AC-04)
5. **Given** User ID: USER9999; Key: Enter, **when** the Update User screen processes these inputs, **then** 'User ID NOT found...' is shown, cursor on User ID, edit fields blank (USPM-C06-AC-05)
6. **Given** User ID: USER0001; USRSEC file: closed / unavailable, **when** the Update User screen processes these inputs, **then** 'Unable to lookup User...' is shown (USPM-C06-AC-06)
7. **Given** User ID: USER0001; Stored password: PASSWORD; Key: ENTER, **when** the User Update processes these inputs, **then** The password field holds 'PASSWORD' in clear text (not shown on screen); message 'Press PF5 key to save your updates ...' (USPM-C06-AC-07)
8. **Given** User USER0002 (first name 'John', last name 'Smith', user type 'U') is marked 'U' on the user list, **when** the Update User screen opens, **then** User ID shows 'USER0002' with first name 'John', last name 'Smith' and user type 'U' already looked up and displayed (USPM-C06-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C06-N-01**: The system shall open Update User only within a signed-on session and shall send anyone without a session to sign-on. (restates USPM-REQ-F-053)
- **USPM-C06-N-02**: The system shall open Update User with the user chosen on the user list already looked up, or empty and ready for a User ID when none was chosen. (restates USPM-REQ-F-054, USPM-REQ-F-055)
- **USPM-C06-N-03**: The system shall show a found user's first name, last name, password and user type for editing, with 'Press PF5 key to save your updates ...', and shall never show the password itself on screen. (restates USPM-REQ-F-056, USPM-REQ-N-004)
- **USPM-C06-N-04**: The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support. (restates USPM-REQ-F-057, USPM-REQ-F-058)

## Requirements

### Functional requirements

- **USPM-REQ-F-053** (business rule): The system shall open Update User only within a signed-on session and shall send anyone without a session to sign-on. *As built today:* When the Update User program is started without any session data from a calling screen, the system shall transfer to the sign-on program (COSGN00C). Rules: USPM-BR-061.
- **USPM-REQ-F-054** (business rule): The system shall open Update User with the user chosen on the user list already looked up, or empty and ready for a User ID when none was chosen. *As built today:* When the Update User program is first entered with a user selected for update on the User List screen, the system shall pre-fill User ID with that user, look the user up and display their details. Rules: USPM-BR-062.
- **USPM-REQ-F-055** (formatting): The system shall open Update User with the user chosen on the user list already looked up, or empty and ready for a User ID when none was chosen. *As built today:* When the Update User program is first entered with no user selected, the system shall show the Update User screen empty with the cursor on User ID. Rules: USPM-BR-063.
- **USPM-REQ-F-056** (formatting): The system shall show a found user's first name, last name, password and user type for editing, with 'Press PF5 key to save your updates ...', and shall never show the password itself on screen. *As built today:* When the administrator presses Enter with a User ID that exists in the user security file (USRSEC), the system shall show that user's first name, last name, password (in a hidden field) and user type for editing, with the message 'Press PF5 key to save your updates ...' in neutral colour. Rules: USPM-BR-064, USPM-BR-065.
- **USPM-REQ-F-057** (business rule): The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support. *As built today:* If the administrator presses Enter with a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', place the cursor on User ID and leave the first name, last name, password and user type blank. Rules: USPM-BR-066.
- **USPM-REQ-F-058** (error handling): The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support. *As built today:* If reading the user security file fails for any reason other than the user not being found, then the system shall show 'Unable to lookup User...' with the cursor on First Name and write the response codes to the job log. Rules: USPM-BR-067.
- **USPM-REQ-N-004** (business rule): The system shall show a found user's first name, last name, password and user type for editing, with 'Press PF5 key to save your updates ...', and shall never show the password itself on screen. *As built today:* When an administrator looks up a user, the system shall send the stored password in clear text to the screen's password field, which is set not to display (DRK), so the value travels to the terminal unmasked though it is not visible. Rules: USPM-BR-068.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-061 | Prefill selected user on first display | business rule | WHEN the Update User program is started without any session data from a calling screen, THE system SHALL transfer to the sign-on program (COSGN00C). | high | app/cbl/COUSR02C.cbl:90-105, app/cbl/COUSR02C.cbl:320-339, app/cbl/COUSR00C.cbl:187-198, app/cbl/COUSR02C.cbl:48-56 |
| USPM-BR-062 | Prefill selected user on first display | business rule | WHEN the Update User program is first entered with a user selected for update on the User List screen, THE Update User screen SHALL pre-fill User ID with that user, look the user up and display their details. | high | app/cbl/COUSR02C.cbl:90-105, app/cbl/COUSR02C.cbl:320-339, app/cbl/COUSR00C.cbl:187-198, app/cbl/COUSR02C.cbl:48-56 |
| USPM-BR-063 | Prefill selected user on first display | formatting | WHEN the Update User program is first entered with no user selected, THE Update User screen SHALL be shown empty with the cursor on User ID. | high | app/cbl/COUSR02C.cbl:90-105, app/cbl/COUSR02C.cbl:320-339, app/cbl/COUSR00C.cbl:187-198, app/cbl/COUSR02C.cbl:48-56 |
| USPM-BR-064 | Display existing user details | formatting | WHEN the administrator presses Enter with a User ID that exists in the user security file (USRSEC), THE Update User screen SHALL show that user's first name, last name, password (in a hidden field) and user type for editing. | high | app/cbl/COUSR02C.cbl:143-172, app/cbl/COUSR02C.cbl:320-353, app/bms/COUSR02.bms:130-132 |
| USPM-BR-065 | Prompt to save after successful lookup | formatting | WHEN a user lookup finds the user, THE Update User screen SHALL show 'Press PF5 key to save your updates ...' in neutral colour. | high | app/cbl/COUSR02C.cbl:90-105, app/cbl/COUSR02C.cbl:320-339, app/cbl/COUSR00C.cbl:187-198, app/cbl/COUSR02C.cbl:48-56 |
| USPM-BR-066 | Report user not found on lookup | business rule | WHEN the administrator presses Enter with a User ID that is not in the user security file, THE Update User screen SHALL show 'User ID NOT found...', place the cursor on User ID and leave the first name, last name, password and user type blank. | high | app/cbl/COUSR02C.cbl:143-172, app/cbl/COUSR02C.cbl:320-353, app/bms/COUSR02.bms:130-132 |
| USPM-BR-067 | Report user not found on lookup | error handling | WHEN reading the user security file fails for any reason other than the user not being found, THE Update User screen SHALL show 'Unable to lookup User...' with the cursor on First Name, and the response codes SHALL be written to the job log. | high | app/cbl/COUSR02C.cbl:143-172, app/cbl/COUSR02C.cbl:320-353, app/bms/COUSR02.bms:130-132 |
| USPM-BR-068 | Passwords are held, displayed and compared in clear text | business rule | WHEN an administrator looks up a user, THE User Update SHALL send the stored password in clear text to the screen's password field, which is set not to display (DRK), so the value travels to the terminal unmasked though it is not visible. | medium | app/cbl/COUSR02C.cbl:166-171, app/cbl/COUSR02C.cbl:227-230, app/bms/COUSR02.bms:130-133, app/cpy/CSUSR01Y.cpy:21 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-214: When updating a user, should the other PF12 key do anything, and if so what? (Business analyst) On USPM-BR-064, USPM-BR-067, USPM-BR-063, USPM-BR-065.
- SME-215: On the update user screen, PF3 saves and returns to the previous screen. Should it still return if the save fails because a required field is missing, nothing changed, or the user was not found? (Business analyst) On USPM-BR-064, USPM-BR-067, USPM-BR-063, USPM-BR-065.
- SME-216: On the update user screen, what message (wording and style) should appear, and when, if a lookup or save fails for a reason other than "user not found"? (Business analyst) On USPM-BR-064, USPM-BR-067, USPM-BR-063, USPM-BR-065.
- SME-217: Between showing a user's details and saving changes, how long should the record be held, and what should happen if two administrators update the same user at the same time? (Architecture team) On USPM-BR-064, USPM-BR-067, USPM-BR-063, USPM-BR-065.
- SME-218: Must the new system store passwords securely (hashed) and enforce a password policy (length, complexity, reuse)? Should administrators be able to see a user's password, or only reset it? (Information security officer) On USPM-BR-068.

### Decision table gaps

None.
