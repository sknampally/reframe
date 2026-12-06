# Design: Look up a user for deletion (USPM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Shows an administrator a user's name and user type on the Delete User screen before the deletion, so that they can confirm it is the right user. The user is either chosen from the user list or typed in. It must show the user as currently on file, and must clearly say when the user is not found.

Runs as online. Journeys: J07.

## Screens and components

### Users (S-USER-LIST)

Find users and act on them from the row: Edit opens the user, Delete confirms in a dialog showing the user's details. Replaces the U/D selection letters, F7/F8 paging and the separate Delete User screen.

Prototype: `ui-reference/index.html#/S-USER-LIST`. Replaces the legacy screens COUSR0A, COUSR3A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find user by ID | search | Starts the list at this User ID (blank lists from the first user) | Looking up one user: blank: 'User ID can NOT be empty...'; unknown: 'User ID NOT found...' |  | USPM-REQ-F-075, USPM-REQ-F-077 |
| Delete | button | Opens the delete confirmation for that user |  |  | USPM-REQ-F-073 |
| List message | message | Success after add, update or delete (e.g. 'User <id> has been deleted ...'); error 'Unable to lookup User...' |  |  | USPM-REQ-F-078 |
| Delete this user? | dialog | The user's ID, first name, last name and type, read fresh so the right user is removed |  |  | USPM-REQ-F-076, USPM-REQ-N-006 |
| Cancel | button | Closes the dialog; the list stays where it was |  |  | USPM-REQ-F-074 |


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
| USPM-BR-085 | Show delete screen on first entry | business rule | WHEN the Delete User function is opened from another screen with a user already selected (for example from the User List), THE Delete User function SHALL fill in that User ID and look the user up straight away before showing the screen. | medium | app/cbl/COUSR03C.cbl:84-105 |
| USPM-BR-086 | Show delete screen on first entry | formatting | WHEN the Delete User function is opened from another screen with no user selected, THE Delete User screen SHALL be shown empty with the cursor on the User ID field. | medium | app/cbl/COUSR03C.cbl:84-105 |
| USPM-BR-087 | Require user ID for lookup | business rule | WHEN the administrator presses Enter with the User ID field empty, THE Delete User function SHALL show 'User ID can NOT be empty...' with the cursor on the User ID field and look nothing up. | medium | app/cbl/COUSR03C.cbl:142-162 |
| USPM-BR-088 | Display found user details | formatting | WHEN the administrator presses Enter with a User ID that exists in the user security file (USRSEC), THE Delete User screen SHALL show that user's first name, last name and user type, with the message 'Press PF5 key to delete this user ...' in neutral colour. | high | app/cbl/COUSR03C.cbl:142-169, app/cbl/COUSR03C.cbl:267-300, app/cbl/COUSR03C.cbl:134-137 |
| USPM-BR-089 | Report user not found on lookup | business rule | WHEN the administrator presses Enter with a User ID that is not in the user security file, THE Delete User screen SHALL show 'User ID NOT found...', leave the name and type fields blank and put the cursor on the User ID field. | high | app/cbl/COUSR03C.cbl:142-169, app/cbl/COUSR03C.cbl:267-300, app/cbl/COUSR03C.cbl:134-137 |
| USPM-BR-090 | Retrieve user for confirmation | error handling | WHEN reading the user security file fails for any reason other than the user not being found, THE Delete User screen SHALL show 'Unable to lookup User...' with the cursor on the first name field, and the response codes are written to the job log. | high | app/cbl/COUSR03C.cbl:142-169, app/cbl/COUSR03C.cbl:267-300, app/cbl/COUSR03C.cbl:134-137 |
| USPM-BR-091 | Retrieve user for confirmation | design note | THE Delete User lookup SHALL read the user record with an update lock (READ UPDATE), which is held only until the screen is returned to the terminal. | high | app/cbl/COUSR03C.cbl:142-169, app/cbl/COUSR03C.cbl:267-300, app/cbl/COUSR03C.cbl:134-137 |

### Worked examples

- USPM-BR-086: Selected user = none (menu option 4) → Blank Delete User screen, cursor on User ID
- USPM-BR-087: User ID = (blank); Key = Enter → 'User ID can NOT be empty...'
- USPM-BR-089: User ID = NOUSER01 (not on file); Key = Enter → 'User ID NOT found...' is shown; name and type stay blank
- USPM-BR-090: User ID = JDOE0001; File state = USRSEC file closed or unavailable → 'Unable to lookup User...' is shown
- USPM-BR-091: User ID = JDOE0001; Key = Enter → The record is read for update; the lock ends when the transaction returns, so PF5 must read it again

## Decision tables

None.

## Design notes

- USPM-BR-091: Use a plain keyed read for the confirmation view. Hold no lock across the administrator's think time; the delete itself reads and removes the record in its own transaction.

## Open questions

- SME-221: When deleting a user, the system tries the delete even if reading the user first failed. Should the new system skip the delete in that case, and what message should it show? (Security team) On USPM-BR-086, USPM-BR-087, USPM-BR-088, USPM-BR-089, USPM-BR-091.
- SME-222: When deleting a user fails, the message says "Unable to Update User...". Should this wording be kept exactly, or corrected to mention deletion? (Business analyst) On USPM-BR-086, USPM-BR-087, USPM-BR-088, USPM-BR-089, USPM-BR-091.
- SME-223: What should the delete user screen do when it is opened directly, without being called from another screen? (Business analyst) On USPM-BR-086, USPM-BR-087, USPM-BR-088, USPM-BR-089, USPM-BR-091.
- SME-224: On the delete user screen, what should PF3 and PF12 do? (Business analyst) On USPM-BR-086, USPM-BR-087, USPM-BR-088, USPM-BR-089, USPM-BR-091.
- SME-225: When a user is not found, the lookup flags it as an error but the delete does not. Should both flag "user not found" the same way? (Business analyst) On USPM-BR-086, USPM-BR-087, USPM-BR-088, USPM-BR-089, USPM-BR-091.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).