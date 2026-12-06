# Navigate the Delete User screen (USPM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Defines what each action on the Delete User screen does: clear the form, go back to where the administrator came from, or cancel to the Admin menu. Administrators use it to move through deletions safely. None of these actions may delete anything.

**User story:** As an administrator, I want each key on the Delete User screen to do a defined action, so that I can clear the screen or leave it.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C11-N-01**: The system shall let the administrator clear the Delete User form, including any message. (restates USPM-REQ-F-084)
- **USPM-C11-N-02**: The system shall offer Back, which returns to the screen that opened Delete User (the user list or the Admin menu), or to the Admin menu when none is recorded. (restates USPM-REQ-F-085)
- **USPM-C11-N-03**: The system shall offer Cancel, which goes to the Admin menu wherever the administrator came from. (restates USPM-REQ-F-086)
- **USPM-C11-N-04**: The system shall answer any unsupported action on Delete User with 'Invalid key pressed. Please see below...' and do nothing else. (restates USPM-REQ-F-087)

## Requirements

### Requirement 1: USPM-REQ-F-084 (legacy interaction)

**Business need (USPM-C11-N-01):** The system shall let the administrator clear the Delete User form, including any message.

**As built today:** When the administrator presses PF4 on the Delete User screen, the system shall clear the User ID, name, type and message and put the cursor on the User ID field.

#### Acceptance criteria

1. When the administrator presses PF4 on the Delete User screen, the system shall clear the User ID, name, type and message and put the cursor on the User ID field. (rules USPM-BR-098)
2. GIVEN Delete User shows USER0003 with its name, type and the message 'Press PF5 key to delete this user ...' WHEN the administrator chooses Clear THEN User ID, name, type and message are blank, focus is on User ID, and USER0003 still exists (USPM-C11-AC-01; USPM-BR-098)

### Requirement 2: USPM-REQ-F-085 (legacy interaction)

**Business need (USPM-C11-N-02):** The system shall offer Back, which returns to the screen that opened Delete User (the user list or the Admin menu), or to the Admin menu when none is recorded.

**As built today:** When the operator presses PF3 on the Delete User screen, the system shall return to the program that opened it (the User List or the Admin Menu), or to the Admin Menu (COADM01C) if no calling program is recorded.

#### Acceptance criteria

1. When the operator presses PF3 on the Delete User screen, the system shall return to the program that opened it (the User List or the Admin Menu), or to the Admin Menu (COADM01C) if no calling program is recorded. (rules USPM-BR-099)
2. GIVEN Delete User was opened from the user list WHEN the administrator chooses Back THEN the user list is shown (USPM-C11-AC-02; USPM-BR-099)
3. GIVEN Delete User was opened with no calling screen recorded WHEN the administrator chooses Back THEN the Admin menu is shown (USPM-C11-AC-03; USPM-BR-099)

### Requirement 3: USPM-REQ-F-086 (legacy interaction)

**Business need (USPM-C11-N-03):** The system shall offer Cancel, which goes to the Admin menu wherever the administrator came from.

**As built today:** When the operator presses PF12 on the Delete User screen, the system shall go to the Admin Menu (COADM01C), whichever program opened the screen.

#### Acceptance criteria

1. When the operator presses PF12 on the Delete User screen, the system shall go to the Admin Menu (COADM01C), whichever program opened the screen. (rules USPM-BR-100)
2. GIVEN Delete User was opened from the user list WHEN the administrator chooses Cancel THEN the Admin menu is shown (USPM-C11-AC-04; USPM-BR-100)

### Requirement 4: USPM-REQ-F-087 (legacy interaction)

**Business need (USPM-C11-N-04):** The system shall answer any unsupported action on Delete User with 'Invalid key pressed. Please see below...' and do nothing else.

**As built today:** If the operator presses any key other than Enter, PF3, PF4, PF5 or PF12 on the Delete User screen, then the system shall redisplay the Delete User screen with the message 'Invalid key pressed. Please see below...' and take no other action.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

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
