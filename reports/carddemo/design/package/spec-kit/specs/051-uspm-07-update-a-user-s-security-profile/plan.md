# Implementation plan: Update a user's security profile (USPM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Edit user (S-USER-EDIT)

Change a user's name, password and type. Opened from a user row, so the user is already loaded; Save stays on the screen, Save and close returns to the list only when the save succeeds.

Prototype: `ui-reference/index.html#/S-USER-EDIT`. Replaces the legacy screens COUSR2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| User ID | display | The user being edited (the key cannot be changed) | Missing: 'User ID can NOT be empty...'; not on file: 'User ID NOT found...' |  | USPM-REQ-F-059 |
| First name | text |  | 'First Name can NOT be empty...' |  | USPM-REQ-F-060 |
| Last name | text |  | 'Last Name can NOT be empty...' |  | USPM-REQ-F-061 |
| Password | password | Hidden; the stored password is never sent to the screen and the new one is stored securely | 'Password can NOT be empty...' |  | USPM-REQ-F-062, USPM-REQ-N-005 |
| User type | radio | Administrator (A) or Regular user (U); only these two can be chosen (the legacy stored any character) | 'User Type can NOT be empty...' |  | USPM-REQ-F-063, USPM-REQ-F-064 |
| Save | button | Saves the changed fields; only the buttons act, so 'Invalid key pressed. Please see below...' cannot arise | Nothing changed: 'Please modify to update ...' |  | USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067 |
| Save result | message | Success: 'User <id> has been updated ...'; errors 'User ID NOT found...', 'Unable to Update User...', 'Unable to lookup User...' |  |  | USPM-REQ-F-068 |

Also in its journeys, with nothing of this capability: Users (S-USER-LIST).

## Data model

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

## Design notes

None.

## Decision tables

#### Update User save outcome

| User ID entered | First Name entered | Last Name entered | Password entered | User Type entered | Any of the four fields differs from stored user | Rewrite result | Save outcome and message | Rule |
|---|---|---|---|---|---|---|---|---|
| No | - | - | - | - | - | - | Rejected: 'User ID can NOT be empty...', cursor on User ID | USPM-BR-069 |
| Yes | No | - | - | - | - | - | Rejected: 'First Name can NOT be empty...', cursor on First Name | USPM-BR-070 |
| Yes | Yes | No | - | - | - | - | Rejected: 'Last Name can NOT be empty...', cursor on Last Name | USPM-BR-071 |
| Yes | Yes | Yes | No | - | - | - | Rejected: 'Password can NOT be empty...', cursor on Password | USPM-BR-072 |
| Yes | Yes | Yes | Yes | No | - | - | Rejected: 'User Type can NOT be empty...', cursor on User Type | USPM-BR-073 |
| Yes | Yes | Yes | Yes | Yes | No | - | Not written: 'Please modify to update ...' in red | USPM-BR-077 |
| Yes | Yes | Yes | Yes | Yes | Yes | Succeeds | Record rewritten: 'User <id> has been updated ...' in green | USPM-BR-076 |
| Yes | Yes | Yes | Yes | Yes | Yes | User no longer exists | 'User ID NOT found...', cursor on User ID | USPM-BR-078 |
| Yes | Yes | Yes | Yes | Yes | Yes | Other failure | 'Unable to Update User...' | USPM-BR-078 |

