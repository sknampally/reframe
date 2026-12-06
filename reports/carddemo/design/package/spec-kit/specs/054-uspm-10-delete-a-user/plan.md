# Implementation plan: Delete a user (USPM-C10)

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
| List message | message | Success after add, update or delete (e.g. 'User <id> has been deleted ...'); error 'Unable to lookup User...' |  |  | USPM-REQ-F-081, USPM-REQ-F-083 |
| Delete user | button | Deletes the user; only Delete user and Cancel act in the dialog | User ID required: 'User ID can NOT be empty...'; already gone: 'User ID NOT found...' |  | USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-082 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-094 Route operator request on re-entry: session plumbing.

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

#### Delete User Enter and PF5 outcomes

| Key pressed | User ID entered | User in user security file | Delete User screen outcome | Rule |
|---|---|---|---|---|
| Enter | No | - | 'User ID can NOT be empty...', nothing looked up |  |
| Enter | Yes | Yes | Name and type shown; 'Press PF5 key to delete this user ...' |  |
| Enter | Yes | No | 'User ID NOT found...', fields blank, cursor on User ID |  |
| Enter | Yes | Read fails for another reason | 'Unable to lookup User...', cursor on first name, response codes to job log |  |
| PF5 | No | - | 'User ID can NOT be empty...', nothing deleted | USPM-BR-092 |
| PF5 | Yes | Yes | User deleted; fields cleared; 'User <id> has been deleted ...' in green | USPM-BR-095 |
| PF5 | Yes | No | Finally shows 'Unable to Update User...', cursor on first name | USPM-BR-096 |
| PF5 | Yes | Delete fails for another reason | 'Unable to Update User...', cursor on first name, response codes to job log | USPM-BR-097 |

