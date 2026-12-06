# Design: Add a user (USPM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets an administrator register a new CardDemo user with first name, last name, User ID, password and user type, so that the user can sign on. All five fields are required. The capability must never overwrite an existing user's record when the User ID is already taken.

Runs as online. Journeys: J05.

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