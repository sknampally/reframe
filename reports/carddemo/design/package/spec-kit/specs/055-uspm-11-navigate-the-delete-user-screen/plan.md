# Implementation plan: Navigate the Delete User screen (USPM-C11)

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
| Delete user | button | Deletes the user; only Delete user and Cancel act in the dialog | User ID required: 'User ID can NOT be empty...'; already gone: 'User ID NOT found...' |  | USPM-REQ-F-087 |
| Cancel | button | Closes the dialog; the list stays where it was |  |  | USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-098 Route operator request on re-entry: session plumbing.
- USPM-BR-099 User admin screen navigation keys: an exit key, session plumbing.
- USPM-BR-100 User admin screen navigation keys: an exit key.
- USPM-BR-101 Reject unrecognised key: an unsupported key.

## Data model

#### CSUSR01Y

File record of COUSR03C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters | string | VARCHAR(23) |  |

- COCOM01Y (working storage of COUSR03C): see data-contracts.md.
- COTTL01Y (working storage of COUSR03C): see data-contracts.md.
- CSDAT01Y (working storage of COUSR03C): see data-contracts.md.
- CSMSG01Y (working storage of COUSR03C): see data-contracts.md.

## Design notes

None.

## Decision tables

#### Delete User screen key actions

| Key pressed | Calling program recorded | Action taken | Rule |
|---|---|---|---|
| Enter | - | Look up the entered user |  |
| PF5 | - | Delete the entered user |  |
| PF4 | - | Clear User ID, name, type and message; cursor on User ID | USPM-BR-098 |
| PF3 | Yes | Return to the calling program | USPM-BR-099 |
| PF3 | No | Return to Admin Menu (COADM01C) | USPM-BR-099 |
| PF12 | - | Go to Admin Menu (COADM01C) | USPM-BR-100 |
| Any other key | - | Redisplay with 'Invalid key pressed. Please see below...' | USPM-BR-101 |

