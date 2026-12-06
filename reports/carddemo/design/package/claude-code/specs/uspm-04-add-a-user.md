# Add a user (USPM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Lets an administrator register a new CardDemo user with first name, last name, User ID, password and user type, so that the user can sign on. All five fields are required. The capability must never overwrite an existing user's record when the User ID is already taken.

**User story:** As an administrator, I want to add a new user with their name, User ID, password and user type, so that they can sign on to CardDemo.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C04-N-01**: The system shall offer Add User only within a signed-on session, from the administrator menu, and shall send anyone without a session to sign-on. (restates USPM-REQ-F-039, USPM-REQ-N-002)
- **USPM-C04-N-02**: The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted. (restates USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045)
- **USPM-C04-N-03**: The system shall register the new user under their User ID with the first name, last name, password and user type as entered, the password kept exactly as typed. (restates USPM-REQ-F-046, USPM-REQ-N-003)
- **USPM-C04-N-04**: The system shall confirm a successful addition with 'User <User ID> has been added ...' and clear the form for the next user. (restates USPM-REQ-F-047)
- **USPM-C04-N-05**: The system shall refuse a User ID that already exists ('User ID already exist...'), keeping what was entered, and shall report any other failure as 'Unable to Add User...'. In both cases no user is added. (restates USPM-REQ-F-048, USPM-REQ-F-049)

## Requirements

### Requirement 1: USPM-REQ-F-039 (business rule)

**Business need (USPM-C04-N-01):** The system shall offer Add User only within a signed-on session, from the administrator menu, and shall send anyone without a session to sign-on.

**As built today:** When the Add User or View User transaction starts without session data, the system shall transfer control to the sign-on program instead of showing the screen.

#### Acceptance criteria

1. When the Add User or View User transaction starts without session data, the system shall transfer control to the sign-on program instead of showing the screen. (rules USPM-BR-045)
2. GIVEN transaction: CU01 typed on a blank terminal WHEN the user administration screens processes these inputs THEN The sign-on screen is shown (USPM-C04-AC-01; USPM-BR-045)

### Requirement 2: USPM-REQ-N-002 (business rule)

**Business need (USPM-C04-N-01):** The system shall offer Add User only within a signed-on session, from the administrator menu, and shall send anyone without a session to sign-on.

**As built today:** While session data is present, the system shall show the Add User screen without checking the session's user type, administrators alone reaching it only because sign-on sends only admin users to the admin menu that offers it.

#### Acceptance criteria

1. While session data is present, the system shall show the Add User screen without checking the session's user type, administrators alone reaching it only because sign-on sends only admin users to the admin menu that offers it. (rules USPM-BR-046)
2. GIVEN route: Admin menu option 2; session user type: A WHEN the Add User program processes these inputs THEN Add User screen shown (USPM-C04-AC-02; USPM-BR-046)

### Requirement 3: USPM-REQ-F-040 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** When an administrator presses Enter on the Add User screen, the system shall check the fields in the order First Name, Last Name, User ID, Password, User Type, report only the first one that is blank, place the cursor on that field and add no user.

#### Acceptance criteria

1. When an administrator presses Enter on the Add User screen, the system shall check the fields in the order First Name, Last Name, User ID, Password, User Type, report only the first one that is blank, place the cursor on that field and add no user. (rules USPM-BR-047)
2. GIVEN First Name: blank; Last Name: blank WHEN the Add User function processes these inputs THEN Only 'First Name can NOT be empty...' is shown, cursor on First Name; no user added (USPM-C04-AC-03; USPM-BR-047) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN First Name: JANE; Last Name: blank; User ID: JDOE0001; Password: set; User Type: U WHEN the Add User function processes these inputs THEN 'Last Name can NOT be empty...' is shown, cursor on Last Name; no user added (USPM-C04-AC-04; USPM-BR-047) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-041 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** If the First Name is blank, then the system shall show 'First Name can NOT be empty...' with the cursor on First Name and add no user.

#### Acceptance criteria

1. If the First Name is blank, then the system shall show 'First Name can NOT be empty...' with the cursor on First Name and add no user. (rules USPM-BR-048)
2. GIVEN First Name: blank WHEN the Add User function processes these inputs THEN 'First Name can NOT be empty...'; no user added (USPM-C04-AC-05; USPM-BR-048) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-042 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** If the First Name is entered and the Last Name is blank, then the system shall show 'Last Name can NOT be empty...' with the cursor on Last Name and add no user.

#### Acceptance criteria

1. If the First Name is entered and the Last Name is blank, then the system shall show 'Last Name can NOT be empty...' with the cursor on Last Name and add no user. (rules USPM-BR-049)
2. GIVEN First Name: JANE; Last Name: blank WHEN the Add User function processes these inputs THEN 'Last Name can NOT be empty...'; no user added (USPM-C04-AC-06; USPM-BR-049) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: USPM-REQ-F-043 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** If both names are entered and the User ID is blank, then the system shall show 'User ID can NOT be empty...' with the cursor on User ID and add no user.

#### Acceptance criteria

1. If both names are entered and the User ID is blank, then the system shall show 'User ID can NOT be empty...' with the cursor on User ID and add no user. (rules USPM-BR-050)
2. GIVEN First Name: JANE; Last Name: DOE; User ID: blank WHEN the Add User function processes these inputs THEN 'User ID can NOT be empty...'; no user added (USPM-C04-AC-07; USPM-BR-050) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: USPM-REQ-F-044 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** If both names and the User ID are entered and the Password is blank, then the system shall show 'Password can NOT be empty...' with the cursor on Password and add no user.

#### Acceptance criteria

1. If both names and the User ID are entered and the Password is blank, then the system shall show 'Password can NOT be empty...' with the cursor on Password and add no user. (rules USPM-BR-051)
2. GIVEN First Name: JANE; Last Name: DOE; User ID: JDOE0001; Password: blank WHEN the Add User function processes these inputs THEN 'Password can NOT be empty...'; no user added (USPM-C04-AC-08; USPM-BR-051) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: USPM-REQ-F-045 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** If all other fields are entered and the User Type is blank, then the system shall show 'User Type can NOT be empty...' with the cursor on User Type and add no user, accepting any non-blank one-character value as User Type.

#### Acceptance criteria

1. If all other fields are entered and the User Type is blank, then the system shall show 'User Type can NOT be empty...' with the cursor on User Type and add no user, accepting any non-blank one-character value as User Type. (rules USPM-BR-052)
2. GIVEN User Type: blank; other fields: all entered WHEN the Add User function processes these inputs THEN 'User Type can NOT be empty...'; no user added (USPM-C04-AC-09; USPM-BR-052) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN User Type: X; other fields: all entered WHEN the Add User function processes these inputs THEN No validation message; the add proceeds with user type 'X' (USPM-C04-AC-10; USPM-BR-052) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: USPM-REQ-F-046 (business rule)

**Business need (USPM-C04-N-03):** The system shall register the new user under their User ID with the first name, last name, password and user type as entered, the password kept exactly as typed.

**As built today:** When all five fields are entered, the system shall write a new user security record keyed by the User ID, holding the first name, last name, password and user type as entered.

#### Acceptance criteria

1. When all five fields are entered, the system shall write a new user security record keyed by the User ID, holding the first name, last name, password and user type as entered. (rules USPM-BR-053)
2. GIVEN No user USER0010 exists WHEN the administrator adds First Name 'Jane', Last Name 'Doe', User ID 'USER0010', Password 'PASSWORD' and User Type 'U' THEN a user USER0010 exists with first name 'Jane', last name 'Doe', password 'PASSWORD' and user type 'U' (USPM-C04-AC-13; USPM-BR-053)

### Requirement 10: USPM-REQ-N-003 (business rule)

**Business need (USPM-C04-N-03):** The system shall register the new user under their User ID with the first name, last name, password and user type as entered, the password kept exactly as typed.

**As built today:** The system shall store the new user's password exactly as typed, without encryption or hashing.

#### Acceptance criteria

1. The system shall store the new user's password exactly as typed, without encryption or hashing. (rules USPM-BR-054)
2. GIVEN No user USER0011 exists WHEN the administrator adds USER0011 with Password 'Secret12' and the other fields filled in THEN the password stored for USER0011 is 'Secret12' exactly as typed, neither encrypted nor hashed (USPM-C04-AC-14; USPM-BR-054)

### Requirement 11: USPM-REQ-F-047 (formatting)

**Business need (USPM-C04-N-04):** The system shall confirm a successful addition with 'User <User ID> has been added ...' and clear the form for the next user.

**As built today:** When the new user record is written, the system shall clear all fields, put the cursor on First Name and show in green 'User <User ID> has been added ...'.

#### Acceptance criteria

1. When the new user record is written, the system shall clear all fields, put the cursor on First Name and show in green 'User <User ID> has been added ...'. (rules USPM-BR-055)
2. GIVEN No user USER0010 exists WHEN the administrator adds USER0010 with all five fields filled in THEN all fields are cleared, focus is on First Name, and 'User USER0010 has been added ...' is shown in green (USPM-C04-AC-15; USPM-BR-055)

### Requirement 12: USPM-REQ-F-048 (business rule)

**Business need (USPM-C04-N-05):** The system shall refuse a User ID that already exists ('User ID already exist...'), keeping what was entered, and shall report any other failure as 'Unable to Add User...'. In both cases no user is added.

**As built today:** If a user with the same User ID already exists, then the system shall write nothing, show 'User ID already exist...' and place the cursor on User ID, keeping the entered values.

#### Acceptance criteria

1. If a user with the same User ID already exists, then the system shall write nothing, show 'User ID already exist...' and place the cursor on User ID, keeping the entered values. (rules USPM-BR-056)
2. GIVEN User ID: ADMIN001; existing users: ADMIN001 exists WHEN the Add User function processes these inputs THEN 'User ID already exist...'; no record changed (USPM-C04-AC-11; USPM-BR-056) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: USPM-REQ-F-049 (error handling)

**Business need (USPM-C04-N-05):** The system shall refuse a User ID that already exists ('User ID already exist...'), keeping what was entered, and shall report any other failure as 'Unable to Add User...'. In both cases no user is added.

**As built today:** If the write of the new user record fails for any other reason, then the system shall show 'Unable to Add User...' with the cursor on First Name and add no user.

#### Acceptance criteria

1. If the write of the new user record fails for any other reason, then the system shall show 'Unable to Add User...' with the cursor on First Name and add no user. (rules USPM-BR-057)
2. GIVEN user security file: not available WHEN the Add User function processes these inputs THEN 'Unable to Add User...' (USPM-C04-AC-12; USPM-BR-057) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Add user (S-USER-ADD)

Create a user; the form clears after each add so the next one can be typed straight away.

Prototype: `ui-reference/index.html#/S-USER-ADD`. Replaces the legacy screens COUSR1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| New user | form | Every missing field is marked at once, in the order First name, Last name, User ID, Password, User type |  |  | USPM-REQ-F-040, USPM-REQ-N-002 |
| First name | text | Up to 20 characters | 'First Name can NOT be empty...' |  | USPM-REQ-F-041 |
| Last name | text | Up to 20 characters | 'Last Name can NOT be empty...' |  | USPM-REQ-F-042 |
| User ID | text | Up to 8 characters | 'User ID can NOT be empty...'; taken: 'User ID already exist...' |  | USPM-REQ-F-043, USPM-REQ-F-048 |
| Password | password | Up to 8 characters, hidden; stored securely rather than as typed | 'Password can NOT be empty...' |  | USPM-REQ-F-044, USPM-REQ-N-003 |
| User type | radio | Administrator (A) or Regular user (U) | 'User Type can NOT be empty...' |  | USPM-REQ-F-045 |
| Add user | button | Writes the user; another add can follow |  |  | USPM-REQ-F-046 |
| Add result | message | Success: 'User <User ID> has been added ...' and focus returns to First name; error 'Unable to Add User...' |  |  | USPM-REQ-F-047, USPM-REQ-F-049 |

### CardDemo header and navigation (S-APP-SHELL)

New, shared by every screen: the application header and navigation shown once, replacing the transaction, program, title, date and time lines every 3270 screen repeated and the Main and Admin menus' typed option numbers. It shows only the links the signed-in user's role may use and sends anyone without a session to sign in.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Main navigation | nav | The domain's screens as links, grouped Accounts and User administration; the current screen is marked; User administration appears only for administrators |  |  | USPM-REQ-N-002 |
| Session required | message | Any screen opened without a signed-in session goes to the sign-in screen instead |  | S-SIGN-IN | USPM-REQ-F-039, USPM-REQ-N-002 |

Also in its journeys, with nothing of this capability: Users (S-USER-LIST).

## Data models

#### CSUSR01Y

File record of COUSR01C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters | string | VARCHAR(23) |  |

- COCOM01Y (working storage of COUSR01C): see data-contracts.md.
- COTTL01Y (working storage of COUSR01C): see data-contracts.md.
- CSDAT01Y (working storage of COUSR01C): see data-contracts.md.
- CSMSG01Y (working storage of COUSR01C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-045 | User admin screens need an active session; no role check in the program | business rule | WHEN the Add User (CU01) or View User (CU03) transaction starts without session data, THE user administration screens SHALL transfer control to the sign-on program (COSGN00C) instead of showing the screen. | medium | app/cbl/COUSR01C.cbl:78-88, app/cbl/COUSR01C.cbl:165-178, app/cbl/COUSR03C.cbl:90-92, app/cbl/COSGN00C.cbl:227-234 |
| USPM-BR-046 | User admin screens need an active session; no role check in the program | business rule | WHEN session data is present, THE Add User program SHALL show its screen without checking the session's user type; only administrators reach it, because the sign-on sends only admin users to the admin menu that offers it. | medium | app/cbl/COUSR01C.cbl:78-88, app/cbl/COUSR01C.cbl:165-178, app/cbl/COUSR03C.cbl:90-92, app/cbl/COSGN00C.cbl:227-234 |
| USPM-BR-047 | Require first name | business rule | WHEN an administrator presses Enter on the Add User screen, THE Add User function SHALL check the fields in the order First Name, Last Name, User ID, Password, User Type, report only the first one that is blank, place the cursor on that field and add no user. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-048 | Require first name | business rule | WHEN the First Name is blank, THE Add User function SHALL show 'First Name can NOT be empty...' with the cursor on First Name and add no user. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-049 | Require last name | business rule | WHEN the First Name is entered and the Last Name is blank, THE Add User function SHALL show 'Last Name can NOT be empty...' with the cursor on Last Name and add no user. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-050 | Require user ID | business rule | WHEN both names are entered and the User ID is blank, THE Add User function SHALL show 'User ID can NOT be empty...' with the cursor on User ID and add no user. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-051 | Require password | business rule | WHEN both names and the User ID are entered and the Password is blank, THE Add User function SHALL show 'Password can NOT be empty...' with the cursor on Password and add no user. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-052 | Require user type | business rule | WHEN all other fields are entered and the User Type is blank, THE Add User function SHALL show 'User Type can NOT be empty...' with the cursor on User Type and add no user; any non-blank one-character value is accepted. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-053 | Store the new user record | business rule | WHEN all five fields are entered, THE Add User function SHALL write a new user security record (file USRSEC) keyed by the User ID, holding the first name, last name, password and user type as entered. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cbl/COUSR01C.cbl:39 |
| USPM-BR-054 | Store the new user record | business rule | THE Add User function SHALL store the password exactly as typed, without encryption or hashing. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cbl/COUSR01C.cbl:39 |
| USPM-BR-055 | Confirm successful user addition | formatting | WHEN the new user record is written, THE Add User function SHALL clear all fields, put the cursor on First Name and show in green 'User <User ID> has been added ...'. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cbl/COUSR01C.cbl:39 |
| USPM-BR-056 | Reject duplicate user ID | business rule | WHEN a user with the same User ID already exists, THE Add User function SHALL write nothing, show 'User ID already exist...' and place the cursor on User ID, keeping the entered values. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cbl/COUSR01C.cbl:39 |
| USPM-BR-057 | Store the new user record | error handling | WHEN the write fails for any other reason, THE Add User function SHALL show 'Unable to Add User...' with the cursor on First Name and add no user. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cbl/COUSR01C.cbl:39 |

### Worked examples

- USPM-BR-045: transaction = CU01 typed on a blank terminal → The sign-on screen is shown
- USPM-BR-046: route = Admin menu option 2; session user type = A → Add User screen shown
- USPM-BR-047: First Name = blank; Last Name = blank → Only 'First Name can NOT be empty...' is shown, cursor on First Name; no user added
- USPM-BR-047: First Name = JANE; Last Name = blank; User ID = JDOE0001; Password = set; User Type = U → 'Last Name can NOT be empty...' is shown, cursor on Last Name; no user added
- USPM-BR-048: First Name = blank → 'First Name can NOT be empty...'; no user added
- USPM-BR-049: First Name = JANE; Last Name = blank → 'Last Name can NOT be empty...'; no user added
- USPM-BR-050: First Name = JANE; Last Name = DOE; User ID = blank → 'User ID can NOT be empty...'; no user added
- USPM-BR-051: First Name = JANE; Last Name = DOE; User ID = JDOE0001; Password = blank → 'Password can NOT be empty...'; no user added
- USPM-BR-052: User Type = blank; other fields = all entered → 'User Type can NOT be empty...'; no user added
- USPM-BR-052: User Type = X; other fields = all entered → No validation message; the add proceeds with user type 'X'
- USPM-BR-056: User ID = ADMIN001; existing users = ADMIN001 exists → 'User ID already exist...'; no record changed
- USPM-BR-057: user security file = not available → 'Unable to Add User...'

## Decision tables

#### Add User on Enter

| First Name | Last Name | User ID | Password | User Type | Write result | Add User result | Rule |
|---|---|---|---|---|---|---|---|
| Blank | - | - | - | - | - | 'First Name can NOT be empty...', no user added | USPM-BR-048 |
| Entered | Blank | - | - | - | - | 'Last Name can NOT be empty...', no user added | USPM-BR-049 |
| Entered | Entered | Blank | - | - | - | 'User ID can NOT be empty...', no user added | USPM-BR-050 |
| Entered | Entered | Entered | Blank | - | - | 'Password can NOT be empty...', no user added | USPM-BR-051 |
| Entered | Entered | Entered | Entered | Blank | - | 'User Type can NOT be empty...', no user added | USPM-BR-052 |
| Entered | Entered | Entered | Entered | Entered | Written | Record written; fields cleared; green 'User <User ID> has been added ...' | USPM-BR-055 |
| Entered | Entered | Entered | Entered | Entered | User ID already exists | Nothing written; 'User ID already exist...', entered values kept | USPM-BR-056 |
| Entered | Entered | Entered | Entered | Entered | Fails for any other reason | 'Unable to Add User...', no user added | USPM-BR-057 |


## Design notes

None.

## Open questions

- SME-208: Is restricting the user administration screens (list, add, update routing, delete) to the Admin menu enough access control, or must each of these screens itself check that the person is an administrator (user type 'A')? Is admin-only access enforced anywhere else today, such as transaction security? (Information security officer) On USPM-BR-046.
- SME-211: The message confirming a new user was added is shown in green today. Must the new system show success messages in a distinct style, or is that a design choice? (UX / product owner) On USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-055, USPM-BR-056, USPM-BR-057.
- SME-212: When adding a user, the system currently reports only the first missing required field. Should the new system keep that, or list all missing required fields at once? (Product owner) On USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-055, USPM-BR-056, USPM-BR-057.
- SME-213: Should the new system enforce length or format limits on user ID, password, first and last name, and user type, and which user type values are allowed? (Security team) On USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-055, USPM-BR-056, USPM-BR-057.
- DEF-050: Is this intended? User Type is only checked for blank; the screen says '(A=Admin, U=User)' but any other character is accepted and stored, so a user can be created with a type that is neither admin nor regular. (Subject-matter expert) On USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (15 in all).
