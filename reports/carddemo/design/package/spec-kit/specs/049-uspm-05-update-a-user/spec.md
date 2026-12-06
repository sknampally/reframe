# Feature specification: Update a user

**Feature:** USPM-C05 · User Security Profile Management · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C05)

As an administrator, I want to look up a user and save changes to their record, so that their security details stay correct.

Covers the Update User screen's handling of actions it does not support, a lookup with no User ID, and a save for a User ID that is not on file. Administrators use it to keep user records correct. It must never save anything for a user who does not exist.

**Acceptance scenarios:**

1. **Given** User ID: (blank); Key: Enter, **when** the Update User screen processes these inputs, **then** 'User ID can NOT be empty...' is shown, cursor on User ID (USPM-C05-AC-01)
2. **Given** User ID: NOUSER01 (not on file); First Name: Jane; Last Name: Doe; Password: PASS1234; User Type: U; Key: PF5, **when** the User Update processes these inputs, **then** Nothing is saved; the screen ends showing 'Unable to Update User...' (after 'User ID NOT found...' was sent first) (USPM-C05-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C05-N-01**: The system shall answer any unsupported action on the Update User screen with 'Invalid key pressed. Please see below...'. (restates USPM-REQ-F-050)
- **USPM-C05-N-02**: The system shall require a User ID before looking a user up for update ('User ID can NOT be empty...'). (restates USPM-REQ-F-051)
- **USPM-C05-N-03**: The system shall save nothing when the administrator saves changes for a User ID that is not on file, and shall end on 'Unable to Update User...'. (restates USPM-REQ-F-052)

## Requirements

### Functional requirements

- **USPM-REQ-F-050** (legacy interaction): The system shall answer any unsupported action on the Update User screen with 'Invalid key pressed. Please see below...'. *As built today:* If the administrator presses a key other than Enter, PF3, PF4, PF5 or PF12 on the Update User screen, then the system shall redisplay the screen with the message 'Invalid key pressed. Please see below...'. Rules: USPM-BR-058.
- **USPM-REQ-F-051** (business rule): The system shall require a User ID before looking a user up for update ('User ID can NOT be empty...'). *As built today:* If the administrator asks to look up a user with User ID blank on the Update User screen, then the system shall show 'User ID can NOT be empty...' with the cursor on User ID and not read the user file. Rules: USPM-BR-059.
- **USPM-REQ-F-052** (error handling): The system shall save nothing when the administrator saves changes for a User ID that is not on file, and shall end on 'Unable to Update User...'. *As built today:* If an administrator saves changes (PF5) for a User ID that is not on the user security file, then the system shall save nothing and end on the message 'Unable to Update User...', the 'User ID NOT found...' message from the lookup being replaced when the save goes ahead anyway. Rules: USPM-BR-060.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-058 | Reject unsupported key press | legacy interaction | WHEN the administrator presses a key other than Enter, PF3, PF4, PF5 or PF12 on the Update User screen, THE screen SHALL be redisplayed with the message 'Invalid key pressed. Please see below...'. | medium | app/cbl/COUSR02C.cbl:127-131, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-059 | Require user ID for lookup | business rule | WHEN the administrator asks to look up a user with User ID blank, THE Update User screen SHALL show 'User ID can NOT be empty...' with the cursor on User ID and not read the user file. | medium | app/cbl/COUSR02C.cbl:143-157 |
| USPM-BR-060 | Report user not found on save | error handling | WHEN an administrator saves changes (PF5) for a User ID that is not on the user security file, THE User Update SHALL save nothing and end on the message 'Unable to Update User...', because the 'User ID NOT found...' message from the lookup is replaced when the save goes ahead anyway. | medium | app/cbl/COUSR02C.cbl:215-245, app/cbl/COUSR02C.cbl:320-353, app/cbl/COUSR02C.cbl:358-390 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-214: When updating a user, should the other PF12 key do anything, and if so what? (Business analyst) On USPM-BR-058, USPM-BR-059, USPM-BR-060.
- SME-215: On the update user screen, PF3 saves and returns to the previous screen. Should it still return if the save fails because a required field is missing, nothing changed, or the user was not found? (Business analyst) On USPM-BR-058, USPM-BR-059, USPM-BR-060.
- SME-216: On the update user screen, what message (wording and style) should appear, and when, if a lookup or save fails for a reason other than "user not found"? (Business analyst) On USPM-BR-058, USPM-BR-059, USPM-BR-060.
- SME-217: Between showing a user's details and saving changes, how long should the record be held, and what should happen if two administrators update the same user at the same time? (Architecture team) On USPM-BR-058, USPM-BR-059, USPM-BR-060.
- DEF-107: Is this intended? After the re-read on save, the error flag is not checked. A missing user leads to a REWRITE with no prior READ UPDATE and a second screen send, so the user sees 'Unable to Update User...' instead of 'User ID NOT found...'. The NOTFND branch on the REWRITE is dead code. (Subject-matter expert) On USPM-BR-060.

### Decision table gaps

None.
