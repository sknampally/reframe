# Implementation plan: Navigate the Update User screen (USPM-C08)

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
| Save | button | Saves the changed fields; only the buttons act, so 'Invalid key pressed. Please see below...' cannot arise | Nothing changed: 'Please modify to update ...' |  | USPM-REQ-F-069 |
| Save and close | button | Saves, then returns to the list; stays on the screen with the error if the save is refused, so no change is lost |  | S-USER-LIST | USPM-REQ-F-070, USPM-REQ-F-071 |
| Cancel | link | Leaves without saving |  | S-USER-LIST | USPM-REQ-F-072 |

Also in its journeys, with nothing of this capability: Users (S-USER-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-081 Route operator request by key: an exit key.
- USPM-BR-082 Route operator request by key: an exit key.
- USPM-BR-084 Update screen key actions and navigation: an exit key.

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

#### Update User screen key actions

| Key pressed | Calling screen recorded | Save accepted | Action taken | Rule |
|---|---|---|---|---|
| Enter | - | - | Look up the entered user | USPM-BR-080 |
| PF4 | - | - | Clear all fields | USPM-BR-080 |
| PF5 | - | - | Save changes and stay on the screen | USPM-BR-081 |
| PF3 | Yes | Yes | Save, then return to the calling screen | USPM-BR-082 |
| PF3 | No | Yes | Save, then return to Admin menu (COADM01C) | USPM-BR-082 |
| PF3 | Yes | No | Return to the calling screen; changes not saved, error not seen | USPM-BR-083 |
| PF12 | - | - | Return to Admin menu (COADM01C) without saving | USPM-BR-084 |
| Any other key | - | - | **Gap:** No rule says what the Update User screen does when a key other than Enter, PF3, PF4, PF5 or PF12 is pressed. | |
| PF3 | No | No | **Gap:** R13 names only the calling screen; no rule states where a refused PF3 save goes when no calling screen is recorded. | |

