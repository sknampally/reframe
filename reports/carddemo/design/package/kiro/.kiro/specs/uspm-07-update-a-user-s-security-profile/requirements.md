# Requirements: Update a user's security profile (USPM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Saves an administrator's changes to a user's first name, last name, password and user type. All fields are required, and only fields that actually changed are written. It must never change a record when a required field is blank or nothing was changed, and must report each outcome clearly.

**User story:** As an administrator, I want to save changes to a user's name, password and user type, so that the user security record stays current.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C07-N-01**: The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged. (restates USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063)
- **USPM-C07-N-02**: The system shall accept any non-blank one-character User Type on update, including codes other than 'A' and 'U'. (restates USPM-REQ-F-064)
- **USPM-C07-N-03**: The system shall save only the fields the administrator changed, confirm with 'User <id> has been updated ...', and when nothing changed, save nothing and show 'Please modify to update ...'. (restates USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067)
- **USPM-C07-N-04**: The system shall report a failed save as 'User ID NOT found...' if the user no longer exists, or 'Unable to Update User...' otherwise. (restates USPM-REQ-F-068)
- **USPM-C07-N-05**: The system shall keep a changed password exactly as the administrator typed it. (restates USPM-REQ-N-005)

## Requirements

### Requirement 1: USPM-REQ-F-059 (business rule)

**Business need (USPM-C07-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged.

**As built today:** If an administrator saves on the Update User screen (PF5 to save, or PF3 to save and exit) with the User ID blank, then the system shall reject the save, show 'User ID can NOT be empty...', place the cursor on User ID and leave the user record unchanged.

#### Acceptance criteria

1. If an administrator saves on the Update User screen (PF5 to save, or PF3 to save and exit) with the User ID blank, then the system shall reject the save, show 'User ID can NOT be empty...', place the cursor on User ID and leave the user record unchanged. (rules USPM-BR-069)
2. GIVEN Key pressed: PF5; User ID: (blank); First Name: Ann WHEN the user update processes these inputs THEN Save rejected with 'User ID can NOT be empty...'; cursor on User ID; no record written (USPM-C07-AC-01; USPM-BR-069) *Legacy interaction: PF5, PF3, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: USPM-REQ-F-060 (business rule)

**Business need (USPM-C07-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged.

**As built today:** If an administrator saves with a User ID entered but First Name blank, then the system shall reject the save, show 'First Name can NOT be empty...', place the cursor on First Name and leave the user record unchanged.

#### Acceptance criteria

1. If an administrator saves with a User ID entered but First Name blank, then the system shall reject the save, show 'First Name can NOT be empty...', place the cursor on First Name and leave the user record unchanged. (rules USPM-BR-070)
2. GIVEN Key pressed: PF5; User ID: USER0001; First Name: (blank) WHEN the user update processes these inputs THEN Save rejected with 'First Name can NOT be empty...'; cursor on First Name (USPM-C07-AC-02; USPM-BR-070) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-061 (business rule)

**Business need (USPM-C07-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged.

**As built today:** If an administrator saves with User ID and First Name entered but Last Name blank, then the system shall reject the save, show 'Last Name can NOT be empty...', place the cursor on Last Name and leave the user record unchanged.

#### Acceptance criteria

1. If an administrator saves with User ID and First Name entered but Last Name blank, then the system shall reject the save, show 'Last Name can NOT be empty...', place the cursor on Last Name and leave the user record unchanged. (rules USPM-BR-071)
2. GIVEN Key pressed: PF5; User ID: USER0001; First Name: Ann; Last Name: (blank); Password: PASSWORD; User Type: U WHEN the user update processes these inputs THEN Save rejected with 'Last Name can NOT be empty...'; cursor on Last Name; USRSEC record not rewritten (USPM-C07-AC-03; USPM-BR-071) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-062 (business rule)

**Business need (USPM-C07-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged.

**As built today:** If an administrator saves with User ID, First Name and Last Name entered but Password blank, then the system shall reject the save, show 'Password can NOT be empty...', place the cursor on Password and leave the user record unchanged.

#### Acceptance criteria

1. If an administrator saves with User ID, First Name and Last Name entered but Password blank, then the system shall reject the save, show 'Password can NOT be empty...', place the cursor on Password and leave the user record unchanged. (rules USPM-BR-072)
2. GIVEN Key pressed: PF5; User ID: USER0001; First Name: Ann; Last Name: Lee; Password: (blank) WHEN the user update processes these inputs THEN Save rejected with 'Password can NOT be empty...'; cursor on Password (USPM-C07-AC-04; USPM-BR-072) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-063 (business rule)

**Business need (USPM-C07-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, report only the first one missing ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...') and leave the user unchanged.

**As built today:** If an administrator saves with User ID, names and Password entered but User Type blank, then the system shall reject the save, show 'User Type can NOT be empty...', place the cursor on User Type and leave the user record unchanged.

#### Acceptance criteria

1. If an administrator saves with User ID, names and Password entered but User Type blank, then the system shall reject the save, show 'User Type can NOT be empty...', place the cursor on User Type and leave the user record unchanged. (rules USPM-BR-073)
2. GIVEN Key pressed: PF5; User ID: USER0001; First Name: Ann; Last Name: Lee; Password: PASSWORD; User Type: (blank) WHEN the user update processes these inputs THEN Save rejected with 'User Type can NOT be empty...'; cursor on User Type (USPM-C07-AC-05; USPM-BR-073) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: USPM-REQ-F-064 (business rule)

**Business need (USPM-C07-N-02):** The system shall accept any non-blank one-character User Type on update, including codes other than 'A' and 'U'.

**As built today:** When an administrator saves a user, the system shall check only that User Type is not blank and shall store any other one-character value, including codes other than 'A' (admin) and 'U' (regular user).

#### Acceptance criteria

1. When an administrator saves a user, the system shall check only that User Type is not blank and shall store any other one-character value, including codes other than 'A' (admin) and 'U' (regular user). (rules USPM-BR-074)
2. GIVEN User ID: USER0001; Entered User Type: (blank); Key: PF5 WHEN the User Update processes these inputs THEN Not saved; message 'User Type can NOT be empty...' (USPM-C07-AC-06; USPM-BR-074) *Legacy interaction: PF5, PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: USPM-REQ-F-065 (business rule)

**Business need (USPM-C07-N-03):** The system shall save only the fields the administrator changed, confirm with 'User <id> has been updated ...', and when nothing changed, save nothing and show 'Please modify to update ...'.

**As built today:** When a save passes the mandatory-field checks, the system shall read the stored user by User ID and replace each of First Name, Last Name, Password and User Type whose entered value differs from the stored one, leaving the others as stored.

#### Acceptance criteria

1. When a save passes the mandatory-field checks, the system shall read the stored user by User ID and replace each of First Name, Last Name, Password and User Type whose entered value differs from the stored one, leaving the others as stored. (rules USPM-BR-075)
2. GIVEN User USER0002 is stored with first name 'John', last name 'Smith', password 'PASSWORD' and user type 'U' WHEN the administrator changes First Name to 'Jon', leaves the other fields as shown, and saves THEN USER0002 has first name 'Jon', and last name 'Smith', password 'PASSWORD' and user type 'U' are unchanged (USPM-C07-AC-10; USPM-BR-075)

### Requirement 8: USPM-REQ-F-066 (business rule)

**Business need (USPM-C07-N-03):** The system shall save only the fields the administrator changed, confirm with 'User <id> has been updated ...', and when nothing changed, save nothing and show 'Please modify to update ...'.

**As built today:** When at least one of the four fields changed, the system shall rewrite the user security record (USRSEC) and show 'User <id> has been updated ...' in green.

#### Acceptance criteria

1. When at least one of the four fields changed, the system shall rewrite the user security record (USRSEC) and show 'User <id> has been updated ...' in green. (rules USPM-BR-076)
2. GIVEN User USER0002 is stored with user type 'U' WHEN the administrator changes User Type to 'A' and saves THEN USER0002 is saved with user type 'A' and 'User USER0002 has been updated ...' is shown in green (USPM-C07-AC-11; USPM-BR-076)

### Requirement 9: USPM-REQ-F-067 (business rule)

**Business need (USPM-C07-N-03):** The system shall save only the fields the administrator changed, confirm with 'User <id> has been updated ...', and when nothing changed, save nothing and show 'Please modify to update ...'.

**As built today:** When none of the four fields differs from the stored user, the system shall not write the record and shall show 'Please modify to update ...' in red.

#### Acceptance criteria

1. When none of the four fields differs from the stored user, the system shall not write the record and shall show 'Please modify to update ...' in red. (rules USPM-BR-077)
2. GIVEN User ID: USER0001; Entered fields: identical to stored; Key pressed: PF5 WHEN the user update processes these inputs THEN No write; red message 'Please modify to update ...' (USPM-C07-AC-07; USPM-BR-077)

### Requirement 10: USPM-REQ-F-068 (error handling)

**Business need (USPM-C07-N-04):** The system shall report a failed save as 'User ID NOT found...' if the user no longer exists, or 'Unable to Update User...' otherwise.

**As built today:** If rewriting the user record fails, then the system shall show 'User ID NOT found...' with the cursor on User ID if the user no longer exists, or 'Unable to Update User...' for any other failure.

#### Acceptance criteria

1. If rewriting the user record fails, then the system shall show 'User ID NOT found...' with the cursor on User ID if the user no longer exists, or 'Unable to Update User...' for any other failure. (rules USPM-BR-078)
2. GIVEN Rewrite result: record not found WHEN the user update processes these inputs THEN Message 'User ID NOT found...' (USPM-C07-AC-08; USPM-BR-078) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Rewrite result: any other error WHEN the user update processes these inputs THEN Message 'Unable to Update User...' (USPM-C07-AC-09; USPM-BR-078) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 11: USPM-REQ-N-005 (business rule)

**Business need (USPM-C07-N-05):** The system shall keep a changed password exactly as the administrator typed it.

**As built today:** When an administrator changes the password and saves, the system shall store the new password exactly as typed, with no encryption or hashing.

#### Acceptance criteria

1. When an administrator changes the password and saves, the system shall store the new password exactly as typed, with no encryption or hashing. (rules USPM-BR-079)
2. GIVEN User USER0002 is stored with password 'PASSWORD' WHEN the administrator changes Password to 'NewPass1' and saves THEN the password stored for USER0002 is 'NewPass1' exactly as typed, neither encrypted nor hashed (USPM-C07-AC-12; USPM-BR-079)
