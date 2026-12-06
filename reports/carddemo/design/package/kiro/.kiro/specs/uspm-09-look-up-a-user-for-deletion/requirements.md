# Requirements: Look up a user for deletion (USPM-C09)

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
