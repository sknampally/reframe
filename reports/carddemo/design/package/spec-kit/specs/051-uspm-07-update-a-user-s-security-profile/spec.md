# Feature specification: Update a user's security profile

**Feature:** USPM-C07 · User Security Profile Management · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C07)

As an administrator, I want to save changes to a user's name, password and user type, so that the user security record stays current.

Saves an administrator's changes to a user's first name, last name, password and user type. All fields are required, and only fields that actually changed are written. It must never change a record when a required field is blank or nothing was changed, and must report each outcome clearly.

**Acceptance scenarios:**

1. **Given** Key pressed: PF5; User ID: (blank); First Name: Ann, **when** the user update processes these inputs, **then** Save rejected with 'User ID can NOT be empty...'; cursor on User ID; no record written (USPM-C07-AC-01)
2. **Given** Key pressed: PF5; User ID: USER0001; First Name: (blank), **when** the user update processes these inputs, **then** Save rejected with 'First Name can NOT be empty...'; cursor on First Name (USPM-C07-AC-02)
3. **Given** Key pressed: PF5; User ID: USER0001; First Name: Ann; Last Name: (blank); Password: PASSWORD; User Type: U, **when** the user update processes these inputs, **then** Save rejected with 'Last Name can NOT be empty...'; cursor on Last Name; USRSEC record not rewritten (USPM-C07-AC-03)
4. **Given** Key pressed: PF5; User ID: USER0001; First Name: Ann; Last Name: Lee; Password: (blank), **when** the user update processes these inputs, **then** Save rejected with 'Password can NOT be empty...'; cursor on Password (USPM-C07-AC-04)
5. **Given** Key pressed: PF5; User ID: USER0001; First Name: Ann; Last Name: Lee; Password: PASSWORD; User Type: (blank), **when** the user update processes these inputs, **then** Save rejected with 'User Type can NOT be empty...'; cursor on User Type (USPM-C07-AC-05)
6. **Given** User ID: USER0001; Entered User Type: (blank); Key: PF5, **when** the User Update processes these inputs, **then** Not saved; message 'User Type can NOT be empty...' (USPM-C07-AC-06)
7. **Given** User ID: USER0001; Entered fields: identical to stored; Key pressed: PF5, **when** the user update processes these inputs, **then** No write; red message 'Please modify to update ...' (USPM-C07-AC-07)
8. **Given** Rewrite result: record not found, **when** the user update processes these inputs, **then** Message 'User ID NOT found...' (USPM-C07-AC-08)
9. **Given** Rewrite result: any other error, **when** the user update processes these inputs, **then** Message 'Unable to Update User...' (USPM-C07-AC-09)
10. **Given** User USER0002 is stored with first name 'John', last name 'Smith', password 'PASSWORD' and user type 'U', **when** the administrator changes First Name to 'Jon', leaves the other fields as shown, and saves, **then** USER0002 has first name 'Jon', and last name 'Smith', password 'PASSWORD' and user type 'U' are unchanged (USPM-C07-AC-10)
11. **Given** User USER0002 is stored with user type 'U', **when** the administrator changes User Type to 'A' and saves, **then** USER0002 is saved with user type 'A' and 'User USER0002 has been updated ...' is shown in green (USPM-C07-AC-11)
12. **Given** User USER0002 is stored with password 'PASSWORD', **when** the administrator changes Password to 'NewPass1' and saves, **then** the password stored for USER0002 is 'NewPass1' exactly as typed, neither encrypted nor hashed (USPM-C07-AC-12)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C07-N-01**: The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged. (restates USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063)
- **USPM-C07-N-02**: The system shall accept any non-blank one-character User Type on update, including codes other than 'A' and 'U'. (restates USPM-REQ-F-064)
- **USPM-C07-N-03**: The system shall save only the fields the administrator changed, confirm with 'User <id> has been updated ...', and when nothing changed, save nothing and show 'Please modify to update ...'. (restates USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067)
- **USPM-C07-N-04**: The system shall report a failed save as 'User ID NOT found...' if the user no longer exists, or 'Unable to Update User...' otherwise. (restates USPM-REQ-F-068)
- **USPM-C07-N-05**: The system shall keep a changed password exactly as the administrator typed it. (restates USPM-REQ-N-005)

## Requirements

### Functional requirements

- **USPM-REQ-F-059** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged. *As built today:* If an administrator saves on the Update User screen (PF5 to save, or PF3 to save and exit) with the User ID blank, then the system shall reject the save, show 'User ID can NOT be empty...', place the cursor on User ID and leave the user record unchanged. Rules: USPM-BR-069.
- **USPM-REQ-F-060** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged. *As built today:* If an administrator saves with a User ID entered but First Name blank, then the system shall reject the save, show 'First Name can NOT be empty...', place the cursor on First Name and leave the user record unchanged. Rules: USPM-BR-070.
- **USPM-REQ-F-061** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged. *As built today:* If an administrator saves with User ID and First Name entered but Last Name blank, then the system shall reject the save, show 'Last Name can NOT be empty...', place the cursor on Last Name and leave the user record unchanged. Rules: USPM-BR-071.
- **USPM-REQ-F-062** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged. *As built today:* If an administrator saves with User ID, First Name and Last Name entered but Password blank, then the system shall reject the save, show 'Password can NOT be empty...', place the cursor on Password and leave the user record unchanged. Rules: USPM-BR-072.
- **USPM-REQ-F-063** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged. *As built today:* If an administrator saves with User ID, names and Password entered but User Type blank, then the system shall reject the save, show 'User Type can NOT be empty...', place the cursor on User Type and leave the user record unchanged. Rules: USPM-BR-073.
- **USPM-REQ-F-064** (business rule): The system shall accept any non-blank one-character User Type on update, including codes other than 'A' and 'U'. *As built today:* When an administrator saves a user, the system shall check only that User Type is not blank and shall store any other one-character value, including codes other than 'A' (admin) and 'U' (regular user). Rules: USPM-BR-074.
- **USPM-REQ-F-065** (business rule): The system shall save only the fields the administrator changed, confirm with 'User <id> has been updated ...', and when nothing changed, save nothing and show 'Please modify to update ...'. *As built today:* When a save passes the mandatory-field checks, the system shall read the stored user by User ID and replace each of First Name, Last Name, Password and User Type whose entered value differs from the stored one, leaving the others as stored. Rules: USPM-BR-075.
- **USPM-REQ-F-066** (business rule): The system shall save only the fields the administrator changed, confirm with 'User <id> has been updated ...', and when nothing changed, save nothing and show 'Please modify to update ...'. *As built today:* When at least one of the four fields changed, the system shall rewrite the user security record (USRSEC) and show 'User <id> has been updated ...' in green. Rules: USPM-BR-076.
- **USPM-REQ-F-067** (business rule): The system shall save only the fields the administrator changed, confirm with 'User <id> has been updated ...', and when nothing changed, save nothing and show 'Please modify to update ...'. *As built today:* When none of the four fields differs from the stored user, the system shall not write the record and shall show 'Please modify to update ...' in red. Rules: USPM-BR-077.
- **USPM-REQ-F-068** (error handling): The system shall report a failed save as 'User ID NOT found...' if the user no longer exists, or 'Unable to Update User...' otherwise. *As built today:* If rewriting the user record fails, then the system shall show 'User ID NOT found...' with the cursor on User ID if the user no longer exists, or 'Unable to Update User...' for any other failure. Rules: USPM-BR-078.
- **USPM-REQ-N-005** (business rule): The system shall keep a changed password exactly as the administrator typed it. *As built today:* When an administrator changes the password and saves, the system shall store the new password exactly as typed, with no encryption or hashing. Rules: USPM-BR-079.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-069 | Require user ID for update | business rule | WHEN an administrator saves on the Update User screen (PF5 to save, or PF3 to save and exit) with the User ID blank, THE user update SHALL reject the save, show 'User ID can NOT be empty...', place the cursor on User ID and leave the user record unchanged. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-070 | Require first name for update | business rule | WHEN an administrator saves with a User ID entered but First Name blank, THE user update SHALL reject the save, show 'First Name can NOT be empty...', place the cursor on First Name and leave the user record unchanged. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-071 | Require last name for update | business rule | WHEN an administrator saves with User ID and First Name entered but Last Name blank, THE user update SHALL reject the save, show 'Last Name can NOT be empty...', place the cursor on Last Name and leave the user record unchanged. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-072 | Require password for update | business rule | WHEN an administrator saves with User ID, First Name and Last Name entered but Password blank, THE user update SHALL reject the save, show 'Password can NOT be empty...', place the cursor on Password and leave the user record unchanged. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-073 | Require user type for update | business rule | WHEN an administrator saves with User ID, names and Password entered but User Type blank, THE user update SHALL reject the save, show 'User Type can NOT be empty...', place the cursor on User Type and leave the user record unchanged. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-074 | User Type accepted without checking it is a valid role code | business rule | WHEN an administrator saves a user (PF5 or PF3), THE User Update SHALL check only that User Type is not blank ('User Type can NOT be empty...') and SHALL store any other one-character value, including codes other than 'A' (admin) and 'U' (regular user). | medium | app/cbl/COUSR02C.cbl:204-209, app/cbl/COUSR02C.cbl:231-237, app/cbl/COUSR02C.cbl:368-376, app/bms/COUSR02.bms:145-148 |
| USPM-BR-075 | Detect changed user attributes | business rule | WHEN a save passes the mandatory-field checks, THE user update SHALL read the stored user by User ID and replace each of First Name, Last Name, Password and User Type whose entered value differs from the stored one, leaving the others as stored. | high | app/cbl/COUSR02C.cbl:215-245, app/cbl/COUSR02C.cbl:320-353, app/cbl/COUSR02C.cbl:358-390 |
| USPM-BR-076 | Save only when changes exist | business rule | WHEN at least one of the four fields changed, THE user update SHALL rewrite the user security record (USRSEC) and show 'User <id> has been updated ...' in green. | high | app/cbl/COUSR02C.cbl:215-245, app/cbl/COUSR02C.cbl:320-353, app/cbl/COUSR02C.cbl:358-390 |
| USPM-BR-077 | Save only when changes exist | business rule | WHEN none of the four fields differs from the stored user, THE user update SHALL not write the record and SHALL show 'Please modify to update ...' in red. | high | app/cbl/COUSR02C.cbl:215-245, app/cbl/COUSR02C.cbl:320-353, app/cbl/COUSR02C.cbl:358-390 |
| USPM-BR-078 | Confirm successful user update | error handling | WHEN rewriting the user record fails, THE user update SHALL show 'User ID NOT found...' with the cursor on User ID if the user no longer exists, or 'Unable to Update User...' for any other failure. | high | app/cbl/COUSR02C.cbl:215-245, app/cbl/COUSR02C.cbl:320-353, app/cbl/COUSR02C.cbl:358-390 |
| USPM-BR-079 | Passwords are held, displayed and compared in clear text | business rule | WHEN an administrator changes the password and saves, THE User Update SHALL store the new password exactly as typed, with no encryption or hashing. | medium | app/cbl/COUSR02C.cbl:166-171, app/cbl/COUSR02C.cbl:227-230, app/bms/COUSR02.bms:130-133, app/cpy/CSUSR01Y.cpy:21 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-214: When updating a user, should the other PF12 key do anything, and if so what? (Business analyst) On USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-075, USPM-BR-077, USPM-BR-078.
- SME-215: On the update user screen, PF3 saves and returns to the previous screen. Should it still return if the save fails because a required field is missing, nothing changed, or the user was not found? (Business analyst) On USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-075, USPM-BR-077, USPM-BR-078.
- SME-216: On the update user screen, what message (wording and style) should appear, and when, if a lookup or save fails for a reason other than "user not found"? (Business analyst) On USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-075, USPM-BR-077, USPM-BR-078.
- SME-217: Between showing a user's details and saving changes, how long should the record be held, and what should happen if two administrators update the same user at the same time? (Architecture team) On USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-075, USPM-BR-077, USPM-BR-078.
- SME-218: Must the new system store passwords securely (hashed) and enforce a password policy (length, complexity, reuse)? Should administrators be able to see a user's password, or only reset it? (Information security officer) On USPM-BR-079.
- SME-219: Should user type be limited to 'A' (administrator) and 'U' (regular user), is that checked anywhere today, and should making a user an administrator need extra approval? (Information security officer) On USPM-BR-074.
- SME-220: Is the rule "save a user update only when at least one field actually changed" critical to the system's core purpose, or a rule that would be costly to get wrong (top priority)? (User administration business owner) On USPM-BR-077.
- DEF-051: Is this intended? On PF3 (save and exit) the program runs the same checks but then leaves for the previous screen regardless of the result, so a failed check's message is sent and immediately replaced by the next screen; the administrator exits without the save and without seeing why. (Subject-matter expert) On USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073.
- DEF-082: Is this intended? If the read of the user during a save fails (user not found or another error), the program sets the error flag but does not check it again: it still compares the entered fields with the unread record and attempts the rewrite, so the 'User ID NOT found...' or 'Unable to lookup User...' message may be overwritten by a rewrite outcome. (Subject-matter expert) On USPM-BR-075, USPM-BR-077, USPM-BR-078.
- DEF-163: Is this intended? User Type is not checked against the valid role codes 'A' and 'U'. Any other value is saved, and at sign-on that user is treated as a regular user. (Subject-matter expert) On USPM-BR-074.

### Decision table gaps

None.
