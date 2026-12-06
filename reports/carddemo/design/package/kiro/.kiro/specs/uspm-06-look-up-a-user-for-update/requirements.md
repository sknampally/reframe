# Requirements: Look up a user for update (USPM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Brings up an existing user's name, password and user type on the Update User screen so that an administrator can edit them. The user is either chosen from the user list or typed in. It must never display the stored password on screen.

**User story:** As an administrator, I want to bring up an existing user's details on the Update User screen, so that I can see and edit their security profile.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C06-N-01**: The system shall open Update User only within a signed-on session and shall send anyone without a session to sign-on. (restates USPM-REQ-F-053)
- **USPM-C06-N-02**: The system shall open Update User with the user chosen on the user list already looked up, or empty and ready for a User ID when none was chosen. (restates USPM-REQ-F-054, USPM-REQ-F-055)
- **USPM-C06-N-03**: The system shall show a found user's first name, last name, password and user type for editing, with 'Press PF5 key to save your updates ...', and shall never show the password itself on screen. (restates USPM-REQ-F-056, USPM-REQ-N-004)
- **USPM-C06-N-04**: The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support. (restates USPM-REQ-F-057, USPM-REQ-F-058)

## Requirements

### Requirement 1: USPM-REQ-F-053 (business rule)

**Business need (USPM-C06-N-01):** The system shall open Update User only within a signed-on session and shall send anyone without a session to sign-on.

**As built today:** When the Update User program is started without any session data from a calling screen, the system shall transfer to the sign-on program (COSGN00C).

#### Acceptance criteria

1. When the Update User program is started without any session data from a calling screen, the system shall transfer to the sign-on program (COSGN00C). (rules USPM-BR-061)
2. GIVEN Entry: transaction CU02 typed directly, no session data WHEN the system processes these inputs THEN Sign-on screen is shown (USPM-C06-AC-01; USPM-BR-061)

### Requirement 2: USPM-REQ-F-054 (business rule)

**Business need (USPM-C06-N-02):** The system shall open Update User with the user chosen on the user list already looked up, or empty and ready for a User ID when none was chosen.

**As built today:** When the Update User program is first entered with a user selected for update on the User List screen, the system shall pre-fill User ID with that user, look the user up and display their details.

#### Acceptance criteria

1. When the Update User program is first entered with a user selected for update on the User List screen, the system shall pre-fill User ID with that user, look the user up and display their details. (rules USPM-BR-062)
2. GIVEN User USER0002 (first name 'John', last name 'Smith', user type 'U') is marked 'U' on the user list WHEN the Update User screen opens THEN User ID shows 'USER0002' with first name 'John', last name 'Smith' and user type 'U' already looked up and displayed (USPM-C06-AC-08; USPM-BR-062)

### Requirement 3: USPM-REQ-F-055 (formatting)

**Business need (USPM-C06-N-02):** The system shall open Update User with the user chosen on the user list already looked up, or empty and ready for a User ID when none was chosen.

**As built today:** When the Update User program is first entered with no user selected, the system shall show the Update User screen empty with the cursor on User ID.

#### Acceptance criteria

1. When the Update User program is first entered with no user selected, the system shall show the Update User screen empty with the cursor on User ID. (rules USPM-BR-063)
2. GIVEN Entry: Admin menu option 3 'User Update (Security)' WHEN the Update User screen processes these inputs THEN Empty Update User screen, cursor on User ID (USPM-C06-AC-02; USPM-BR-063) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-056 (formatting)

**Business need (USPM-C06-N-03):** The system shall show a found user's first name, last name, password and user type for editing, with 'Press PF5 key to save your updates ...', and shall never show the password itself on screen.

**As built today:** When the administrator presses Enter with a User ID that exists in the user security file (USRSEC), the system shall show that user's first name, last name, password (in a hidden field) and user type for editing, with the message 'Press PF5 key to save your updates ...' in neutral colour.

#### Acceptance criteria

1. When the administrator presses Enter with a User ID that exists in the user security file (USRSEC), the system shall show that user's first name, last name, password (in a hidden field) and user type for editing, with the message 'Press PF5 key to save your updates ...' in neutral colour. (rules USPM-BR-064, USPM-BR-065)
2. GIVEN User ID: USER0001; Key: Enter WHEN the Update User screen processes these inputs THEN First name, last name, user type and the (hidden) password of USER0001 are shown, ready to edit (USPM-C06-AC-03; USPM-BR-064) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN User ID: USER0001; Key: Enter WHEN the Update User screen processes these inputs THEN 'Press PF5 key to save your updates ...' shown in neutral colour (USPM-C06-AC-04; USPM-BR-065) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-057 (business rule)

**Business need (USPM-C06-N-04):** The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support.

**As built today:** If the administrator presses Enter with a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', place the cursor on User ID and leave the first name, last name, password and user type blank.

#### Acceptance criteria

1. If the administrator presses Enter with a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', place the cursor on User ID and leave the first name, last name, password and user type blank. (rules USPM-BR-066)
2. GIVEN User ID: USER9999; Key: Enter WHEN the Update User screen processes these inputs THEN 'User ID NOT found...' is shown, cursor on User ID, edit fields blank (USPM-C06-AC-05; USPM-BR-066) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: USPM-REQ-F-058 (error handling)

**Business need (USPM-C06-N-04):** The system shall report a User ID not on file with 'User ID NOT found...' and blank details, and any other lookup failure with 'Unable to lookup User...', logging the failure for support.

**As built today:** If reading the user security file fails for any reason other than the user not being found, then the system shall show 'Unable to lookup User...' with the cursor on First Name and write the response codes to the job log.

#### Acceptance criteria

1. If reading the user security file fails for any reason other than the user not being found, then the system shall show 'Unable to lookup User...' with the cursor on First Name and write the response codes to the job log. (rules USPM-BR-067)
2. GIVEN User ID: USER0001; USRSEC file: closed / unavailable WHEN the Update User screen processes these inputs THEN 'Unable to lookup User...' is shown (USPM-C06-AC-06; USPM-BR-067) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: USPM-REQ-N-004 (business rule)

**Business need (USPM-C06-N-03):** The system shall show a found user's first name, last name, password and user type for editing, with 'Press PF5 key to save your updates ...', and shall never show the password itself on screen.

**As built today:** When an administrator looks up a user, the system shall send the stored password in clear text to the screen's password field, which is set not to display (DRK), so the value travels to the terminal unmasked though it is not visible.

#### Acceptance criteria

1. When an administrator looks up a user, the system shall send the stored password in clear text to the screen's password field, which is set not to display (DRK), so the value travels to the terminal unmasked though it is not visible. (rules USPM-BR-068)
2. GIVEN User ID: USER0001; Stored password: PASSWORD; Key: ENTER WHEN the User Update processes these inputs THEN The password field holds 'PASSWORD' in clear text (not shown on screen); message 'Press PF5 key to save your updates ...' (USPM-C06-AC-07; USPM-BR-068) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
