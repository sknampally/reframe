# Look up a user for update (USPM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Brings up an existing user's name, password and user type on the Update User screen so that an administrator can edit them. The user is either chosen from the user list or typed in. It must never display the stored password on screen.

**User story:** As an administrator, I want to bring up an existing user's details on the Update User screen, so that I can see and edit their security profile.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C06-N-01**: The system shall open Update User only within a signed-on session and shall send anyone without a session to sign-on. (restates USPM-REQ-F-053)
- **USPM-C06-N-02**: The system shall open Update User with the user chosen on the user list already looked up, or empty and ready for a User ID when none was chosen. (restates USPM-REQ-F-054, USPM-REQ-F-055)
- **USPM-C06-N-03**: The system shall show a found user's first name, last name, password and user type for editing, with 'Press PF5 key to save your updates ...', and shall never show the password itself on screen. (restates USPM-REQ-F-056, USPM-REQ-N-004)
- **USPM-C06-N-04**: The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support. (restates USPM-REQ-F-057, USPM-REQ-F-058)

## Requirements

### Requirement 1: USPM-REQ-F-053 (business rule)

**Business need (USPM-C06-N-01):** The system shall open Update User only within a signed-on session and shall send anyone without a session to sign-on.

**As built today:** When the Update User program is started without any session data from a calling screen, the system shall transfer to the sign-on program (COSGN00C).

#### Acceptance criteria

1. When the Update User program is started without any session data from a calling screen, the system shall transfer to the sign-on program (COSGN00C). (rules USPM-BR-061)
2. GIVEN Entry: transaction CU02 typed directly, no session data WHEN the system processes these inputs THEN Sign-on screen is shown (USPM-C06-AC-01; USPM-BR-061)

### Requirement 2: USPM-REQ-F-054 (business rule)

**Business need (USPM-C06-N-02):** The system shall open Update User with the user chosen on the user list already looked up, or empty and ready for a User ID when none was chosen.

**As built today:** When the Update User program is first entered with a user selected for update on the User List screen, the system shall pre-fill User ID with that user, look the user up and display their details.

#### Acceptance criteria

1. When the Update User program is first entered with a user selected for update on the User List screen, the system shall pre-fill User ID with that user, look the user up and display their details. (rules USPM-BR-062)
2. GIVEN User USER0002 (first name 'John', last name 'Smith', user type 'U') is marked 'U' on the user list WHEN the Update User screen opens THEN User ID shows 'USER0002' with first name 'John', last name 'Smith' and user type 'U' already looked up and displayed (USPM-C06-AC-08; USPM-BR-062)

### Requirement 3: USPM-REQ-F-055 (formatting)

**Business need (USPM-C06-N-02):** The system shall open Update User with the user chosen on the user list already looked up, or empty and ready for a User ID when none was chosen.

**As built today:** When the Update User program is first entered with no user selected, the system shall show the Update User screen empty with the cursor on User ID.

#### Acceptance criteria

1. When the Update User program is first entered with no user selected, the system shall show the Update User screen empty with the cursor on User ID. (rules USPM-BR-063)
2. GIVEN Entry: Admin menu option 3 'User Update (Security)' WHEN the Update User screen processes these inputs THEN Empty Update User screen, cursor on User ID (USPM-C06-AC-02; USPM-BR-063) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-056 (formatting)

**Business need (USPM-C06-N-03):** The system shall show a found user's first name, last name, password and user type for editing, with 'Press PF5 key to save your updates ...', and shall never show the password itself on screen.

**As built today:** When the administrator presses Enter with a User ID that exists in the user security file (USRSEC), the system shall show that user's first name, last name, password (in a hidden field) and user type for editing, with the message 'Press PF5 key to save your updates ...' in neutral colour.

#### Acceptance criteria

1. When the administrator presses Enter with a User ID that exists in the user security file (USRSEC), the system shall show that user's first name, last name, password (in a hidden field) and user type for editing, with the message 'Press PF5 key to save your updates ...' in neutral colour. (rules USPM-BR-064, USPM-BR-065)
2. GIVEN User ID: USER0001; Key: Enter WHEN the Update User screen processes these inputs THEN First name, last name, user type and the (hidden) password of USER0001 are shown, ready to edit (USPM-C06-AC-03; USPM-BR-064) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN User ID: USER0001; Key: Enter WHEN the Update User screen processes these inputs THEN 'Press PF5 key to save your updates ...' shown in neutral colour (USPM-C06-AC-04; USPM-BR-065) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-057 (business rule)

**Business need (USPM-C06-N-04):** The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support.

**As built today:** If the administrator presses Enter with a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', place the cursor on User ID and leave the first name, last name, password and user type blank.

#### Acceptance criteria

1. If the administrator presses Enter with a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', place the cursor on User ID and leave the first name, last name, password and user type blank. (rules USPM-BR-066)
2. GIVEN User ID: USER9999; Key: Enter WHEN the Update User screen processes these inputs THEN 'User ID NOT found...' is shown, cursor on User ID, edit fields blank (USPM-C06-AC-05; USPM-BR-066) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: USPM-REQ-F-058 (error handling)

**Business need (USPM-C06-N-04):** The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support.

**As built today:** If reading the user security file fails for any reason other than the user not being found, then the system shall show 'Unable to lookup User...' with the cursor on First Name and write the response codes to the job log.

#### Acceptance criteria

1. If reading the user security file fails for any reason other than the user not being found, then the system shall show 'Unable to lookup User...' with the cursor on First Name and write the response codes to the job log. (rules USPM-BR-067)
2. GIVEN User ID: USER0001; USRSEC file: closed / unavailable WHEN the Update User screen processes these inputs THEN 'Unable to lookup User...' is shown (USPM-C06-AC-06; USPM-BR-067) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: USPM-REQ-N-004 (business rule)

**Business need (USPM-C06-N-03):** The system shall show a found user's first name, last name, password and user type for editing, with 'Press PF5 key to save your updates ...', and shall never show the password itself on screen.

**As built today:** When an administrator looks up a user, the system shall send the stored password in clear text to the screen's password field, which is set not to display (DRK), so the value travels to the terminal unmasked though it is not visible.

#### Acceptance criteria

1. When an administrator looks up a user, the system shall send the stored password in clear text to the screen's password field, which is set not to display (DRK), so the value travels to the terminal unmasked though it is not visible. (rules USPM-BR-068)
2. GIVEN User ID: USER0001; Stored password: PASSWORD; Key: ENTER WHEN the User Update processes these inputs THEN The password field holds 'PASSWORD' in clear text (not shown on screen); message 'Press PF5 key to save your updates ...' (USPM-C06-AC-07; USPM-BR-068) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Edit user (S-USER-EDIT)

Change a user's name, password and type. Opened from a user row, so the user is already loaded; Save stays on the screen, Save and close returns to the list only when the save succeeds.

Prototype: `ui-reference/index.html#/S-USER-EDIT`. Replaces the legacy screens COUSR2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| User details | form | User loaded on open; 'Press PF5 key to save your updates ...' becomes the Save button |  |  | USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056 |
| User ID | display | The user being edited (the key cannot be changed) | Missing: 'User ID can NOT be empty...'; not on file: 'User ID NOT found...' |  | USPM-REQ-F-057 |
| Password | password | Hidden; the stored password is never sent to the screen and the new one is stored securely | 'Password can NOT be empty...' |  | USPM-REQ-N-004 |
| Save result | message | Success: 'User <id> has been updated ...'; errors 'User ID NOT found...', 'Unable to Update User...', 'Unable to lookup User...' |  |  | USPM-REQ-F-058 |

### CardDemo header and navigation (S-APP-SHELL)

New, shared by every screen: the application header and navigation shown once, replacing the transaction, program, title, date and time lines every 3270 screen repeated and the Main and Admin menus' typed option numbers. It shows only the links the signed-in user's role may use and sends anyone without a session to sign in.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Session required | message | Any screen opened without a signed-in session goes to the sign-in screen instead |  | S-SIGN-IN | USPM-REQ-F-053 |

Also in its journeys, with nothing of this capability: Users (S-USER-LIST).

## Data models

#### CSUSR01Y

File record of COUSR02C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters | string | VARCHAR(23) |  |

- COCOM01Y (working storage of COUSR02C): see data-contracts.md.
- COTTL01Y (working storage of COUSR02C): see data-contracts.md.
- CSDAT01Y (working storage of COUSR02C): see data-contracts.md.
- CSMSG01Y (working storage of COUSR02C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- USPM-BR-061: Entry = transaction CU02 typed directly, no session data → Sign-on screen is shown
- USPM-BR-063: Entry = Admin menu option 3 'User Update (Security)' → Empty Update User screen, cursor on User ID
- USPM-BR-064: User ID = USER0001; Key = Enter → First name, last name, user type and the (hidden) password of USER0001 are shown, ready to edit
- USPM-BR-065: User ID = USER0001; Key = Enter → 'Press PF5 key to save your updates ...' shown in neutral colour
- USPM-BR-066: User ID = USER9999; Key = Enter → 'User ID NOT found...' is shown, cursor on User ID, edit fields blank
- USPM-BR-067: User ID = USER0001; USRSEC file = closed / unavailable → 'Unable to lookup User...' is shown
- USPM-BR-068: User ID = USER0001; Stored password = PASSWORD; Key = ENTER → The password field holds 'PASSWORD' in clear text (not shown on screen); message 'Press PF5 key to save your updates ...'

## Decision tables

#### Update User screen entry and lookup

| Session data from a calling screen | User selected on User List | User ID found in user security file | What the Update User screen shows | Rule |
|---|---|---|---|---|
| No | - | - | Transfer to sign-on program (COSGN00C) | USPM-BR-061 |
| Yes | No | - | Screen shown empty with cursor on User ID | USPM-BR-063 |
| Yes | Yes | Yes | User ID pre-filled, user looked up and details displayed | USPM-BR-062 |
| Yes | - | Yes | First name, last name, hidden password and user type shown; 'Press PF5 key to save your updates ...' | USPM-BR-064 |
| Yes | - | No | 'User ID NOT found...', cursor on User ID, fields blank | USPM-BR-066 |
| Yes | - | Read fails for another reason | 'Unable to lookup User...', cursor on First Name, response codes to job log | USPM-BR-067 |


## Design notes

None.

## Open questions

- SME-214: When updating a user, should the other PF12 key do anything, and if so what? (Business analyst) On USPM-BR-064, USPM-BR-067, USPM-BR-063, USPM-BR-065.
- SME-215: On the update user screen, PF3 saves and returns to the previous screen. Should it still return if the save fails because a required field is missing, nothing changed, or the user was not found? (Business analyst) On USPM-BR-064, USPM-BR-067, USPM-BR-063, USPM-BR-065.
- SME-216: On the update user screen, what message (wording and style) should appear, and when, if a lookup or save fails for a reason other than "user not found"? (Business analyst) On USPM-BR-064, USPM-BR-067, USPM-BR-063, USPM-BR-065.
- SME-217: Between showing a user's details and saving changes, how long should the record be held, and what should happen if two administrators update the same user at the same time? (Architecture team) On USPM-BR-064, USPM-BR-067, USPM-BR-063, USPM-BR-065.
- SME-218: Must the new system store passwords securely (hashed) and enforce a password policy (length, complexity, reuse)? Should administrators be able to see a user's password, or only reset it? (Information security officer) On USPM-BR-068.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
