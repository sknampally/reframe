# Feature specification: Add a user

**Feature:** USPM-C04 · User Security Profile Management · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C04)

As an administrator, I want to add a new user with their name, User ID, password and user type, so that they can sign on to CardDemo.

Lets an administrator register a new CardDemo user with first name, last name, User ID, password and user type, so that the user can sign on. All five fields are required. The capability must never overwrite an existing user's record when the User ID is already taken.

**Acceptance scenarios:**

1. **Given** transaction: CU01 typed on a blank terminal, **when** the user administration screens processes these inputs, **then** The sign-on screen is shown (USPM-C04-AC-01)
2. **Given** route: Admin menu option 2; session user type: A, **when** the Add User program processes these inputs, **then** Add User screen shown (USPM-C04-AC-02)
3. **Given** First Name: blank; Last Name: blank, **when** the Add User function processes these inputs, **then** Only 'First Name can NOT be empty...' is shown, cursor on First Name; no user added (USPM-C04-AC-03)
4. **Given** First Name: JANE; Last Name: blank; User ID: JDOE0001; Password: set; User Type: U, **when** the Add User function processes these inputs, **then** 'Last Name can NOT be empty...' is shown, cursor on Last Name; no user added (USPM-C04-AC-04)
5. **Given** First Name: blank, **when** the Add User function processes these inputs, **then** 'First Name can NOT be empty...'; no user added (USPM-C04-AC-05)
6. **Given** First Name: JANE; Last Name: blank, **when** the Add User function processes these inputs, **then** 'Last Name can NOT be empty...'; no user added (USPM-C04-AC-06)
7. **Given** First Name: JANE; Last Name: DOE; User ID: blank, **when** the Add User function processes these inputs, **then** 'User ID can NOT be empty...'; no user added (USPM-C04-AC-07)
8. **Given** First Name: JANE; Last Name: DOE; User ID: JDOE0001; Password: blank, **when** the Add User function processes these inputs, **then** 'Password can NOT be empty...'; no user added (USPM-C04-AC-08)
9. **Given** User Type: blank; other fields: all entered, **when** the Add User function processes these inputs, **then** 'User Type can NOT be empty...'; no user added (USPM-C04-AC-09)
10. **Given** User Type: X; other fields: all entered, **when** the Add User function processes these inputs, **then** No validation message; the add proceeds with user type 'X' (USPM-C04-AC-10)
11. **Given** User ID: ADMIN001; existing users: ADMIN001 exists, **when** the Add User function processes these inputs, **then** 'User ID already exist...'; no record changed (USPM-C04-AC-11)
12. **Given** user security file: not available, **when** the Add User function processes these inputs, **then** 'Unable to Add User...' (USPM-C04-AC-12)
13. **Given** No user USER0010 exists, **when** the administrator adds First Name 'Jane', Last Name 'Doe', User ID 'USER0010', Password 'PASSWORD' and User Type 'U', **then** a user USER0010 exists with first name 'Jane', last name 'Doe', password 'PASSWORD' and user type 'U' (USPM-C04-AC-13)
14. **Given** No user USER0011 exists, **when** the administrator adds USER0011 with Password 'Secret12' and the other fields filled in, **then** the password stored for USER0011 is 'Secret12' exactly as typed, neither encrypted nor hashed (USPM-C04-AC-14)
15. **Given** No user USER0010 exists, **when** the administrator adds USER0010 with all five fields filled in, **then** all fields are cleared, focus is on First Name, and 'User USER0010 has been added ...' is shown in green (USPM-C04-AC-15)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C04-N-01**: The system shall offer Add User only within a signed-on session, from the administrator menu, and shall send anyone without a session to sign-on. (restates USPM-REQ-F-039, USPM-REQ-N-002)
- **USPM-C04-N-02**: The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted. (restates USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045)
- **USPM-C04-N-03**: The system shall register the new user under their User ID with the first name, last name, password and user type as entered, the password kept exactly as typed. (restates USPM-REQ-F-046, USPM-REQ-N-003)
- **USPM-C04-N-04**: The system shall confirm a successful addition with 'User <User ID> has been added ...' and clear the form for the next user. (restates USPM-REQ-F-047)
- **USPM-C04-N-05**: The system shall refuse a User ID that already exists ('User ID already exist...'), keeping what was entered, and shall report any other failure as 'Unable to Add User...'. In both cases no user is added. (restates USPM-REQ-F-048, USPM-REQ-F-049)

## Requirements

### Functional requirements

- **USPM-REQ-F-039** (business rule): The system shall offer Add User only within a signed-on session, from the administrator menu, and shall send anyone without a session to sign-on. *As built today:* When the Add User or View User transaction starts without session data, the system shall transfer control to the sign-on program instead of showing the screen. Rules: USPM-BR-045.
- **USPM-REQ-N-002** (business rule): The system shall offer Add User only within a signed-on session, from the administrator menu, and shall send anyone without a session to sign-on. *As built today:* While session data is present, the system shall show the Add User screen without checking the session's user type, administrators alone reaching it only because sign-on sends only admin users to the admin menu that offers it. Rules: USPM-BR-046.
- **USPM-REQ-F-040** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted. *As built today:* When an administrator presses Enter on the Add User screen, the system shall check the fields in the order First Name, Last Name, User ID, Password, User Type, report only the first one that is blank, place the cursor on that field and add no user. Rules: USPM-BR-047.
- **USPM-REQ-F-041** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted. *As built today:* If the First Name is blank, then the system shall show 'First Name can NOT be empty...' with the cursor on First Name and add no user. Rules: USPM-BR-048.
- **USPM-REQ-F-042** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted. *As built today:* If the First Name is entered and the Last Name is blank, then the system shall show 'Last Name can NOT be empty...' with the cursor on Last Name and add no user. Rules: USPM-BR-049.
- **USPM-REQ-F-043** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted. *As built today:* If both names are entered and the User ID is blank, then the system shall show 'User ID can NOT be empty...' with the cursor on User ID and add no user. Rules: USPM-BR-050.
- **USPM-REQ-F-044** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted. *As built today:* If both names and the User ID are entered and the Password is blank, then the system shall show 'Password can NOT be empty...' with the cursor on Password and add no user. Rules: USPM-BR-051.
- **USPM-REQ-F-045** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, in that order, and report only the first one missing: 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...' or 'User Type can NOT be empty...'. Any non-blank one-character User Type is accepted. *As built today:* If all other fields are entered and the User Type is blank, then the system shall show 'User Type can NOT be empty...' with the cursor on User Type and add no user, accepting any non-blank one-character value as User Type. Rules: USPM-BR-052.
- **USPM-REQ-F-046** (business rule): The system shall register the new user under their User ID with the first name, last name, password and user type as entered, the password kept exactly as typed. *As built today:* When all five fields are entered, the system shall write a new user security record keyed by the User ID, holding the first name, last name, password and user type as entered. Rules: USPM-BR-053.
- **USPM-REQ-N-003** (business rule): The system shall register the new user under their User ID with the first name, last name, password and user type as entered, the password kept exactly as typed. *As built today:* The system shall store the new user's password exactly as typed, without encryption or hashing. Rules: USPM-BR-054.
- **USPM-REQ-F-047** (formatting): The system shall confirm a successful addition with 'User <User ID> has been added ...' and clear the form for the next user. *As built today:* When the new user record is written, the system shall clear all fields, put the cursor on First Name and show in green 'User <User ID> has been added ...'. Rules: USPM-BR-055.
- **USPM-REQ-F-048** (business rule): The system shall refuse a User ID that already exists ('User ID already exist...'), keeping what was entered, and shall report any other failure as 'Unable to Add User...'. In both cases no user is added. *As built today:* If a user with the same User ID already exists, then the system shall write nothing, show 'User ID already exist...' and place the cursor on User ID, keeping the entered values. Rules: USPM-BR-056.
- **USPM-REQ-F-049** (error handling): The system shall refuse a User ID that already exists ('User ID already exist...'), keeping what was entered, and shall report any other failure as 'Unable to Add User...'. In both cases no user is added. *As built today:* If the write of the new user record fails for any other reason, then the system shall show 'Unable to Add User...' with the cursor on First Name and add no user. Rules: USPM-BR-057.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-045 | User admin screens need an active session; no role check in the program | business rule | WHEN the Add User (CU01) or View User (CU03) transaction starts without session data, THE user administration screens SHALL transfer control to the sign-on program (COSGN00C) instead of showing the screen. | medium | app/cbl/COUSR01C.cbl:78-88, app/cbl/COUSR01C.cbl:165-178, app/cbl/COUSR03C.cbl:90-92, app/cbl/COSGN00C.cbl:227-234 |
| USPM-BR-046 | User admin screens need an active session; no role check in the program | business rule | WHEN session data is present, THE Add User program SHALL show its screen without checking the session's user type; only administrators reach it, because the sign-on sends only admin users to the admin menu that offers it. | medium | app/cbl/COUSR01C.cbl:78-88, app/cbl/COUSR01C.cbl:165-178, app/cbl/COUSR03C.cbl:90-92, app/cbl/COSGN00C.cbl:227-234 |
| USPM-BR-047 | Require first name | business rule | WHEN an administrator presses Enter on the Add User screen, THE Add User function SHALL check the fields in the order First Name, Last Name, User ID, Password, User Type, report only the first one that is blank, place the cursor on that field and add no user. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-048 | Require first name | business rule | WHEN the First Name is blank, THE Add User function SHALL show 'First Name can NOT be empty...' with the cursor on First Name and add no user. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-049 | Require last name | business rule | WHEN the First Name is entered and the Last Name is blank, THE Add User function SHALL show 'Last Name can NOT be empty...' with the cursor on Last Name and add no user. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-050 | Require user ID | business rule | WHEN both names are entered and the User ID is blank, THE Add User function SHALL show 'User ID can NOT be empty...' with the cursor on User ID and add no user. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-051 | Require password | business rule | WHEN both names and the User ID are entered and the Password is blank, THE Add User function SHALL show 'Password can NOT be empty...' with the cursor on Password and add no user. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-052 | Require user type | business rule | WHEN all other fields are entered and the User Type is blank, THE Add User function SHALL show 'User Type can NOT be empty...' with the cursor on User Type and add no user; any non-blank one-character value is accepted. | high | app/cbl/COUSR01C.cbl:115-160, app/bms/COUSR01.bms:141-150 |
| USPM-BR-053 | Store the new user record | business rule | WHEN all five fields are entered, THE Add User function SHALL write a new user security record (file USRSEC) keyed by the User ID, holding the first name, last name, password and user type as entered. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cbl/COUSR01C.cbl:39 |
| USPM-BR-054 | Store the new user record | business rule | THE Add User function SHALL store the password exactly as typed, without encryption or hashing. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cbl/COUSR01C.cbl:39 |
| USPM-BR-055 | Confirm successful user addition | formatting | WHEN the new user record is written, THE Add User function SHALL clear all fields, put the cursor on First Name and show in green 'User <User ID> has been added ...'. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cbl/COUSR01C.cbl:39 |
| USPM-BR-056 | Reject duplicate user ID | business rule | WHEN a user with the same User ID already exists, THE Add User function SHALL write nothing, show 'User ID already exist...' and place the cursor on User ID, keeping the entered values. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cbl/COUSR01C.cbl:39 |
| USPM-BR-057 | Store the new user record | error handling | WHEN the write fails for any other reason, THE Add User function SHALL show 'Unable to Add User...' with the cursor on First Name and add no user. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cbl/COUSR01C.cbl:39 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-208: Is restricting the user administration screens (list, add, update routing, delete) to the Admin menu enough access control, or must each of these screens itself check that the person is an administrator (user type 'A')? Is admin-only access enforced anywhere else today, such as transaction security? (Information security officer) On USPM-BR-046.
- SME-211: The message confirming a new user was added is shown in green today. Must the new system show success messages in a distinct style, or is that a design choice? (UX / product owner) On USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-055, USPM-BR-056, USPM-BR-057.
- SME-212: When adding a user, the system currently reports only the first missing required field. Should the new system keep that, or list all missing required fields at once? (Product owner) On USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-055, USPM-BR-056, USPM-BR-057.
- SME-213: Should the new system enforce length or format limits on user ID, password, first and last name, and user type, and which user type values are allowed? (Security team) On USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-055, USPM-BR-056, USPM-BR-057.
- DEF-050: Is this intended? User Type is only checked for blank; the screen says '(A=Admin, U=User)' but any other character is accepted and stored, so a user can be created with a type that is neither admin nor regular. (Subject-matter expert) On USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052.

### Decision table gaps

None.
