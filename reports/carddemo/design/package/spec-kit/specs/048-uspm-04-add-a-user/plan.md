# Implementation plan: Add a user (USPM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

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

## Data model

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

## Design notes

None.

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

