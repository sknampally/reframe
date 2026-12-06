# Implementation plan: Choose a user to update or delete (USPM-C03)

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
| Edit | button | Opens that user for update; only Edit and Delete are offered, so 'Invalid selection. Valid values are U and D' and 'Invalid key pressed. Please see below...' cannot arise |  | S-USER-EDIT | USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-037, USPM-REQ-F-038 |
| Delete | button | Opens the delete confirmation for that user |  |  | USPM-REQ-F-036 |

Also in its journeys, with nothing of this capability: Edit user (S-USER-EDIT).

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

- USPM-BR-043: Treat the selection as request-scoped: derive it from each submission and clear any selected action or user left from an earlier request, so a stale selection never opens Update or Delete.

## Decision tables

#### Row selection on Enter

| Any row has a selection code | Chosen row's selection code | Chosen row has a user ID | Selection result | Rule |
|---|---|---|---|---|
| No | - | - | Clear pending selection; show list again from page 1 without message | USPM-BR-044 |
| Yes | 'U' or 'u' | Yes | Pass user ID to Update User screen, leave list | USPM-BR-040 |
| Yes | 'D' or 'd' | Yes | Pass user ID to Delete User screen, leave list | USPM-BR-041 |
| Yes | Anything other than 'U', 'u', 'D' or 'd' | - | 'Invalid selection. Valid values are U and D', show list from page 1 | USPM-BR-042 |
| Yes | - | No | Show list again from page 1 without message | USPM-BR-044 |
| Yes | Anything other than 'U', 'u', 'D' or 'd' | No | **Gap:** Both R31 (invalid code message) and R32 (no user ID, no message) could apply; which one wins is not stated. | |

