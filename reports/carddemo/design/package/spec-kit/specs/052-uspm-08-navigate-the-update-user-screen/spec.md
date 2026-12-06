# Feature specification: Navigate the Update User screen

**Feature:** USPM-C08 · User Security Profile Management · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C08)

As an administrator, I want each key on the Update User screen to do a defined action, so that I can look up, save, clear or leave the screen.

Defines what each action on the Update User screen does: look up, clear, save and stay, save and exit, and cancel. Administrators use it to move through updates without losing their way. Cancel must never save, and Save & Exit must always leave the screen.

**Acceptance scenarios:**

1. **Given** Key: PF4, **when** the screen processes these inputs, **then** User ID, names, password and user type are cleared, cursor on User ID (USPM-C08-AC-01)
2. **Given** Key: PF5; Last Name: changed, **when** the screen processes these inputs, **then** The user is saved and the screen stays with the confirmation message (USPM-C08-AC-02)
3. **Given** First Name: changed; Password: blank; Key: PF3, **when** the Update User screen processes these inputs, **then** 'Password can NOT be empty...' is never seen; the screen exits and the change is lost (USPM-C08-AC-03)
4. **Given** Update User was opened from the user list for USER0002 (first name 'John'), and the administrator has changed First Name to 'Jon', **when** the administrator chooses Save & Exit, **then** USER0002 is saved with first name 'Jon' and the user list is shown (USPM-C08-AC-04)
5. **Given** Update User was opened with no calling screen recorded, and USER0002's First Name has been changed to 'Jon', **when** the administrator chooses Save & Exit, **then** USER0002 is saved with first name 'Jon' and the Admin menu is shown (USPM-C08-AC-05)
6. **Given** Update User was opened from the user list for USER0002 (first name 'John'), and First Name has been changed to 'Jon', **when** the administrator chooses Cancel, **then** the Admin menu is shown and USER0002 still has first name 'John' (USPM-C08-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C08-N-01**: The system shall let the administrator look up a user, clear the form, or save changes and stay on the Update User screen. (restates USPM-REQ-F-069)
- **USPM-C08-N-02**: The system shall offer Save & Exit, which saves as Save does and then returns to the screen the administrator came from, or to the Admin menu when there is none. If the save is refused, it still leaves the screen and nothing is saved. (restates USPM-REQ-F-070, USPM-REQ-F-071)
- **USPM-C08-N-03**: The system shall offer Cancel, which returns to the Admin menu without saving, wherever the administrator came from. (restates USPM-REQ-F-072)

## Requirements

### Functional requirements

- **USPM-REQ-F-069** (business rule): The system shall let the administrator look up a user, clear the form, or save changes and stay on the Update User screen. *As built today:* When the administrator presses Enter, PF4 or PF5 on the Update User screen, the system shall look up the entered user on Enter, clear all fields on PF4, and save the changes and stay on the screen on PF5. Rules: USPM-BR-080, USPM-BR-081.
- **USPM-REQ-F-070** (legacy interaction): The system shall offer Save & Exit, which saves as Save does and then returns to the screen the administrator came from, or to the Admin menu when there is none. If the save is refused, it still leaves the screen and nothing is saved. *As built today:* When the administrator presses PF3 (Save & Exit), the system shall try to save the changes exactly as PF5 does and then return to the calling screen, or to the Admin menu (COADM01C) when there is no calling screen. Rules: USPM-BR-082, USPM-BR-081.
- **USPM-REQ-F-071** (error handling): The system shall offer Save & Exit, which saves as Save does and then returns to the screen the administrator came from, or to the Admin menu when there is none. If the save is refused, it still leaves the screen and nothing is saved. *As built today:* If PF3 is pressed and the save is refused (a required field is blank, nothing was changed, or the file update fails), then the system shall still return to the calling screen, so the changes are not saved and the error message is not seen. Rules: USPM-BR-083.
- **USPM-REQ-F-072** (legacy interaction): The system shall offer Cancel, which returns to the Admin menu without saving, wherever the administrator came from. *As built today:* When the administrator presses PF12 (Cancel) on the Update User screen, the system shall return to the Admin menu (COADM01C) without saving, whichever screen the administrator came from. Rules: USPM-BR-084.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-080 | Route operator request by key | business rule | WHEN the administrator presses Enter, PF4 or PF5 on the Update User screen, THE screen SHALL look up the entered user on Enter, clear all fields on PF4, and save the changes and stay on the screen on PF5. | high | app/cbl/COUSR02C.cbl:106-126, app/cbl/COUSR02C.cbl:177-245, app/cbl/COUSR02C.cbl:250-261, app/cbl/COUSR02C.cbl:395-411 |
| USPM-BR-081 | Route operator request by key | legacy interaction | WHEN the administrator presses Enter, PF3, PF4 or PF5 on the Update User screen, THE screen SHALL look up the user on Enter, save and return to the calling screen on PF3, clear all fields on PF4, and save and stay on PF5. | high | app/cbl/COUSR02C.cbl:106-126, app/bms/COUSR02.bms:163-164 |
| USPM-BR-082 | Route operator request by key | legacy interaction | WHEN the administrator presses PF3 (Save & Exit), THE Update User screen SHALL try to save the changes exactly as PF5 does and then return to the calling screen, or to the Admin menu (COADM01C) when there is no calling screen. | high | app/cbl/COUSR02C.cbl:106-126, app/cbl/COUSR02C.cbl:177-245, app/cbl/COUSR02C.cbl:250-261, app/cbl/COUSR02C.cbl:395-411 |
| USPM-BR-083 | PF3 saves pending changes and then exits | error handling | WHEN PF3 is pressed and the save is refused (a required field is blank, nothing was changed, or the file update fails), THE Update User screen SHALL still return to the calling screen, so the changes are not saved and the error message is not seen. | high | app/cbl/COUSR02C.cbl:106-126, app/cbl/COUSR02C.cbl:177-245, app/cbl/COUSR02C.cbl:250-261, app/cbl/COUSR02C.cbl:395-411 |
| USPM-BR-084 | Update screen key actions and navigation | legacy interaction | WHEN the administrator presses PF12 (Cancel) on the Update User screen, THE system SHALL return to the Admin menu (COADM01C) without saving, whichever screen the administrator came from. | high | app/cbl/COUSR02C.cbl:106-126, app/bms/COUSR02.bms:163-164 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-214: When updating a user, should the other PF12 key do anything, and if so what? (Business analyst) On USPM-BR-082.
- SME-215: On the update user screen, PF3 saves and returns to the previous screen. Should it still return if the save fails because a required field is missing, nothing changed, or the user was not found? (Business analyst) On USPM-BR-082.
- SME-216: On the update user screen, what message (wording and style) should appear, and when, if a lookup or save fails for a reason other than "user not found"? (Business analyst) On USPM-BR-082.
- SME-217: Between showing a user's details and saving changes, how long should the record be held, and what should happen if two administrators update the same user at the same time? (Architecture team) On USPM-BR-082.
- DEF-081: Is this intended? PF3 (Save & Exit) transfers away even when the save was refused, so the administrator never sees the validation or 'Please modify to update ...' message and the edit is silently discarded. (Subject-matter expert) On USPM-BR-082, USPM-BR-083.

### Decision table gaps

- Update User screen key actions: No rule says what the Update User screen does when a key other than Enter, PF3, PF4, PF5 or PF12 is pressed.
- Update User screen key actions: R13 names only the calling screen; no rule states where a refused PF3 save goes when no calling screen is recorded.
