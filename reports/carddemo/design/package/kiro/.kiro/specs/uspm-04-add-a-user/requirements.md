# Requirements: Add a user (USPM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Lets an administrator register a new CardDemo user with first name, last name, User ID, password and user type, so that the user can sign on. All five fields are required. The capability must never overwrite an existing user's record when the User ID is already taken.

**User story:** As an administrator, I want to add a new user with their name, User ID, password and user type, so that they can sign on to CardDemo.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C04-N-01**: The system shall offer Add User only within a signed-on session, from the administrator menu, and shall send anyone without a session to sign-on. (restates USPM-REQ-F-039, USPM-REQ-N-002)
- **USPM-C04-N-02**: The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted. (restates USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045)
- **USPM-C04-N-03**: The system shall register the new user under their User ID with the first name, last name, password and user type as entered, the password kept exactly as typed. (restates USPM-REQ-F-046, USPM-REQ-N-003)
- **USPM-C04-N-04**: The system shall confirm a successful addition with 'User <User ID> has been added ...' and clear the form for the next user. (restates USPM-REQ-F-047)
- **USPM-C04-N-05**: The system shall refuse a User ID that already exists ('User ID already exist...'), keeping what was entered, and shall report any other failure as 'Unable to Add User...'. In both cases no user is added. (restates USPM-REQ-F-048, USPM-REQ-F-049)

## Requirements

### Requirement 1: USPM-REQ-F-039 (business rule)

**Business need (USPM-C04-N-01):** The system shall offer Add User only within a signed-on session, from the administrator menu, and shall send anyone without a session to sign-on.

**As built today:** When the Add User or View User transaction starts without session data, the system shall transfer control to the sign-on program instead of showing the screen.

#### Acceptance criteria

1. When the Add User or View User transaction starts without session data, the system shall transfer control to the sign-on program instead of showing the screen. (rules USPM-BR-045)
2. GIVEN transaction: CU01 typed on a blank terminal WHEN the user administration screens processes these inputs THEN The sign-on screen is shown (USPM-C04-AC-01; USPM-BR-045)

### Requirement 2: USPM-REQ-N-002 (business rule)

**Business need (USPM-C04-N-01):** The system shall offer Add User only within a signed-on session, from the administrator menu, and shall send anyone without a session to sign-on.

**As built today:** While session data is present, the system shall show the Add User screen without checking the session's user type, administrators alone reaching it only because sign-on sends only admin users to the admin menu that offers it.

#### Acceptance criteria

1. While session data is present, the system shall show the Add User screen without checking the session's user type, administrators alone reaching it only because sign-on sends only admin users to the admin menu that offers it. (rules USPM-BR-046)
2. GIVEN route: Admin menu option 2; session user type: A WHEN the Add User program processes these inputs THEN Add User screen shown (USPM-C04-AC-02; USPM-BR-046)

### Requirement 3: USPM-REQ-F-040 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** When an administrator presses Enter on the Add User screen, the system shall check the fields in the order First Name, Last Name, User ID, Password, User Type, report only the first one that is blank, place the cursor on that field and add no user.

#### Acceptance criteria

1. When an administrator presses Enter on the Add User screen, the system shall check the fields in the order First Name, Last Name, User ID, Password, User Type, report only the first one that is blank, place the cursor on that field and add no user. (rules USPM-BR-047)
2. GIVEN First Name: blank; Last Name: blank WHEN the Add User function processes these inputs THEN Only 'First Name can NOT be empty...' is shown, cursor on First Name; no user added (USPM-C04-AC-03; USPM-BR-047) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN First Name: JANE; Last Name: blank; User ID: JDOE0001; Password: set; User Type: U WHEN the Add User function processes these inputs THEN 'Last Name can NOT be empty...' is shown, cursor on Last Name; no user added (USPM-C04-AC-04; USPM-BR-047) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-041 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** If the First Name is blank, then the system shall show 'First Name can NOT be empty...' with the cursor on First Name and add no user.

#### Acceptance criteria

1. If the First Name is blank, then the system shall show 'First Name can NOT be empty...' with the cursor on First Name and add no user. (rules USPM-BR-048)
2. GIVEN First Name: blank WHEN the Add User function processes these inputs THEN 'First Name can NOT be empty...'; no user added (USPM-C04-AC-05; USPM-BR-048) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-042 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** If the First Name is entered and the Last Name is blank, then the system shall show 'Last Name can NOT be empty...' with the cursor on Last Name and add no user.

#### Acceptance criteria

1. If the First Name is entered and the Last Name is blank, then the system shall show 'Last Name can NOT be empty...' with the cursor on Last Name and add no user. (rules USPM-BR-049)
2. GIVEN First Name: JANE; Last Name: blank WHEN the Add User function processes these inputs THEN 'Last Name can NOT be empty...'; no user added (USPM-C04-AC-06; USPM-BR-049) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: USPM-REQ-F-043 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** If both names are entered and the User ID is blank, then the system shall show 'User ID can NOT be empty...' with the cursor on User ID and add no user.

#### Acceptance criteria

1. If both names are entered and the User ID is blank, then the system shall show 'User ID can NOT be empty...' with the cursor on User ID and add no user. (rules USPM-BR-050)
2. GIVEN First Name: JANE; Last Name: DOE; User ID: blank WHEN the Add User function processes these inputs THEN 'User ID can NOT be empty...'; no user added (USPM-C04-AC-07; USPM-BR-050) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: USPM-REQ-F-044 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** If both names and the User ID are entered and the Password is blank, then the system shall show 'Password can NOT be empty...' with the cursor on Password and add no user.

#### Acceptance criteria

1. If both names and the User ID are entered and the Password is blank, then the system shall show 'Password can NOT be empty...' with the cursor on Password and add no user. (rules USPM-BR-051)
2. GIVEN First Name: JANE; Last Name: DOE; User ID: JDOE0001; Password: blank WHEN the Add User function processes these inputs THEN 'Password can NOT be empty...'; no user added (USPM-C04-AC-08; USPM-BR-051) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: USPM-REQ-F-045 (business rule)

**Business need (USPM-C04-N-02):** The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted.

**As built today:** If all other fields are entered and the User Type is blank, then the system shall show 'User Type can NOT be empty...' with the cursor on User Type and add no user, accepting any non-blank one-character value as User Type.

#### Acceptance criteria

1. If all other fields are entered and the User Type is blank, then the system shall show 'User Type can NOT be empty...' with the cursor on User Type and add no user, accepting any non-blank one-character value as User Type. (rules USPM-BR-052)
2. GIVEN User Type: blank; other fields: all entered WHEN the Add User function processes these inputs THEN 'User Type can NOT be empty...'; no user added (USPM-C04-AC-09; USPM-BR-052) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN User Type: X; other fields: all entered WHEN the Add User function processes these inputs THEN No validation message; the add proceeds with user type 'X' (USPM-C04-AC-10; USPM-BR-052) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: USPM-REQ-F-046 (business rule)

**Business need (USPM-C04-N-03):** The system shall register the new user under their User ID with the first name, last name, password and user type as entered, the password kept exactly as typed.

**As built today:** When all five fields are entered, the system shall write a new user security record keyed by the User ID, holding the first name, last name, password and user type as entered.

#### Acceptance criteria

1. When all five fields are entered, the system shall write a new user security record keyed by the User ID, holding the first name, last name, password and user type as entered. (rules USPM-BR-053)
2. GIVEN No user USER0010 exists WHEN the administrator adds First Name 'Jane', Last Name 'Doe', User ID 'USER0010', Password 'PASSWORD' and User Type 'U' THEN a user USER0010 exists with first name 'Jane', last name 'Doe', password 'PASSWORD' and user type 'U' (USPM-C04-AC-13; USPM-BR-053)

### Requirement 10: USPM-REQ-N-003 (business rule)

**Business need (USPM-C04-N-03):** The system shall register the new user under their User ID with the first name, last name, password and user type as entered, the password kept exactly as typed.

**As built today:** The system shall store the new user's password exactly as typed, without encryption or hashing.

#### Acceptance criteria

1. The system shall store the new user's password exactly as typed, without encryption or hashing. (rules USPM-BR-054)
2. GIVEN No user USER0011 exists WHEN the administrator adds USER0011 with Password 'Secret12' and the other fields filled in THEN the password stored for USER0011 is 'Secret12' exactly as typed, neither encrypted nor hashed (USPM-C04-AC-14; USPM-BR-054)

### Requirement 11: USPM-REQ-F-047 (formatting)

**Business need (USPM-C04-N-04):** The system shall confirm a successful addition with 'User <User ID> has been added ...' and clear the form for the next user.

**As built today:** When the new user record is written, the system shall clear all fields, put the cursor on First Name and show in green 'User <User ID> has been added ...'.

#### Acceptance criteria

1. When the new user record is written, the system shall clear all fields, put the cursor on First Name and show in green 'User <User ID> has been added ...'. (rules USPM-BR-055)
2. GIVEN No user USER0010 exists WHEN the administrator adds USER0010 with all five fields filled in THEN all fields are cleared, focus is on First Name, and 'User USER0010 has been added ...' is shown in green (USPM-C04-AC-15; USPM-BR-055)

### Requirement 12: USPM-REQ-F-048 (business rule)

**Business need (USPM-C04-N-05):** The system shall refuse a User ID that already exists ('User ID already exist...'), keeping what was entered, and shall report any other failure as 'Unable to Add User...'. In both cases no user is added.

**As built today:** If a user with the same User ID already exists, then the system shall write nothing, show 'User ID already exist...' and place the cursor on User ID, keeping the entered values.

#### Acceptance criteria

1. If a user with the same User ID already exists, then the system shall write nothing, show 'User ID already exist...' and place the cursor on User ID, keeping the entered values. (rules USPM-BR-056)
2. GIVEN User ID: ADMIN001; existing users: ADMIN001 exists WHEN the Add User function processes these inputs THEN 'User ID already exist...'; no record changed (USPM-C04-AC-11; USPM-BR-056) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: USPM-REQ-F-049 (error handling)

**Business need (USPM-C04-N-05):** The system shall refuse a User ID that already exists ('User ID already exist...'), keeping what was entered, and shall report any other failure as 'Unable to Add User...'. In both cases no user is added.

**As built today:** If the write of the new user record fails for any other reason, then the system shall show 'Unable to Add User...' with the cursor on First Name and add no user.

#### Acceptance criteria

1. If the write of the new user record fails for any other reason, then the system shall show 'Unable to Add User...' with the cursor on First Name and add no user. (rules USPM-BR-057)
2. GIVEN user security file: not available WHEN the Add User function processes these inputs THEN 'Unable to Add User...' (USPM-C04-AC-12; USPM-BR-057) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
