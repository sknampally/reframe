# Feature specification: Sign on and route by user type

**Feature:** USPM-C01 · User Security Profile Management · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C01)

As a CardDemo user, I want to sign on with my User ID and Password, so that I reach the admin menu or the main menu that matches my user type.

Lets every CardDemo user sign on with their User ID and password. Administrators go to the administrator menu and everyone else goes to the main menu. User ID and password are not case-sensitive. Sign-on must never let anyone in without an exact password match, and must never send a non-administrator to the administrator menu.

**Acceptance scenarios:**

1. **Given** Transaction: CC00; Session data: none, **when** the sign-on function processes these inputs, **then** A blank sign-on screen is shown with the cursor on User ID. (USPM-C01-AC-01)
2. **Given** Key: Enter; User ID: ADMIN001; Password: PASSWORD, **when** the sign-on function processes these inputs, **then** The credentials are checked and, if correct, the user is signed on. (USPM-C01-AC-02)
3. **Given** User ID: ""; Password: "", **when** the sign-on function processes these inputs, **then** 'Please enter User ID ...' is shown with the cursor on User ID. (USPM-C01-AC-03)
4. **Given** User ID: USER0001; Password: "", **when** the sign-on function processes these inputs, **then** 'Please enter Password ...' is shown with the cursor on Password. (USPM-C01-AC-04)
5. **Given** User ID: "", **when** the sign-on function processes these inputs, **then** 'Please enter User ID ...' is shown and the user security file is not read. (USPM-C01-AC-05)
6. **Given** User ID: admin001; Entered password: password; Stored password: PASSWORD; User type: A, **when** the sign-on function processes these inputs, **then** The administrator menu is shown. (USPM-C01-AC-06)
7. **Given** User ID: USER0001; Entered password: PASSWORD; Stored password: PASSWORD; User type: U, **when** the sign-on function processes these inputs, **then** The main menu is shown. (USPM-C01-AC-07)
8. **Given** User type on record: A; Password matches: yes, **when** the sign-on screen processes these inputs, **then** The user is taken to the admin menu COADM01C. (USPM-C01-AC-08)
9. **Given** User type on record: U; Password matches: yes, **when** the sign-on screen processes these inputs, **then** The user is taken to the main menu COMEN01C. (USPM-C01-AC-09)
10. **Given** User type on record: X; Password matches: yes, **when** the sign-on screen processes these inputs, **then** The user is taken to the main menu COMEN01C, not the admin menu. (USPM-C01-AC-10)
11. **Given** User ID: ADMIN001; Entered password: secret; Stored password: PASSWORD, **when** the sign-on function processes these inputs, **then** 'Wrong Password. Try again ...' is shown with the cursor on Password. (USPM-C01-AC-11)
12. **Given** User ID: NOBODY01; Password: PASSWORD, **when** the sign-on function processes these inputs, **then** 'User not found. Try again ...' is shown with the cursor on User ID. (USPM-C01-AC-12)
13. **Given** User ID: ADMIN001; User security file: closed or unavailable, **when** the sign-on function processes these inputs, **then** 'Unable to verify the User ...' is shown with the cursor on User ID. (USPM-C01-AC-13)
14. **Given** Key: PF3, **when** the sign-on function processes these inputs, **then** 'Thank you for using CardDemo application...' is shown and the session ends. (USPM-C01-AC-14)
15. **Given** A registered user USER0001 whose stored password is 'PASSWORD', **when** the user signs on with User ID 'user0001' and password 'password', **then** the sign-on succeeds and the session's user is 'USER0001' (USPM-C01-AC-15)
16. **Given** A registered user ADMIN001 with stored password 'PASSWORD' and user type 'A', **when** the user signs on with User ID 'admin001' and password 'password', **then** before the menu is shown, the session records that it came from the sign-on screen, the user ID 'ADMIN001', the user type 'A', and that the menu is being entered for the first time (USPM-C01-AC-16)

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

### Functional requirements

- **USPM-REQ-F-001** (formatting): The system shall greet a user who has no session with an empty sign-on screen, ready for the User ID. *As built today:* When transaction CC00 starts with no session data, the system shall show an empty sign-on screen with the cursor on the User ID field and wait for input under transaction CC00. Rules: USPM-BR-001.
- **USPM-REQ-F-002** (business rule): The system shall sign a user on only when the entered User ID belongs to a registered user and the entered password matches that user's password. *As built today:* When the user presses Enter on the sign-on screen, the system shall check the entered User ID and Password and verify them against the user security file. Rules: USPM-BR-002.
- **USPM-REQ-F-003** (design note): The system shall treat the User ID and password as case-insensitive by upper-casing both, and shall identify the signed-on user by the upper-cased User ID. *As built today:* When the sign-on screen is submitted with both User ID and Password entered, the system shall convert both to upper case and pass the upper-cased User ID on as the user of the session. Rules: USPM-BR-003.
- **USPM-REQ-F-004** (business rule): The system shall refuse a sign-on with a missing User ID ('Please enter User ID ...') or a missing password ('Please enter Password ...') without checking the credentials. *As built today:* If the sign-on screen is submitted with Enter and the User ID is empty, then the system shall redisplay the sign-on screen with 'Please enter User ID ...', put the cursor on the User ID field and not check the user security file. Rules: USPM-BR-004.
- **USPM-REQ-F-005** (business rule): The system shall refuse a sign-on with a missing User ID ('Please enter User ID ...') or a missing password ('Please enter Password ...') without checking the credentials. *As built today:* If the sign-on screen is submitted with Enter, a User ID is entered and the Password is empty, then the system shall redisplay the sign-on screen with 'Please enter Password ...', put the cursor on the Password field and not check the user security file. Rules: USPM-BR-005.
- **USPM-REQ-F-006** (design note): The system shall sign a user on only when the entered User ID belongs to a registered user and the entered password matches that user's password. *As built today:* When no entry error was found on the sign-on screen, the system shall look up the entered User ID in the user security file. Rules: USPM-BR-006.
- **USPM-REQ-F-007** (business rule): The system shall start a signed-on user's session knowing who they are and their user type, and shall send users of type 'A' to the administrator menu and all other users to the main menu. *As built today:* When the user is found and the stored password equals the upper-cased entered password, the system shall record the session details (from-transaction 'CC00', from-program 'COSGN00C', the upper-cased user ID, the user's type from the security record, and program context 0 meaning first entry) before handing control to a menu. Rules: USPM-BR-007, USPM-BR-008.
- **USPM-REQ-F-008** (business rule): The system shall start a signed-on user's session knowing who they are and their user type, and shall send users of type 'A' to the administrator menu and all other users to the main menu. *As built today:* When a user signs on with a matching password and the user type on the security record is 'A', the system shall transfer control to the admin menu. Rules: USPM-BR-009, USPM-BR-008.
- **USPM-REQ-F-009** (business rule): The system shall start a signed-on user's session knowing who they are and their user type, and shall send users of type 'A' to the administrator menu and all other users to the main menu. *As built today:* When a user signs on with a matching password and the user type on the security record is anything other than 'A' (including 'U'), the system shall transfer control to the regular main menu. Rules: USPM-BR-010, USPM-BR-008.
- **USPM-REQ-F-010** (business rule): The system shall tell the user why a sign-on failed: 'Wrong Password. Try again ...', 'User not found. Try again ...' or, when the users cannot be checked, 'Unable to verify the User ...'. *As built today:* If the user is found but the stored password differs from the upper-cased entered password, then the system shall redisplay the sign-on screen with 'Wrong Password. Try again ...' and the cursor on the Password field. Rules: USPM-BR-011.
- **USPM-REQ-F-011** (business rule): The system shall tell the user why a sign-on failed: 'Wrong Password. Try again ...', 'User not found. Try again ...' or, when the users cannot be checked, 'Unable to verify the User ...'. *As built today:* If no user security record exists for the entered User ID, then the system shall redisplay the sign-on screen with 'User not found. Try again ...' and the cursor on the User ID field. Rules: USPM-BR-012.
- **USPM-REQ-F-012** (error handling): The system shall tell the user why a sign-on failed: 'Wrong Password. Try again ...', 'User not found. Try again ...' or, when the users cannot be checked, 'Unable to verify the User ...'. *As built today:* If the user security file cannot be read for any reason other than the user not existing, then the system shall redisplay the sign-on screen with 'Unable to verify the User ...' and the cursor on the User ID field. Rules: USPM-BR-013.
- **USPM-REQ-F-013** (formatting): The system shall let the user leave from the sign-on screen with the farewell 'Thank you for using CardDemo application...'. *As built today:* When the user presses PF3 on the sign-on screen, the system shall clear the screen, show 'Thank you for using CardDemo application...' as plain text and end the session without waiting for further sign-on input. Rules: USPM-BR-014.
- **USPM-REQ-F-014** (legacy interaction): The system shall answer any unsupported action on the sign-on screen with 'Invalid key pressed. Please see below...' and stay on the sign-on screen. *As built today:* If the user presses any key other than Enter or PF3 on the sign-on screen, then the system shall redisplay the sign-on screen with 'Invalid key pressed. Please see below...' and wait for input under transaction CC00. Rules: USPM-BR-015.

### Business rules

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

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-163: On the sign-on screen, a first visit, the Enter key and any other key are all handled outside the sign-off step that shows the farewell message. What should happen in each of these cases? (Security team) On USPM-BR-014.
- SME-164: When looking up a user's security record at sign-on fails for a reason other than 'user not found', what message should the user see, and what should the system do? (Security team) On USPM-BR-003, USPM-BR-006, USPM-BR-011, USPM-BR-012, USPM-BR-004, USPM-BR-005, USPM-BR-002, USPM-BR-015.
- SME-165: After a successful sign-on, where should the user be taken, and what session information should carry forward? (Business analyst) On USPM-BR-003, USPM-BR-006, USPM-BR-011, USPM-BR-012, USPM-BR-004, USPM-BR-005, USPM-BR-002, USPM-BR-015.
- SME-166: What should pressing PF3 on the sign-on screen do? (Business analyst) On USPM-BR-003, USPM-BR-006, USPM-BR-011, USPM-BR-012, USPM-BR-004, USPM-BR-005, USPM-BR-002, USPM-BR-015.
- SME-167: Passwords are stored and compared as plain text, and the entered password is converted to upper case first, so passwords are not case-sensitive. Should the new system keep this, or verify credentials a different way? (Security team) On USPM-BR-003, USPM-BR-006, USPM-BR-011, USPM-BR-012, USPM-BR-004, USPM-BR-005, USPM-BR-002, USPM-BR-015.
- DEF-016: Confirm this is deliberate: Passwords are kept and compared in plain text, and the entered password is upper-cased before comparison, so passwords are case-insensitive and a stored password with lower-case letters can never match. (Subject-matter expert) On USPM-BR-003, USPM-BR-006, USPM-BR-011, USPM-BR-012, USPM-BR-013.
- DEF-175: Confirm this is deliberate: Any user type other than 'A' (blank or an unexpected code) is treated as a regular user and given the main menu; the type is never checked to be 'U'. (Subject-matter expert) On USPM-BR-010.

### Decision table gaps

None.
