# Look up a user for deletion (USPM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Shows an administrator a user's name and user type on the Delete User screen before the deletion, so that they can confirm it is the right user. The user is either chosen from the user list or typed in. It must show the user as currently on file, and must clearly say when the user is not found.

**User story:** As an administrator, I want to see a user's details on the Delete User screen before deleting, so that I can confirm I am removing the right user.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C09-N-01**: The system shall open Delete User with the user chosen elsewhere (such as the user list) already looked up, or empty and ready for a User ID when none was chosen. (restates USPM-REQ-F-073, USPM-REQ-F-074)
- **USPM-C09-N-02**: The system shall require a User ID before looking a user up for deletion ('User ID can NOT be empty...'). (restates USPM-REQ-F-075)
- **USPM-C09-N-03**: The system shall show a found user's first name, last name and user type with 'Press PF5 key to delete this user ...' so that the administrator can confirm before deleting. (restates USPM-REQ-F-076)
- **USPM-C09-N-04**: The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support. (restates USPM-REQ-F-077, USPM-REQ-F-078)
- **USPM-C09-N-05**: The system shall show the user as currently on file, without keeping the user locked while the administrator decides. (restates USPM-REQ-N-006)

## Requirements

### Requirement 1: USPM-REQ-F-073 (business rule)

**Business need (USPM-C09-N-01):** The system shall open Delete User with the user chosen elsewhere (such as the user list) already looked up, or empty and ready for a User ID when none was chosen.

**As built today:** When the Delete User function is opened from another screen with a user already selected (for example from the User List), the system shall fill in that User ID and look the user up straight away before showing the screen.

#### Acceptance criteria

1. When the Delete User function is opened from another screen with a user already selected (for example from the User List), the system shall fill in that User ID and look the user up straight away before showing the screen. (rules USPM-BR-085)
2. GIVEN User USER0003 (first name 'Ann', last name 'Lee', user type 'U') is marked 'D' on the user list WHEN the Delete User screen opens THEN User ID shows 'USER0003' and first name 'Ann', last name 'Lee' and user type 'U' are already displayed (USPM-C09-AC-06; USPM-BR-085)

### Requirement 2: USPM-REQ-F-074 (formatting)

**Business need (USPM-C09-N-01):** The system shall open Delete User with the user chosen elsewhere (such as the user list) already looked up, or empty and ready for a User ID when none was chosen.

**As built today:** When the Delete User function is opened from another screen with no user selected, the system shall show the Delete User screen empty with the cursor on the User ID field.

#### Acceptance criteria

1. When the Delete User function is opened from another screen with no user selected, the system shall show the Delete User screen empty with the cursor on the User ID field. (rules USPM-BR-086)
2. GIVEN Selected user: none (menu option 4) WHEN the Delete User screen processes these inputs THEN Blank Delete User screen, cursor on User ID (USPM-C09-AC-01; USPM-BR-086) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-075 (business rule)

**Business need (USPM-C09-N-02):** The system shall require a User ID before looking a user up for deletion ('User ID can NOT be empty...').

**As built today:** If the administrator presses Enter with the User ID field empty, then the system shall show 'User ID can NOT be empty...' with the cursor on the User ID field and look nothing up.

#### Acceptance criteria

1. If the administrator presses Enter with the User ID field empty, then the system shall show 'User ID can NOT be empty...' with the cursor on the User ID field and look nothing up. (rules USPM-BR-087)
2. GIVEN User ID: (blank); Key: Enter WHEN the Delete User function processes these inputs THEN 'User ID can NOT be empty...' (USPM-C09-AC-02; USPM-BR-087) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-076 (formatting)

**Business need (USPM-C09-N-03):** The system shall show a found user's first name, last name and user type with 'Press PF5 key to delete this user ...' so that the administrator can confirm before deleting.

**As built today:** When the administrator presses Enter with a User ID that exists in the user security file (USRSEC), the system shall show that user's first name, last name and user type, with the message 'Press PF5 key to delete this user ...' in neutral colour.

#### Acceptance criteria

1. When the administrator presses Enter with a User ID that exists in the user security file (USRSEC), the system shall show that user's first name, last name and user type, with the message 'Press PF5 key to delete this user ...' in neutral colour. (rules USPM-BR-088)
2. GIVEN User USER0003 exists with first name 'Ann', last name 'Lee' and user type 'U' WHEN the administrator enters User ID 'USER0003' on Delete User and looks it up THEN first name 'Ann', last name 'Lee' and user type 'U' are shown with 'Press PF5 key to delete this user ...' in neutral colour (USPM-C09-AC-07; USPM-BR-088)

### Requirement 5: USPM-REQ-F-077 (business rule)

**Business need (USPM-C09-N-04):** The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support.

**As built today:** If the administrator presses Enter with a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', leave the name and type fields blank and put the cursor on the User ID field.

#### Acceptance criteria

1. If the administrator presses Enter with a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', leave the name and type fields blank and put the cursor on the User ID field. (rules USPM-BR-089)
2. GIVEN User ID: NOUSER01 (not on file); Key: Enter WHEN the Delete User screen processes these inputs THEN 'User ID NOT found...' is shown; name and type stay blank (USPM-C09-AC-03; USPM-BR-089) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: USPM-REQ-F-078 (error handling)

**Business need (USPM-C09-N-04):** The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support.

**As built today:** If reading the user security file fails for any reason other than the user not being found, then the system shall show 'Unable to lookup User...' with the cursor on the first name field and write the response codes to the job log.

#### Acceptance criteria

1. If reading the user security file fails for any reason other than the user not being found, then the system shall show 'Unable to lookup User...' with the cursor on the first name field and write the response codes to the job log. (rules USPM-BR-090)
2. GIVEN User ID: JDOE0001; File state: USRSEC file closed or unavailable WHEN the Delete User screen processes these inputs THEN 'Unable to lookup User...' is shown (USPM-C09-AC-04; USPM-BR-090) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: USPM-REQ-N-006 (design note)

**Business need (USPM-C09-N-05):** The system shall show the user as currently on file, without keeping the user locked while the administrator decides.

**As built today:** The system shall read the user record for the Delete User lookup with an update lock (READ UPDATE), held only until the screen is returned to the terminal.

#### Acceptance criteria

1. The system shall read the user record for the Delete User lookup with an update lock (READ UPDATE), held only until the screen is returned to the terminal. (rules USPM-BR-091)
2. GIVEN User ID: JDOE0001; Key: Enter WHEN the Delete User lookup processes these inputs THEN The record is read for update; the lock ends when the transaction returns, so PF5 must read it again (USPM-C09-AC-05; USPM-BR-091)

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
