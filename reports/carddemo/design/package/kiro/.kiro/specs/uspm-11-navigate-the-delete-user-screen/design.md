# Design: Navigate the Delete User screen (USPM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Defines what each action on the Delete User screen does: clear the form, go back to where the administrator came from, or cancel to the Admin menu. Administrators use it to move through deletions safely. None of these actions may delete anything.

Runs as online. Journeys: J07.

## Screens and components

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

## Data models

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

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-098 | Route operator request on re-entry | legacy interaction | WHEN the administrator presses PF4 on the Delete User screen, THE Delete User screen SHALL clear the User ID, name, type and message and put the cursor on the User ID field. | medium | app/cbl/COUSR03C.cbl:106-122, app/cbl/COUSR03C.cbl:341-356 |
| USPM-BR-099 | User admin screen navigation keys | legacy interaction | WHEN the operator presses PF3 on the Delete User screen, THE User Deletion function SHALL return to the program that opened it (the User List or the Admin Menu), or to the Admin Menu (COADM01C) if no calling program is recorded. | medium | app/cbl/COUSR03C.cbl:111-118, app/cbl/COUSR03C.cbl:123-125, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR00C.cbl:200-208 |
| USPM-BR-100 | User admin screen navigation keys | legacy interaction | WHEN the operator presses PF12 on the Delete User screen, THE User Deletion function SHALL go to the Admin Menu (COADM01C), whichever program opened the screen. | medium | app/cbl/COUSR03C.cbl:111-118, app/cbl/COUSR03C.cbl:123-125, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR00C.cbl:200-208 |
| USPM-BR-101 | Reject unrecognised key | legacy interaction | WHEN the operator presses any key other than Enter, PF3, PF4, PF5 or PF12 on the Delete User screen, THE User Deletion function SHALL redisplay the Delete User screen with the message 'Invalid key pressed. Please see below...' and take no other action. | medium | app/cbl/COUSR03C.cbl:106-130, app/cpy/CSMSG01Y.cpy:20-21 |

### Worked examples

- USPM-BR-098: Key = PF4 → Blank screen, cursor on User ID
- USPM-BR-099: Screen opened from = User List (COUSR00C); Key pressed = PF3 → Control returns to the User List.
- USPM-BR-099: Screen opened from = Admin Menu option 4 (COADM01C); Key pressed = PF3 → Control returns to the Admin Menu.
- USPM-BR-099: Calling program recorded = none (blank); Key pressed = PF3 → Control goes to the Admin Menu (COADM01C).
- USPM-BR-100: Screen opened from = User List (COUSR00C); Key pressed = PF12 → Control goes to the Admin Menu (COADM01C), not back to the User List.
- USPM-BR-101: Key pressed = PF7; User ID on screen = USER0001 → The Delete User screen is shown again with 'Invalid key pressed. Please see below...'; no user is deleted.
- USPM-BR-101: Key pressed = PF5 → The invalid-key message is not shown; the delete is attempted instead.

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


## Design notes

None.

## Open questions

- SME-221: When deleting a user, the system tries the delete even if reading the user first failed. Should the new system skip the delete in that case, and what message should it show? (Security team) On USPM-BR-098, USPM-BR-101.
- SME-222: When deleting a user fails, the message says "Unable to Update User...". Should this wording be kept exactly, or corrected to mention deletion? (Business analyst) On USPM-BR-098, USPM-BR-101.
- SME-223: What should the delete user screen do when it is opened directly, without being called from another screen? (Business analyst) On USPM-BR-098, USPM-BR-101.
- SME-224: On the delete user screen, what should PF3 and PF12 do? (Business analyst) On USPM-BR-098, USPM-BR-101.
- SME-225: When a user is not found, the lookup flags it as an error but the delete does not. Should both flag "user not found" the same way? (Business analyst) On USPM-BR-098, USPM-BR-101.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).