# Implementation plan: Sign on and route by user type (USPM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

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

## Data model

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

## Design notes

- USPM-BR-003: Upper-case the User ID and password before the lookup and comparison, and carry the upper-cased User ID as the authenticated principal of the session.
- USPM-BR-006: Look the user up by User ID with a single keyed read of the user store. Treat 'not found' separately from any other read failure so that each gets its own message.
- USPM-BR-007: When sign-on succeeds, create the session context (user ID, user type, origin = sign-on, first-entry flag) that the menus and later screens read. The server keeps it, for example in a session or a token's claims.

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

