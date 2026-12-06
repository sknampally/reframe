# Sign on and route by user type (USPM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Lets every CardDemo user sign on with their User ID and password. Administrators go to the administrator menu and everyone else goes to the main menu. User ID and password are not case-sensitive. Sign-on must never let anyone in without an exact password match, and must never send a non-administrator to the administrator menu.

**User story:** As a CardDemo user, I want to sign on with my User ID and Password, so that I reach the admin menu or the main menu that matches my user type.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C01-N-01**: The system shall greet a user who has no session with an empty sign-on screen, ready for the User ID. (restates USPM-REQ-F-001)
- **USPM-C01-N-02**: The system shall sign a user on only when the entered User ID belongs to a registered user and the entered password matches that user's password. (restates USPM-REQ-F-002, USPM-REQ-F-006)
- **USPM-C01-N-03**: The system shall treat the User ID and password as case-insensitive by upper-casing both, and shall identify the signed-on user by the upper-cased User ID. (restates USPM-REQ-F-003)
- **USPM-C01-N-04**: The system shall refuse a sign-on with a missing User ID ('Please enter User ID ...') or a missing password ('Please enter Password ...') without checking the credentials. (restates USPM-REQ-F-004, USPM-REQ-F-005)
- **USPM-C01-N-05**: The system shall start a signed-on user's session knowing who they are and their user type, and shall send users of type 'A' to the administrator menu and all other users to the main menu. (restates USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009)
- **USPM-C01-N-06**: The system shall tell the user why a sign-on failed: 'Wrong Password. Try again ...', 'User not found. Try again ...' or, when the users cannot be checked, 'Unable to verify the User ...'. (restates USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012)
- **USPM-C01-N-07**: The system shall let the user leave from the sign-on screen with the farewell 'Thank you for using CardDemo application...'. (restates USPM-REQ-F-013)
- **USPM-C01-N-08**: The system shall answer any unsupported action on the sign-on screen with 'Invalid key pressed. Please see below...' and stay on the sign-on screen. (restates USPM-REQ-F-014)

## Requirements

### Requirement 1: USPM-REQ-F-001 (formatting)

**Business need (USPM-C01-N-01):** The system shall greet a user who has no session with an empty sign-on screen, ready for the User ID.

**As built today:** When transaction CC00 starts with no session data, the system shall show an empty sign-on screen with the cursor on the User ID field and wait for input under transaction CC00.

#### Acceptance criteria

1. When transaction CC00 starts with no session data, the system shall show an empty sign-on screen with the cursor on the User ID field and wait for input under transaction CC00. (rules USPM-BR-001)
2. GIVEN Transaction: CC00; Session data: none WHEN the sign-on function processes these inputs THEN A blank sign-on screen is shown with the cursor on User ID. (USPM-C01-AC-01; USPM-BR-001) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: USPM-REQ-F-002 (business rule)

**Business need (USPM-C01-N-02):** The system shall sign a user on only when the entered User ID belongs to a registered user and the entered password matches that user's password.

**As built today:** When the user presses Enter on the sign-on screen, the system shall check the entered User ID and Password and verify them against the user security file.

#### Acceptance criteria

1. When the user presses Enter on the sign-on screen, the system shall check the entered User ID and Password and verify them against the user security file. (rules USPM-BR-002)
2. GIVEN Key: Enter; User ID: ADMIN001; Password: PASSWORD WHEN the sign-on function processes these inputs THEN The credentials are checked and, if correct, the user is signed on. (USPM-C01-AC-02; USPM-BR-002) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-003 (design note)

**Business need (USPM-C01-N-03):** The system shall treat the User ID and password as case-insensitive by upper-casing both, and shall identify the signed-on user by the upper-cased User ID.

**As built today:** When the sign-on screen is submitted with both User ID and Password entered, the system shall convert both to upper case and pass the upper-cased User ID on as the user of the session.

#### Acceptance criteria

1. When the sign-on screen is submitted with both User ID and Password entered, the system shall convert both to upper case and pass the upper-cased User ID on as the user of the session. (rules USPM-BR-003)
2. GIVEN A registered user USER0001 whose stored password is 'PASSWORD' WHEN the user signs on with User ID 'user0001' and password 'password' THEN the sign-on succeeds and the session's user is 'USER0001' (USPM-C01-AC-15; USPM-BR-003)

### Requirement 4: USPM-REQ-F-004 (business rule)

**Business need (USPM-C01-N-04):** The system shall refuse a sign-on with a missing User ID ('Please enter User ID ...') or a missing password ('Please enter Password ...') without checking the credentials.

**As built today:** If the sign-on screen is submitted with Enter and the User ID is empty, then the system shall redisplay the sign-on screen with 'Please enter User ID ...', put the cursor on the User ID field and not check the user security file.

#### Acceptance criteria

1. If the sign-on screen is submitted with Enter and the User ID is empty, then the system shall redisplay the sign-on screen with 'Please enter User ID ...', put the cursor on the User ID field and not check the user security file. (rules USPM-BR-004)
2. GIVEN User ID: ""; Password: "" WHEN the sign-on function processes these inputs THEN 'Please enter User ID ...' is shown with the cursor on User ID. (USPM-C01-AC-03; USPM-BR-004) *Legacy interaction: Enter, enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-005 (business rule)

**Business need (USPM-C01-N-04):** The system shall refuse a sign-on with a missing User ID ('Please enter User ID ...') or a missing password ('Please enter Password ...') without checking the credentials.

**As built today:** If the sign-on screen is submitted with Enter, a User ID is entered and the Password is empty, then the system shall redisplay the sign-on screen with 'Please enter Password ...', put the cursor on the Password field and not check the user security file.

#### Acceptance criteria

1. If the sign-on screen is submitted with Enter, a User ID is entered and the Password is empty, then the system shall redisplay the sign-on screen with 'Please enter Password ...', put the cursor on the Password field and not check the user security file. (rules USPM-BR-005)
2. GIVEN User ID: USER0001; Password: "" WHEN the sign-on function processes these inputs THEN 'Please enter Password ...' is shown with the cursor on Password. (USPM-C01-AC-04; USPM-BR-005) *Legacy interaction: Enter, enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: USPM-REQ-F-006 (design note)

**Business need (USPM-C01-N-02):** The system shall sign a user on only when the entered User ID belongs to a registered user and the entered password matches that user's password.

**As built today:** When no entry error was found on the sign-on screen, the system shall look up the entered User ID in the user security file.

#### Acceptance criteria

1. When no entry error was found on the sign-on screen, the system shall look up the entered User ID in the user security file. (rules USPM-BR-006)
2. GIVEN User ID: "" WHEN the sign-on function processes these inputs THEN 'Please enter User ID ...' is shown and the user security file is not read. (USPM-C01-AC-05; USPM-BR-006)

### Requirement 7: USPM-REQ-F-007 (business rule)

**Business need (USPM-C01-N-05):** The system shall start a signed-on user's session knowing who they are and their user type, and shall send users of type 'A' to the administrator menu and all other users to the main menu.

**As built today:** When the user is found and the stored password equals the upper-cased entered password, the system shall record the session details (from-transaction 'CC00', from-program 'COSGN00C', the upper-cased user ID, the user's type from the security record, and program context 0 meaning first entry) before handing control to a menu.

#### Acceptance criteria

1. When the user is found and the stored password equals the upper-cased entered password, the system shall record the session details (from-transaction 'CC00', from-program 'COSGN00C', the upper-cased user ID, the user's type from the security record, and program context 0 meaning first entry) before handing control to a menu. (rules USPM-BR-007, USPM-BR-008)
2. GIVEN A registered user ADMIN001 with stored password 'PASSWORD' and user type 'A' WHEN the user signs on with User ID 'admin001' and password 'password' THEN before the menu is shown, the session records that it came from the sign-on screen, the user ID 'ADMIN001', the user type 'A', and that the menu is being entered for the first time (USPM-C01-AC-16; USPM-BR-007, USPM-BR-008)

### Requirement 8: USPM-REQ-F-008 (business rule)

**Business need (USPM-C01-N-05):** The system shall start a signed-on user's session knowing who they are and their user type, and shall send users of type 'A' to the administrator menu and all other users to the main menu.

**As built today:** When a user signs on with a matching password and the user type on the security record is 'A', the system shall transfer control to the admin menu.

#### Acceptance criteria

1. When a user signs on with a matching password and the user type on the security record is 'A', the system shall transfer control to the admin menu. (rules USPM-BR-009, USPM-BR-008)
2. GIVEN User ID: admin001; Entered password: password; Stored password: PASSWORD; User type: A WHEN the sign-on function processes these inputs THEN The administrator menu is shown. (USPM-C01-AC-06; USPM-BR-008)
3. GIVEN User type on record: A; Password matches: yes WHEN the sign-on screen processes these inputs THEN The user is taken to the admin menu COADM01C. (USPM-C01-AC-08; USPM-BR-009)

### Requirement 9: USPM-REQ-F-009 (business rule)

**Business need (USPM-C01-N-05):** The system shall start a signed-on user's session knowing who they are and their user type, and shall send users of type 'A' to the administrator menu and all other users to the main menu.

**As built today:** When a user signs on with a matching password and the user type on the security record is anything other than 'A' (including 'U'), the system shall transfer control to the regular main menu.

#### Acceptance criteria

1. When a user signs on with a matching password and the user type on the security record is anything other than 'A' (including 'U'), the system shall transfer control to the regular main menu. (rules USPM-BR-010, USPM-BR-008)
2. GIVEN User ID: USER0001; Entered password: PASSWORD; Stored password: PASSWORD; User type: U WHEN the sign-on function processes these inputs THEN The main menu is shown. (USPM-C01-AC-07; USPM-BR-008)
3. GIVEN User type on record: U; Password matches: yes WHEN the sign-on screen processes these inputs THEN The user is taken to the main menu COMEN01C. (USPM-C01-AC-09; USPM-BR-010)
4. GIVEN User type on record: X; Password matches: yes WHEN the sign-on screen processes these inputs THEN The user is taken to the main menu COMEN01C, not the admin menu. (USPM-C01-AC-10; USPM-BR-010)

### Requirement 10: USPM-REQ-F-010 (business rule)

**Business need (USPM-C01-N-06):** The system shall tell the user why a sign-on failed: 'Wrong Password. Try again ...', 'User not found. Try again ...' or, when the users cannot be checked, 'Unable to verify the User ...'.

**As built today:** If the user is found but the stored password differs from the upper-cased entered password, then the system shall redisplay the sign-on screen with 'Wrong Password. Try again ...' and the cursor on the Password field.

#### Acceptance criteria

1. If the user is found but the stored password differs from the upper-cased entered password, then the system shall redisplay the sign-on screen with 'Wrong Password. Try again ...' and the cursor on the Password field. (rules USPM-BR-011)
2. GIVEN User ID: ADMIN001; Entered password: secret; Stored password: PASSWORD WHEN the sign-on function processes these inputs THEN 'Wrong Password. Try again ...' is shown with the cursor on Password. (USPM-C01-AC-11; USPM-BR-011) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 11: USPM-REQ-F-011 (business rule)

**Business need (USPM-C01-N-06):** The system shall tell the user why a sign-on failed: 'Wrong Password. Try again ...', 'User not found. Try again ...' or, when the users cannot be checked, 'Unable to verify the User ...'.

**As built today:** If no user security record exists for the entered User ID, then the system shall redisplay the sign-on screen with 'User not found. Try again ...' and the cursor on the User ID field.

#### Acceptance criteria

1. If no user security record exists for the entered User ID, then the system shall redisplay the sign-on screen with 'User not found. Try again ...' and the cursor on the User ID field. (rules USPM-BR-012)
2. GIVEN User ID: NOBODY01; Password: PASSWORD WHEN the sign-on function processes these inputs THEN 'User not found. Try again ...' is shown with the cursor on User ID. (USPM-C01-AC-12; USPM-BR-012) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: USPM-REQ-F-012 (error handling)

**Business need (USPM-C01-N-06):** The system shall tell the user why a sign-on failed: 'Wrong Password. Try again ...', 'User not found. Try again ...' or, when the users cannot be checked, 'Unable to verify the User ...'.

**As built today:** If the user security file cannot be read for any reason other than the user not existing, then the system shall redisplay the sign-on screen with 'Unable to verify the User ...' and the cursor on the User ID field.

#### Acceptance criteria

1. If the user security file cannot be read for any reason other than the user not existing, then the system shall redisplay the sign-on screen with 'Unable to verify the User ...' and the cursor on the User ID field. (rules USPM-BR-013)
2. GIVEN User ID: ADMIN001; User security file: closed or unavailable WHEN the sign-on function processes these inputs THEN 'Unable to verify the User ...' is shown with the cursor on User ID. (USPM-C01-AC-13; USPM-BR-013) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: USPM-REQ-F-013 (formatting)

**Business need (USPM-C01-N-07):** The system shall let the user leave from the sign-on screen with the farewell 'Thank you for using CardDemo application...'.

**As built today:** When the user presses PF3 on the sign-on screen, the system shall clear the screen, show 'Thank you for using CardDemo application...' as plain text and end the session without waiting for further sign-on input.

#### Acceptance criteria

1. When the user presses PF3 on the sign-on screen, the system shall clear the screen, show 'Thank you for using CardDemo application...' as plain text and end the session without waiting for further sign-on input. (rules USPM-BR-014)
2. GIVEN Key: PF3 WHEN the sign-on function processes these inputs THEN 'Thank you for using CardDemo application...' is shown and the session ends. (USPM-C01-AC-14; USPM-BR-014) *Legacy interaction: PF3, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 14: USPM-REQ-F-014 (legacy interaction)

**Business need (USPM-C01-N-08):** The system shall answer any unsupported action on the sign-on screen with 'Invalid key pressed. Please see below...' and stay on the sign-on screen.

**As built today:** If the user presses any key other than Enter or PF3 on the sign-on screen, then the system shall redisplay the sign-on screen with 'Invalid key pressed. Please see below...' and wait for input under transaction CC00.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

## Screens and components

### Sign in (S-SIGN-IN)

Sign on with a User ID and password; administrators land on the user list, regular users on the account view (the header navigation replaces the two menus).

Prototype: `ui-reference/index.html#/S-SIGN-IN`. Replaces the legacy screens COSGN0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Sign in to CardDemo | page | Application name; no navigation until signed in |  |  | USPM-REQ-F-001 |
| Signed-out notice | message | Information: 'Thank you for using CardDemo application...' after Sign out |  |  | USPM-REQ-F-013 |
| User ID | text | User ID, up to 8 characters, not case-sensitive; focused first | Required: 'Please enter User ID ...'; unknown ID: 'User not found. Try again ...' (focus returns to User ID) |  | USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-006, USPM-REQ-F-011 |
| Password | password | Password, up to 8 characters, hidden, not case-sensitive | Required: 'Please enter Password ...'; mismatch: 'Wrong Password. Try again ...' (focus returns to Password) |  | USPM-REQ-F-005, USPM-REQ-F-010 |
| Sign in | button | Checks the credentials and opens the user list for an administrator or the account view for anyone else; only Enter submits, other keys do nothing (replacing 'Invalid key pressed. Please see below...') |  | S-USER-LIST | USPM-REQ-F-002, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-014 |
| Sign-in error | message | Error in an alert region linked to the field to fix, e.g. 'Unable to verify the User ...' when the user file cannot be read |  |  | USPM-REQ-F-012 |

### CardDemo header and navigation (S-APP-SHELL)

New, shared by every screen: the application header and navigation shown once, replacing the transaction, program, title, date and time lines every 3270 screen repeated and the Main and Admin menus' typed option numbers. It shows only the links the signed-in user's role may use and sends anyone without a session to sign in.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Main navigation | nav | The domain's screens as links, grouped Accounts and User administration; the current screen is marked; User administration appears only for administrators |  |  | USPM-REQ-F-008, USPM-REQ-F-009 |
| Sign out | button | Ends the session and returns to sign-in with the farewell message |  | S-SIGN-IN | USPM-REQ-F-013 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-015 Reject unsupported key with invalid-key message: an unsupported key.

## Data models

#### CSUSR01Y

File record of COSGN00C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters | string | VARCHAR(23) |  |

- COCOM01Y (working storage of COSGN00C): see data-contracts.md.
- COTTL01Y (working storage of COSGN00C): see data-contracts.md.
- CSDAT01Y (working storage of COSGN00C): see data-contracts.md.
- CSMSG01Y (working storage of COSGN00C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-001 | Sign-on screen conversation lifecycle and key handling | formatting | WHEN transaction CC00 starts with no session data, THE sign-on function SHALL show an empty sign-on screen with the cursor on the User ID field and wait for input under transaction CC00. | high | app/cbl/COSGN00C.cbl:75-102, app/cbl/COSGN00C.cbl:162-172, app/cpy/CSMSG01Y.cpy:18-21, app/cbl/COSGN00C.cbl:37 |
| USPM-BR-002 | Route Enter key to credential processing | business rule | WHEN the user presses Enter on the sign-on screen, THE sign-on function SHALL check the entered User ID and Password and verify them against the user security file. | high | app/cbl/COSGN00C.cbl:75-102, app/cbl/COSGN00C.cbl:162-172, app/cpy/CSMSG01Y.cpy:18-21, app/cbl/COSGN00C.cbl:37 |
| USPM-BR-003 | Normalize credentials to upper case | design note | WHEN the sign-on screen is submitted with both User ID and Password entered, THE sign-on function SHALL convert both to upper case and pass the upper-cased User ID on as the user of the session (CDEMO-USER-ID). | high | app/cbl/COSGN00C.cbl:132-140, app/cbl/COSGN00C.cbl:209-257, app/cbl/COSGN00C.cbl:39, app/cpy/COCOM01Y.cpy:27-28 |
| USPM-BR-004 | Reject sign-on with missing user ID | business rule | WHEN the sign-on screen is submitted with Enter and the User ID is empty, THE sign-on function SHALL redisplay the sign-on screen with 'Please enter User ID ...', put the cursor on the User ID field and not check the user security file. | high | app/cbl/COSGN00C.cbl:117-130, app/cbl/COSGN00C.cbl:138-140 |
| USPM-BR-005 | Reject sign-on with missing password | business rule | WHEN the sign-on screen is submitted with Enter, a User ID is entered and the Password is empty, THE sign-on function SHALL redisplay the sign-on screen with 'Please enter Password ...', put the cursor on the Password field and not check the user security file. | high | app/cbl/COSGN00C.cbl:117-130, app/cbl/COSGN00C.cbl:138-140 |
| USPM-BR-006 | Look up user security record | design note | WHEN no entry error was found on the sign-on screen, THE sign-on function SHALL look up the entered User ID in the user security file (USRSEC). | high | app/cbl/COSGN00C.cbl:132-140, app/cbl/COSGN00C.cbl:209-257, app/cbl/COSGN00C.cbl:39, app/cpy/COCOM01Y.cpy:27-28 |
| USPM-BR-007 | Role-based routing to admin or regular menu after sign-on | design note | WHEN a user's password matches the security file record (user security file USRSEC), THE sign-on screen SHALL record the session details (from-transaction 'CC00', from-program 'COSGN00C', the upper-cased user ID, the user's type from the security record, and program context 0 meaning first entry) before handing control to a menu. | medium | app/cbl/COSGN00C.cbl:223-240, app/cbl/COSGN00C.cbl:36-37, app/cpy/COCOM01Y.cpy:27-31, app/cbl/COSGN00C.cbl:132-134 |
| USPM-BR-008 | Credential verification against the user security file (case-insensitive input) | business rule | WHEN the user is found and the stored password equals the upper-cased entered password, THE sign-on function SHALL sign the user on, sending a user of type 'A' to the administrator menu (COADM01C) and any other user to the main menu (COMEN01C). | high | app/cbl/COSGN00C.cbl:132-140, app/cbl/COSGN00C.cbl:209-257, app/cbl/COSGN00C.cbl:39, app/cpy/COCOM01Y.cpy:27-28 |
| USPM-BR-009 | Role-based routing to admin or regular menu after sign-on | business rule | WHEN a user signs on with a matching password and the user type on the security record is 'A', THE sign-on screen SHALL transfer control to the admin menu (COADM01C). | medium | app/cbl/COSGN00C.cbl:223-240, app/cbl/COSGN00C.cbl:36-37, app/cpy/COCOM01Y.cpy:27-31, app/cbl/COSGN00C.cbl:132-134 |
| USPM-BR-010 | Role-based routing to admin or regular menu after sign-on | business rule | WHEN a user signs on with a matching password and the user type on the security record is anything other than 'A' (including 'U'), THE sign-on screen SHALL transfer control to the regular main menu (COMEN01C). | medium | app/cbl/COSGN00C.cbl:223-240, app/cbl/COSGN00C.cbl:36-37, app/cpy/COCOM01Y.cpy:27-31, app/cbl/COSGN00C.cbl:132-134 |
| USPM-BR-011 | Reject wrong password | business rule | WHEN the user is found but the stored password differs from the upper-cased entered password, THE sign-on function SHALL redisplay the sign-on screen with 'Wrong Password. Try again ...' and the cursor on the Password field. | high | app/cbl/COSGN00C.cbl:132-140, app/cbl/COSGN00C.cbl:209-257, app/cbl/COSGN00C.cbl:39, app/cpy/COCOM01Y.cpy:27-28 |
| USPM-BR-012 | Reject unknown user | business rule | WHEN no user security record exists for the entered User ID, THE sign-on function SHALL redisplay the sign-on screen with 'User not found. Try again ...' and the cursor on the User ID field. | high | app/cbl/COSGN00C.cbl:132-140, app/cbl/COSGN00C.cbl:209-257, app/cbl/COSGN00C.cbl:39, app/cpy/COCOM01Y.cpy:27-28 |
| USPM-BR-013 | Credential verification against the user security file (case-insensitive input) | error handling | WHEN the user security file cannot be read for any reason other than the user not existing, THE sign-on function SHALL redisplay the sign-on screen with 'Unable to verify the User ...' and the cursor on the User ID field. | high | app/cbl/COSGN00C.cbl:132-140, app/cbl/COSGN00C.cbl:209-257, app/cbl/COSGN00C.cbl:39, app/cpy/COCOM01Y.cpy:27-28 |
| USPM-BR-014 | Show farewell message on exit key | formatting | WHEN the user presses PF3 on the sign-on screen, THE sign-on function SHALL clear the screen, show 'Thank you for using CardDemo application...' as plain text and end the session without waiting for further sign-on input. | high | app/cbl/COSGN00C.cbl:75-102, app/cbl/COSGN00C.cbl:162-172, app/cpy/CSMSG01Y.cpy:18-21, app/cbl/COSGN00C.cbl:37 |
| USPM-BR-015 | Reject unsupported key with invalid-key message | legacy interaction | WHEN the user presses any key other than Enter or PF3 on the sign-on screen, THE sign-on function SHALL redisplay the sign-on screen with 'Invalid key pressed. Please see below...' and wait for input under transaction CC00. | high | app/cbl/COSGN00C.cbl:75-102, app/cbl/COSGN00C.cbl:162-172, app/cpy/CSMSG01Y.cpy:18-21, app/cbl/COSGN00C.cbl:37 |

### Worked examples

- USPM-BR-001: Transaction = CC00; Session data = none → A blank sign-on screen is shown with the cursor on User ID.
- USPM-BR-002: Key = Enter; User ID = ADMIN001; Password = PASSWORD → The credentials are checked and, if correct, the user is signed on.
- USPM-BR-004: User ID = ; Password = → 'Please enter User ID ...' is shown with the cursor on User ID.
- USPM-BR-005: User ID = USER0001; Password = → 'Please enter Password ...' is shown with the cursor on Password.
- USPM-BR-006: User ID = → 'Please enter User ID ...' is shown and the user security file is not read.
- USPM-BR-008: User ID = admin001; Entered password = password; Stored password = PASSWORD; User type = A → The administrator menu is shown.
- USPM-BR-008: User ID = USER0001; Entered password = PASSWORD; Stored password = PASSWORD; User type = U → The main menu is shown.
- USPM-BR-009: User type on record = A; Password matches = yes → The user is taken to the admin menu COADM01C.
- USPM-BR-010: User type on record = U; Password matches = yes → The user is taken to the main menu COMEN01C.
- USPM-BR-010: User type on record = X; Password matches = yes → The user is taken to the main menu COMEN01C, not the admin menu.
- USPM-BR-011: User ID = ADMIN001; Entered password = secret; Stored password = PASSWORD → 'Wrong Password. Try again ...' is shown with the cursor on Password.
- USPM-BR-012: User ID = NOBODY01; Password = PASSWORD → 'User not found. Try again ...' is shown with the cursor on User ID.
- USPM-BR-013: User ID = ADMIN001; User security file = closed or unavailable → 'Unable to verify the User ...' is shown with the cursor on User ID.
- USPM-BR-014: Key = PF3 → 'Thank you for using CardDemo application...' is shown and the session ends.
- USPM-BR-015: Key = PF5 → The sign-on screen is shown again with 'Invalid key pressed. Please see below...'.

## Decision tables

#### Sign-on outcome

| Key pressed | User ID | Password | User security record | Password matches | User type | Sign-on result | Rule |
|---|---|---|---|---|---|---|---|
| PF3 | - | - | - | - | - | Clear screen, show 'Thank you for using CardDemo application...', end session | USPM-BR-014 |
| Other than Enter or PF3 | - | - | - | - | - | Redisplay with 'Invalid key pressed. Please see below...' | USPM-BR-015 |
| Enter | Empty | - | - | - | - | 'Please enter User ID ...', cursor on User ID, file not checked | USPM-BR-004 |
| Enter | Entered | Empty | - | - | - | 'Please enter Password ...', cursor on Password, file not checked | USPM-BR-005 |
| Enter | Entered | Entered | Not found | - | - | 'User not found. Try again ...', cursor on User ID | USPM-BR-012 |
| Enter | Entered | Entered | Cannot be read (other reason) | - | - | 'Unable to verify the User ...', cursor on User ID | USPM-BR-013 |
| Enter | Entered | Entered | Found | No | - | 'Wrong Password. Try again ...', cursor on Password | USPM-BR-011 |
| Enter | Entered | Entered | Found | Yes | 'A' | Record session details, go to admin menu | USPM-BR-009 |
| Enter | Entered | Entered | Found | Yes | Anything other than 'A' (including 'U') | Record session details, go to regular main menu | USPM-BR-010 |


## Design notes

- USPM-BR-003: Upper-case the User ID and password before the lookup and comparison, and carry the upper-cased User ID as the authenticated principal of the session.
- USPM-BR-006: Look the user up by User ID with a single keyed read of the user store. Treat 'not found' separately from any other read failure so that each gets its own message.
- USPM-BR-007: When sign-on succeeds, create the session context (user ID, user type, origin = sign-on, first-entry flag) that the menus and later screens read. The server keeps it, for example in a session or a token's claims.

## Open questions

- SME-163: On the sign-on screen, a first visit, the Enter key and any other key are all handled outside the sign-off step that shows the farewell message. What should happen in each of these cases? (Security team) On USPM-BR-014.
- SME-164: When looking up a user's security record at sign-on fails for a reason other than 'user not found', what message should the user see, and what should the system do? (Security team) On USPM-BR-003, USPM-BR-006, USPM-BR-011, USPM-BR-012, USPM-BR-004, USPM-BR-005, USPM-BR-002, USPM-BR-015.
- SME-165: After a successful sign-on, where should the user be taken, and what session information should carry forward? (Business analyst) On USPM-BR-003, USPM-BR-006, USPM-BR-011, USPM-BR-012, USPM-BR-004, USPM-BR-005, USPM-BR-002, USPM-BR-015.
- SME-166: What should pressing PF3 on the sign-on screen do? (Business analyst) On USPM-BR-003, USPM-BR-006, USPM-BR-011, USPM-BR-012, USPM-BR-004, USPM-BR-005, USPM-BR-002, USPM-BR-015.
- SME-167: Passwords are stored and compared as plain text, and the entered password is converted to upper case first, so passwords are not case-sensitive. Should the new system keep this, or verify credentials a different way? (Security team) On USPM-BR-003, USPM-BR-006, USPM-BR-011, USPM-BR-012, USPM-BR-004, USPM-BR-005, USPM-BR-002, USPM-BR-015.
- DEF-016: Confirm this is deliberate: Passwords are kept and compared in plain text, and the entered password is upper-cased before comparison, so passwords are case-insensitive and a stored password with lower-case letters can never match. (Subject-matter expert) On USPM-BR-003, USPM-BR-006, USPM-BR-011, USPM-BR-012, USPM-BR-013.
- DEF-175: Confirm this is deliberate: Any user type other than 'A' (blank or an unexpected code) is treated as a regular user and given the main menu; the type is never checked to be 'U'. (Subject-matter expert) On USPM-BR-010.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (16 in all).
