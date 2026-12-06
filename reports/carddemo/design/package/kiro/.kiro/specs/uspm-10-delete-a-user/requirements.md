# Requirements: Delete a user (USPM-C10)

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
