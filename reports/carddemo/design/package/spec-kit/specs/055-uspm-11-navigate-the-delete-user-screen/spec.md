# Feature specification: Navigate the Delete User screen

**Feature:** USPM-C11 · User Security Profile Management · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C11)

As an administrator, I want each key on the Delete User screen to do a defined action, so that I can clear the screen or leave it.

Defines what each action on the Delete User screen does: clear the form, go back to where the administrator came from, or cancel to the Admin menu. Administrators use it to move through deletions safely. None of these actions may delete anything.

**Acceptance scenarios:**

1. **Given** Delete User shows USER0003 with its name, type and the message 'Press PF5 key to delete this user ...', **when** the administrator chooses Clear, **then** User ID, name, type and message are blank, focus is on User ID, and USER0003 still exists (USPM-C11-AC-01)
2. **Given** Delete User was opened from the user list, **when** the administrator chooses Back, **then** the user list is shown (USPM-C11-AC-02)
3. **Given** Delete User was opened with no calling screen recorded, **when** the administrator chooses Back, **then** the Admin menu is shown (USPM-C11-AC-03)
4. **Given** Delete User was opened from the user list, **when** the administrator chooses Cancel, **then** the Admin menu is shown (USPM-C11-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C11-N-01**: The system shall let the administrator clear the Delete User form, including any message. (restates USPM-REQ-F-084)
- **USPM-C11-N-02**: The system shall offer Back, which returns to the screen that opened Delete User (the user list or the Admin menu), or to the Admin menu when none is recorded. (restates USPM-REQ-F-085)
- **USPM-C11-N-03**: The system shall offer Cancel, which goes to the Admin menu wherever the administrator came from. (restates USPM-REQ-F-086)
- **USPM-C11-N-04**: The system shall answer any unsupported action on Delete User with 'Invalid key pressed. Please see below...' and do nothing else. (restates USPM-REQ-F-087)

## Requirements

### Functional requirements

- **USPM-REQ-F-084** (legacy interaction): The system shall let the administrator clear the Delete User form, including any message. *As built today:* When the administrator presses PF4 on the Delete User screen, the system shall clear the User ID, name, type and message and put the cursor on the User ID field. Rules: USPM-BR-098.
- **USPM-REQ-F-085** (legacy interaction): The system shall offer Back, which returns to the screen that opened Delete User (the user list or the Admin menu), or to the Admin menu when none is recorded. *As built today:* When the operator presses PF3 on the Delete User screen, the system shall return to the program that opened it (the User List or the Admin Menu), or to the Admin Menu (COADM01C) if no calling program is recorded. Rules: USPM-BR-099.
- **USPM-REQ-F-086** (legacy interaction): The system shall offer Cancel, which goes to the Admin menu wherever the administrator came from. *As built today:* When the operator presses PF12 on the Delete User screen, the system shall go to the Admin Menu (COADM01C), whichever program opened the screen. Rules: USPM-BR-100.
- **USPM-REQ-F-087** (legacy interaction): The system shall answer any unsupported action on Delete User with 'Invalid key pressed. Please see below...' and do nothing else. *As built today:* If the operator presses any key other than Enter, PF3, PF4, PF5 or PF12 on the Delete User screen, then the system shall redisplay the Delete User screen with the message 'Invalid key pressed. Please see below...' and take no other action. Rules: USPM-BR-101.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-098 | Route operator request on re-entry | legacy interaction | WHEN the administrator presses PF4 on the Delete User screen, THE Delete User screen SHALL clear the User ID, name, type and message and put the cursor on the User ID field. | medium | app/cbl/COUSR03C.cbl:106-122, app/cbl/COUSR03C.cbl:341-356 |
| USPM-BR-099 | User admin screen navigation keys | legacy interaction | WHEN the operator presses PF3 on the Delete User screen, THE User Deletion function SHALL return to the program that opened it (the User List or the Admin Menu), or to the Admin Menu (COADM01C) if no calling program is recorded. | medium | app/cbl/COUSR03C.cbl:111-118, app/cbl/COUSR03C.cbl:123-125, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR00C.cbl:200-208 |
| USPM-BR-100 | User admin screen navigation keys | legacy interaction | WHEN the operator presses PF12 on the Delete User screen, THE User Deletion function SHALL go to the Admin Menu (COADM01C), whichever program opened the screen. | medium | app/cbl/COUSR03C.cbl:111-118, app/cbl/COUSR03C.cbl:123-125, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR00C.cbl:200-208 |
| USPM-BR-101 | Reject unrecognised key | legacy interaction | WHEN the operator presses any key other than Enter, PF3, PF4, PF5 or PF12 on the Delete User screen, THE User Deletion function SHALL redisplay the Delete User screen with the message 'Invalid key pressed. Please see below...' and take no other action. | medium | app/cbl/COUSR03C.cbl:106-130, app/cpy/CSMSG01Y.cpy:20-21 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-221: When deleting a user, the system tries the delete even if reading the user first failed. Should the new system skip the delete in that case, and what message should it show? (Security team) On USPM-BR-098, USPM-BR-101.
- SME-222: When deleting a user fails, the message says "Unable to Update User...". Should this wording be kept exactly, or corrected to mention deletion? (Business analyst) On USPM-BR-098, USPM-BR-101.
- SME-223: What should the delete user screen do when it is opened directly, without being called from another screen? (Business analyst) On USPM-BR-098, USPM-BR-101.
- SME-224: On the delete user screen, what should PF3 and PF12 do? (Business analyst) On USPM-BR-098, USPM-BR-101.
- SME-225: When a user is not found, the lookup flags it as an error but the delete does not. Should both flag "user not found" the same way? (Business analyst) On USPM-BR-098, USPM-BR-101.

### Decision table gaps

None.
