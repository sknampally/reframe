# Implementation plan: Browse the user list (USPM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Users (S-USER-LIST)

Find users and act on them from the row: Edit opens the user, Delete confirms in a dialog showing the user's details. Replaces the U/D selection letters, F7/F8 paging and the separate Delete User screen.

Prototype: `ui-reference/index.html#/S-USER-LIST`. Replaces the legacy screens COUSR0A, COUSR3A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find user by ID | search | Starts the list at this User ID (blank lists from the first user) | Looking up one user: blank: 'User ID can NOT be empty...'; unknown: 'User ID NOT found...' |  | USPM-REQ-F-018 |
| Users | table | User ID, first name, last name, user type (Administrator / Regular); 10 rows per page, in User ID order |  |  | USPM-REQ-F-016, USPM-REQ-F-019 |
| Edit | button | Opens that user for update; only Edit and Delete are offered, so 'Invalid selection. Valid values are U and D' and 'Invalid key pressed. Please see below...' cannot arise |  | S-USER-EDIT | USPM-REQ-F-017, USPM-REQ-F-032, USPM-REQ-F-033 |
| Pages | table | Previous / Next and the page number; Previous is disabled on the first page and Next on the last (replacing 'You are already at the top/bottom of the page...') |  |  | USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024, USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029 |
| List message | message | Success after add, update or delete (e.g. 'User <id> has been deleted ...'); error 'Unable to lookup User...' |  |  | USPM-REQ-F-030 |

### CardDemo header and navigation (S-APP-SHELL)

New, shared by every screen: the application header and navigation shown once, replacing the transaction, program, title, date and time lines every 3270 screen repeated and the Main and Admin menus' typed option numbers. It shows only the links the signed-in user's role may use and sends anyone without a session to sign in.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Main navigation | nav | The domain's screens as links, grouped Accounts and User administration; the current screen is marked; User administration appears only for administrators |  |  | USPM-REQ-F-031, USPM-REQ-N-001 |
| Users | link |  |  | S-USER-LIST | USPM-REQ-N-001 |
| Session required | message | Any screen opened without a signed-in session goes to the sign-in screen instead |  | S-SIGN-IN | USPM-REQ-F-015 |

Also in its journeys, with nothing of this capability: Edit user (S-USER-EDIT).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-019 Route user list request by entry state: a paging key.
- USPM-BR-020 Start list from requested user ID: a paging key.
- USPM-BR-027 Page user list forward on PF8: a paging key.
- USPM-BR-028 Page user list forward on PF8: a paging key, an exit key.
- USPM-BR-029 Warn already at bottom of list: a paging key.
- USPM-BR-030 Warn already at top of list: a paging key.
- USPM-BR-031 Page user list backward on PF7: a paging key.
- USPM-BR-036 User list requires an active session; exit routes: an exit key.
- USPM-BR-037 Reject unsupported key on user list: an unsupported key, a paging key.

## Data model

#### CSUSR01Y

File record of COUSR00C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters | string | VARCHAR(23) |  |

- COCOM01Y (working storage of COUSR00C): see data-contracts.md.
- COTTL01Y (working storage of COUSR00C): see data-contracts.md.
- CSDAT01Y (working storage of COUSR00C): see data-contracts.md.
- CSMSG01Y (working storage of COUSR00C): see data-contracts.md.

## Design notes

- USPM-BR-023: Keep the first User ID on the page as the cursor for Back (keyset pagination: the 10 IDs below it in descending order, shown ascending).
- USPM-BR-024: Keep the last User ID on the page as the cursor for Next (keyset pagination: IDs greater than it, ascending, limit 10, plus one look-ahead row to decide whether a next page exists).
- USPM-BR-038: When leaving the list, pass navigation context to the target screen (origin = user list, first entry) so that its Back returns here. Fall back to sign-on when there is no target or no session.

## Decision tables

#### User list key handling and paging

| Key pressed | Current page number | Next-page indicator | List action | Rule |
|---|---|---|---|---|
| Enter | - | - | Page number 0, start at search user ID (or first user), build page forward | USPM-BR-021 |
| PF8 | - | 'N' | Leave list as shown, 'You are already at the bottom of the page...' | USPM-BR-028 |
| PF8 | - | Next page available | Restart after last user ID shown, show next page | USPM-BR-027 |
| PF7 | 1 or lower | - | 'You are already at the top of the page...', redisplay current list | USPM-BR-030 |
| PF7 | Above 1 | - | Read backwards from first user ID shown, fill rows 10 down to 1, mark next page available | USPM-BR-031 |
| PF3 | - | - | Return to Admin menu | USPM-BR-036 |
| Other key | - | - | Show list as it was with 'Invalid key pressed. Please see below...' | USPM-BR-037 |

