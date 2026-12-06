# Navigate the Update User screen (USPM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Defines what each action on the Update User screen does: look up, clear, save and stay, save and exit, and cancel. Administrators use it to move through updates without losing their way. Cancel must never save, and Save & Exit must always leave the screen.

**User story:** As an administrator, I want each key on the Update User screen to do a defined action, so that I can look up, save, clear or leave the screen.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C08-N-01**: The system shall let the administrator look up a user, clear the form, or save changes and stay on the Update User screen. (restates USPM-REQ-F-069)
- **USPM-C08-N-02**: The system shall offer Save & Exit, which saves as Save does and then returns to the screen the administrator came from, or to the Admin menu when there is none. If the save is refused, it still leaves the screen and nothing is saved. (restates USPM-REQ-F-070, USPM-REQ-F-071)
- **USPM-C08-N-03**: The system shall offer Cancel, which returns to the Admin menu without saving, wherever the administrator came from. (restates USPM-REQ-F-072)

## Requirements

### Requirement 1: USPM-REQ-F-069 (business rule)

**Business need (USPM-C08-N-01):** The system shall let the administrator look up a user, clear the form, or save changes and stay on the Update User screen.

**As built today:** When the administrator presses Enter, PF4 or PF5 on the Update User screen, the system shall look up the entered user on Enter, clear all fields on PF4, and save the changes and stay on the screen on PF5.

#### Acceptance criteria

1. When the administrator presses Enter, PF4 or PF5 on the Update User screen, the system shall look up the entered user on Enter, clear all fields on PF4, and save the changes and stay on the screen on PF5. (rules USPM-BR-080, USPM-BR-081)
2. GIVEN Key: PF4 WHEN the screen processes these inputs THEN User ID, names, password and user type are cleared, cursor on User ID (USPM-C08-AC-01; USPM-BR-080) *Legacy interaction: Enter, PF4, PF5, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key: PF5; Last Name: changed WHEN the screen processes these inputs THEN The user is saved and the screen stays with the confirmation message (USPM-C08-AC-02; USPM-BR-080) *Legacy interaction: Enter, PF4, PF5, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: USPM-REQ-F-070 (legacy interaction)

**Business need (USPM-C08-N-02):** The system shall offer Save & Exit, which saves as Save does and then returns to the screen the administrator came from, or to the Admin menu when there is none. If the save is refused, it still leaves the screen and nothing is saved.

**As built today:** When the administrator presses PF3 (Save & Exit), the system shall try to save the changes exactly as PF5 does and then return to the calling screen, or to the Admin menu (COADM01C) when there is no calling screen.

#### Acceptance criteria

1. When the administrator presses PF3 (Save & Exit), the system shall try to save the changes exactly as PF5 does and then return to the calling screen, or to the Admin menu (COADM01C) when there is no calling screen. (rules USPM-BR-082, USPM-BR-081)
2. GIVEN Update User was opened from the user list for USER0002 (first name 'John'), and the administrator has changed First Name to 'Jon' WHEN the administrator chooses Save & Exit THEN USER0002 is saved with first name 'Jon' and the user list is shown (USPM-C08-AC-04; USPM-BR-082, USPM-BR-081)
3. GIVEN Update User was opened with no calling screen recorded, and USER0002's First Name has been changed to 'Jon' WHEN the administrator chooses Save & Exit THEN USER0002 is saved with first name 'Jon' and the Admin menu is shown (USPM-C08-AC-05; USPM-BR-082)

### Requirement 3: USPM-REQ-F-071 (error handling)

**Business need (USPM-C08-N-02):** The system shall offer Save & Exit, which saves as Save does and then returns to the screen the administrator came from, or to the Admin menu when there is none. If the save is refused, it still leaves the screen and nothing is saved.

**As built today:** If PF3 is pressed and the save is refused (a required field is blank, nothing was changed, or the file update fails), then the system shall still return to the calling screen, so the changes are not saved and the error message is not seen.

#### Acceptance criteria

1. If PF3 is pressed and the save is refused (a required field is blank, nothing was changed, or the file update fails), then the system shall still return to the calling screen, so the changes are not saved and the error message is not seen. (rules USPM-BR-083)
2. GIVEN First Name: changed; Password: blank; Key: PF3 WHEN the Update User screen processes these inputs THEN 'Password can NOT be empty...' is never seen; the screen exits and the change is lost (USPM-C08-AC-03; USPM-BR-083) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-072 (legacy interaction)

**Business need (USPM-C08-N-03):** The system shall offer Cancel, which returns to the Admin menu without saving, wherever the administrator came from.

**As built today:** When the administrator presses PF12 (Cancel) on the Update User screen, the system shall return to the Admin menu (COADM01C) without saving, whichever screen the administrator came from.

#### Acceptance criteria

1. When the administrator presses PF12 (Cancel) on the Update User screen, the system shall return to the Admin menu (COADM01C) without saving, whichever screen the administrator came from. (rules USPM-BR-084)
2. GIVEN Update User was opened from the user list for USER0002 (first name 'John'), and First Name has been changed to 'Jon' WHEN the administrator chooses Cancel THEN the Admin menu is shown and USER0002 still has first name 'John' (USPM-C08-AC-06; USPM-BR-084)

## Screens and components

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
| USPM-BR-080 | Route operator request by key | business rule | WHEN the administrator presses Enter, PF4 or PF5 on the Update User screen, THE screen SHALL look up the entered user on Enter, clear all fields on PF4, and save the changes and stay on the screen on PF5. | high | app/cbl/COUSR02C.cbl:106-126, app/cbl/COUSR02C.cbl:177-245, app/cbl/COUSR02C.cbl:250-261, app/cbl/COUSR02C.cbl:395-411 |
| USPM-BR-081 | Route operator request by key | legacy interaction | WHEN the administrator presses Enter, PF3, PF4 or PF5 on the Update User screen, THE screen SHALL look up the user on Enter, save and return to the calling screen on PF3, clear all fields on PF4, and save and stay on PF5. | high | app/cbl/COUSR02C.cbl:106-126, app/bms/COUSR02.bms:163-164 |
| USPM-BR-082 | Route operator request by key | legacy interaction | WHEN the administrator presses PF3 (Save & Exit), THE Update User screen SHALL try to save the changes exactly as PF5 does and then return to the calling screen, or to the Admin menu (COADM01C) when there is no calling screen. | high | app/cbl/COUSR02C.cbl:106-126, app/cbl/COUSR02C.cbl:177-245, app/cbl/COUSR02C.cbl:250-261, app/cbl/COUSR02C.cbl:395-411 |
| USPM-BR-083 | PF3 saves pending changes and then exits | error handling | WHEN PF3 is pressed and the save is refused (a required field is blank, nothing was changed, or the file update fails), THE Update User screen SHALL still return to the calling screen, so the changes are not saved and the error message is not seen. | high | app/cbl/COUSR02C.cbl:106-126, app/cbl/COUSR02C.cbl:177-245, app/cbl/COUSR02C.cbl:250-261, app/cbl/COUSR02C.cbl:395-411 |
| USPM-BR-084 | Update screen key actions and navigation | legacy interaction | WHEN the administrator presses PF12 (Cancel) on the Update User screen, THE system SHALL return to the Admin menu (COADM01C) without saving, whichever screen the administrator came from. | high | app/cbl/COUSR02C.cbl:106-126, app/bms/COUSR02.bms:163-164 |

### Worked examples

- USPM-BR-080: Key = PF4 → User ID, names, password and user type are cleared, cursor on User ID
- USPM-BR-080: Key = PF5; Last Name = changed → The user is saved and the screen stays with the confirmation message
- USPM-BR-081: Key = PF5; User Type = changed → The user is saved and the screen stays
- USPM-BR-083: First Name = changed; Password = blank; Key = PF3 → 'Password can NOT be empty...' is never seen; the screen exits and the change is lost
- USPM-BR-084: Came from = User List; Key = PF12 → Admin menu is shown; no change is saved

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


## Design notes

None.

## Open questions

- SME-214: When updating a user, should the other PF12 key do anything, and if so what? (Business analyst) On USPM-BR-082.
- SME-215: On the update user screen, PF3 saves and returns to the previous screen. Should it still return if the save fails because a required field is missing, nothing changed, or the user was not found? (Business analyst) On USPM-BR-082.
- SME-216: On the update user screen, what message (wording and style) should appear, and when, if a lookup or save fails for a reason other than "user not found"? (Business analyst) On USPM-BR-082.
- SME-217: Between showing a user's details and saving changes, how long should the record be held, and what should happen if two administrators update the same user at the same time? (Architecture team) On USPM-BR-082.
- DEF-081: Is this intended? PF3 (Save & Exit) transfers away even when the save was refused, so the administrator never sees the validation or 'Please modify to update ...' message and the edit is silently discarded. (Subject-matter expert) On USPM-BR-082, USPM-BR-083.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
