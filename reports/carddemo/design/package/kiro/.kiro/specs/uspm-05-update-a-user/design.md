# Design: Update a user (USPM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Covers the Update User screen's handling of actions it does not support, a lookup with no User ID, and a save for a User ID that is not on file. Administrators use it to keep user records correct. It must never save anything for a user who does not exist.

Runs as online. Journeys: J06.

## Screens and components

### Edit user (S-USER-EDIT)

Change a user's name, password and type. Opened from a user row, so the user is already loaded; Save stays on the screen, Save and close returns to the list only when the save succeeds.

Prototype: `ui-reference/index.html#/S-USER-EDIT`. Replaces the legacy screens COUSR2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| User ID | display | The user being edited (the key cannot be changed) | Missing: 'User ID can NOT be empty...'; not on file: 'User ID NOT found...' |  | USPM-REQ-F-051 |
| Save | button | Saves the changed fields; only the buttons act, so 'Invalid key pressed. Please see below...' cannot arise | Nothing changed: 'Please modify to update ...' |  | USPM-REQ-F-050 |
| Save result | message | Success: 'User <id> has been updated ...'; errors 'User ID NOT found...', 'Unable to Update User...', 'Unable to lookup User...' |  |  | USPM-REQ-F-052 |

Also in its journeys, with nothing of this capability: Users (S-USER-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-058 Reject unsupported key press: an unsupported key.

## Data models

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

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-058 | Reject unsupported key press | legacy interaction | WHEN the administrator presses a key other than Enter, PF3, PF4, PF5 or PF12 on the Update User screen, THE screen SHALL be redisplayed with the message 'Invalid key pressed. Please see below...'. | medium | app/cbl/COUSR02C.cbl:127-131, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-059 | Require user ID for lookup | business rule | WHEN the administrator asks to look up a user with User ID blank, THE Update User screen SHALL show 'User ID can NOT be empty...' with the cursor on User ID and not read the user file. | medium | app/cbl/COUSR02C.cbl:143-157 |
| USPM-BR-060 | Report user not found on save | error handling | WHEN an administrator saves changes (PF5) for a User ID that is not on the user security file, THE User Update SHALL save nothing and end on the message 'Unable to Update User...', because the 'User ID NOT found...' message from the lookup is replaced when the save goes ahead anyway. | medium | app/cbl/COUSR02C.cbl:215-245, app/cbl/COUSR02C.cbl:320-353, app/cbl/COUSR02C.cbl:358-390 |

### Worked examples

- USPM-BR-058: Key = PF7 → 'Invalid key pressed. Please see below...' is shown and nothing is saved
- USPM-BR-059: User ID = (blank); Key = Enter → 'User ID can NOT be empty...' is shown, cursor on User ID
- USPM-BR-060: User ID = NOUSER01 (not on file); First Name = Jane; Last Name = Doe; Password = PASS1234; User Type = U; Key = PF5 → Nothing is saved; the screen ends showing 'Unable to Update User...' (after 'User ID NOT found...' was sent first)

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-214: When updating a user, should the other PF12 key do anything, and if so what? (Business analyst) On USPM-BR-058, USPM-BR-059, USPM-BR-060.
- SME-215: On the update user screen, PF3 saves and returns to the previous screen. Should it still return if the save fails because a required field is missing, nothing changed, or the user was not found? (Business analyst) On USPM-BR-058, USPM-BR-059, USPM-BR-060.
- SME-216: On the update user screen, what message (wording and style) should appear, and when, if a lookup or save fails for a reason other than "user not found"? (Business analyst) On USPM-BR-058, USPM-BR-059, USPM-BR-060.
- SME-217: Between showing a user's details and saving changes, how long should the record be held, and what should happen if two administrators update the same user at the same time? (Architecture team) On USPM-BR-058, USPM-BR-059, USPM-BR-060.
- DEF-107: Is this intended? After the re-read on save, the error flag is not checked. A missing user leads to a REWRITE with no prior READ UPDATE and a second screen send, so the user sees 'Unable to Update User...' instead of 'User ID NOT found...'. The NOTFND branch on the REWRITE is dead code. (Subject-matter expert) On USPM-BR-060.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).