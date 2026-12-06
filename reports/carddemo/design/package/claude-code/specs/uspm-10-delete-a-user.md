# Delete a user (USPM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Removes a user from CardDemo at an administrator's request, so that the user can no longer sign on. The user ID entered is deleted whether or not it was looked up first. It must never report success unless the user was actually removed.

**User story:** As an administrator, I want to delete a user from the user security file, so that the user can no longer be used to sign on.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C10-N-01**: The system shall require a User ID before deleting ('User ID can NOT be empty...') and delete nothing without one. (restates USPM-REQ-F-079)
- **USPM-C10-N-02**: The system shall delete the entered user, whether or not they were looked up first, then confirm with 'User <id> has been deleted ...' and clear the form. (restates USPM-REQ-F-080, USPM-REQ-F-081)
- **USPM-C10-N-03**: The system shall report a deletion that cannot be done, because the user is not on file or for any other reason, with 'Unable to Update User...', logging the failure for support. (restates USPM-REQ-F-082, USPM-REQ-F-083)

## Requirements

### Requirement 1: USPM-REQ-F-079 (business rule)

**Business need (USPM-C10-N-01):** The system shall require a User ID before deleting ('User ID can NOT be empty...') and delete nothing without one.

**As built today:** If the administrator presses PF5 with the User ID field empty, then the system shall show 'User ID can NOT be empty...', put the cursor on the User ID field and delete nothing.

#### Acceptance criteria

1. If the administrator presses PF5 with the User ID field empty, then the system shall show 'User ID can NOT be empty...', put the cursor on the User ID field and delete nothing. (rules USPM-BR-092)
2. GIVEN User ID: (blank); Key: PF5 WHEN the Delete User function processes these inputs THEN 'User ID can NOT be empty...' and no record is deleted (USPM-C10-AC-01; USPM-BR-092) *Legacy interaction: PF5, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: USPM-REQ-F-080 (business rule)

**Business need (USPM-C10-N-02):** The system shall delete the entered user, whether or not they were looked up first, then confirm with 'User <id> has been deleted ...' and clear the form.

**As built today:** When the administrator presses PF5 with a User ID entered, the system shall read that user record for update and delete it from the user security file (USRSEC), whether or not the user was first displayed with Enter.

#### Acceptance criteria

1. When the administrator presses PF5 with a User ID entered, the system shall read that user record for update and delete it from the user security file (USRSEC), whether or not the user was first displayed with Enter. (rules USPM-BR-093, USPM-BR-094)
2. GIVEN User ID: JDOE0001 (exists); Key: PF5 WHEN the Delete User function processes these inputs THEN The JDOE0001 record is removed from USRSEC (USPM-C10-AC-02; USPM-BR-093) *Legacy interaction: PF5, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN User ID: JDOE0001 typed but Enter never pressed; Key: PF5 WHEN the Delete User function processes these inputs THEN The record is still deleted; no separate confirmation step is enforced (USPM-C10-AC-03; USPM-BR-093) *Legacy interaction: PF5, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-081 (formatting)

**Business need (USPM-C10-N-02):** The system shall delete the entered user, whether or not they were looked up first, then confirm with 'User <id> has been deleted ...' and clear the form.

**As built today:** When the deletion succeeds, the system shall clear the User ID, name and type fields and show 'User <id> has been deleted ...' in green.

#### Acceptance criteria

1. When the deletion succeeds, the system shall clear the User ID, name and type fields and show 'User <id> has been deleted ...' in green. (rules USPM-BR-095)
2. GIVEN User USER0003 exists and is shown on Delete User WHEN the administrator confirms the deletion THEN USER0003 no longer exists, the User ID, name and type fields are cleared, and 'User USER0003 has been deleted ...' is shown in green (USPM-C10-AC-06; USPM-BR-095)

### Requirement 4: USPM-REQ-F-082 (error handling)

**Business need (USPM-C10-N-03):** The system shall report a deletion that cannot be done, because the user is not on file or for any other reason, with 'Unable to Update User...', logging the failure for support.

**As built today:** If the administrator presses PF5 for a User ID that is not in the user security file, then the system shall report 'User ID NOT found...' but, because it still tries the delete, finally show 'Unable to Update User...' with the cursor on the first name field.

#### Acceptance criteria

1. If the administrator presses PF5 for a User ID that is not in the user security file, then the system shall report 'User ID NOT found...' but, because it still tries the delete, finally show 'Unable to Update User...' with the cursor on the first name field. (rules USPM-BR-096)
2. GIVEN User ID: NOUSER01 (not on file); Key: PF5 WHEN the Delete User function processes these inputs THEN 'User ID NOT found...' is sent, then replaced by 'Unable to Update User...' (USPM-C10-AC-04; USPM-BR-096) *Legacy interaction: PF5, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-083 (error handling)

**Business need (USPM-C10-N-03):** The system shall report a deletion that cannot be done, because the user is not on file or for any other reason, with 'Unable to Update User...', logging the failure for support.

**As built today:** If the delete request fails for a reason other than the user not being found, then the system shall show 'Unable to Update User...' with the cursor on the first name field and write the response codes to the job log.

#### Acceptance criteria

1. If the delete request fails for a reason other than the user not being found, then the system shall show 'Unable to Update User...' with the cursor on the first name field and write the response codes to the job log. (rules USPM-BR-097)
2. GIVEN User ID: JDOE0001; File state: USRSEC delete rejected WHEN the Delete User screen processes these inputs THEN 'Unable to Update User...' is shown (USPM-C10-AC-05; USPM-BR-097) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Users (S-USER-LIST)

Find users and act on them from the row: Edit opens the user, Delete confirms in a dialog showing the user's details. Replaces the U/D selection letters, F7/F8 paging and the separate Delete User screen.

Prototype: `ui-reference/index.html#/S-USER-LIST`. Replaces the legacy screens COUSR0A, COUSR3A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| List message | message | Success after add, update or delete (e.g. 'User <id> has been deleted ...'); error 'Unable to lookup User...' |  |  | USPM-REQ-F-081, USPM-REQ-F-083 |
| Delete user | button | Deletes the user; only Delete user and Cancel act in the dialog | User ID required: 'User ID can NOT be empty...'; already gone: 'User ID NOT found...' |  | USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-082 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-094 Route operator request on re-entry: session plumbing.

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
| USPM-BR-092 | Require user ID for deletion | business rule | WHEN the administrator presses PF5 with the User ID field empty, THE Delete User function SHALL show 'User ID can NOT be empty...', put the cursor on the User ID field and delete nothing. | medium | app/cbl/COUSR03C.cbl:174-192 |
| USPM-BR-093 | Lock and delete requested user | business rule | WHEN the administrator presses PF5 with a User ID entered, THE Delete User function SHALL read that user record for update and delete it from the user security file (USRSEC), whether or not the user was first displayed with Enter. | high | app/cbl/COUSR03C.cbl:121-122, app/cbl/COUSR03C.cbl:174-192, app/cbl/COUSR03C.cbl:305-336, app/cbl/COUSR03C.cbl:349-356 |
| USPM-BR-094 | Route operator request on re-entry | legacy interaction | WHEN the administrator presses Enter on the Delete User screen, THE Delete User function SHALL look up the entered user; WHEN PF5 is pressed it SHALL delete the entered user. | medium | app/cbl/COUSR03C.cbl:106-122, app/cbl/COUSR03C.cbl:341-356 |
| USPM-BR-095 | Delete user and confirm | formatting | WHEN the deletion succeeds, THE Delete User screen SHALL clear the User ID, name and type fields and show 'User <id> has been deleted ...' in green. | high | app/cbl/COUSR03C.cbl:121-122, app/cbl/COUSR03C.cbl:174-192, app/cbl/COUSR03C.cbl:305-336, app/cbl/COUSR03C.cbl:349-356 |
| USPM-BR-096 | Report user not found on deletion | error handling | WHEN the administrator presses PF5 for a User ID that is not in the user security file, THE Delete User function SHALL report 'User ID NOT found...', but because it still tries the delete, the screen finally shows 'Unable to Update User...' with the cursor on the first name field. | medium | app/cbl/COUSR03C.cbl:188-192, app/cbl/COUSR03C.cbl:287-292, app/cbl/COUSR03C.cbl:305-336 |
| USPM-BR-097 | Delete user and confirm | error handling | WHEN the delete request fails for a reason other than the user not being found, THE Delete User screen SHALL show 'Unable to Update User...' with the cursor on the first name field, and the response codes are written to the job log. | high | app/cbl/COUSR03C.cbl:121-122, app/cbl/COUSR03C.cbl:174-192, app/cbl/COUSR03C.cbl:305-336, app/cbl/COUSR03C.cbl:349-356 |

### Worked examples

- USPM-BR-092: User ID = (blank); Key = PF5 → 'User ID can NOT be empty...' and no record is deleted
- USPM-BR-093: User ID = JDOE0001 (exists); Key = PF5 → The JDOE0001 record is removed from USRSEC
- USPM-BR-093: User ID = JDOE0001 typed but Enter never pressed; Key = PF5 → The record is still deleted; no separate confirmation step is enforced
- USPM-BR-094: Key = Enter; User ID = JDOE0001 → User details are shown
- USPM-BR-094: Key = PF5; User ID = JDOE0001 → User is deleted
- USPM-BR-096: User ID = NOUSER01 (not on file); Key = PF5 → 'User ID NOT found...' is sent, then replaced by 'Unable to Update User...'
- USPM-BR-097: User ID = JDOE0001; File state = USRSEC delete rejected → 'Unable to Update User...' is shown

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


## Design notes

None.

## Open questions

- SME-221: When deleting a user, the system tries the delete even if reading the user first failed. Should the new system skip the delete in that case, and what message should it show? (Security team) On USPM-BR-092, USPM-BR-094, USPM-BR-096, USPM-BR-093, USPM-BR-097.
- SME-222: When deleting a user fails, the message says "Unable to Update User...". Should this wording be kept exactly, or corrected to mention deletion? (Business analyst) On USPM-BR-092, USPM-BR-094, USPM-BR-096, USPM-BR-093, USPM-BR-097.
- SME-223: What should the delete user screen do when it is opened directly, without being called from another screen? (Business analyst) On USPM-BR-092, USPM-BR-094, USPM-BR-096, USPM-BR-093, USPM-BR-097.
- SME-224: On the delete user screen, what should PF3 and PF12 do? (Business analyst) On USPM-BR-092, USPM-BR-094, USPM-BR-096, USPM-BR-093, USPM-BR-097.
- SME-225: When a user is not found, the lookup flags it as an error but the delete does not. Should both flag "user not found" the same way? (Business analyst) On USPM-BR-092, USPM-BR-094, USPM-BR-096, USPM-BR-093, USPM-BR-097.
- DEF-060: Is this intended? PF5 deletes the entered user immediately with no check that the user was looked up and shown first, so the 'Press PF5' confirmation is not actually enforced. (Subject-matter expert) On USPM-BR-093, USPM-BR-095, USPM-BR-097.
- DEF-108: Is this intended? After a failed read on PF5 the program still issues the delete. For an unknown user ID the operator ends up seeing 'Unable to Update User...' instead of 'User ID NOT found...', and the screen is sent twice. (Subject-matter expert) On USPM-BR-096.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
