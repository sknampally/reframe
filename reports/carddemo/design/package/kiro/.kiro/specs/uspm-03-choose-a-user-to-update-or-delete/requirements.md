# Requirements: Choose a user to update or delete (USPM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Lets an administrator pick a user from the list for update ('U') or deletion ('D') and go straight to that screen with the user loaded. Only the first marked row counts. The capability must never start an update or delete for a row that has no user, or on an invalid code.

**User story:** As an administrator, I want to mark a user on the list with U or D, so that I go straight to updating or deleting that user.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C03-N-01**: The system shall let the administrator mark one user on the list with 'U' or 'D' (either case) and open the Update User or Delete User screen for that user. Only the topmost marked row counts. (restates USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036)
- **USPM-C03-N-02**: The system shall reject any other code with 'Invalid selection. Valid values are U and D' and show the list again from page 1. (restates USPM-REQ-F-037)
- **USPM-C03-N-03**: The system shall start no update or delete when no user with a User ID is marked, and shall just show the list again from page 1 (from the searched User ID if one was entered), with no message. (restates USPM-REQ-F-038)

## Requirements

### Requirement 1: USPM-REQ-F-034 (business rule)

**Business need (USPM-C03-N-01):** The system shall let the administrator mark one user on the list with 'U' or 'D' (either case) and open the Update User or Delete User screen for that user. Only the topmost marked row counts.

**As built today:** When the operator presses Enter on the user list, the system shall take the selection code and user ID from the topmost of the 10 rows whose selection field is filled in, and ignore any selections typed in rows below it.

#### Acceptance criteria

1. When the operator presses Enter on the user list, the system shall take the selection code and user ID from the topmost of the 10 rows whose selection field is filled in, and ignore any selections typed in rows below it. (rules USPM-BR-039)
2. GIVEN On the user list, row 3 (USER0001) is marked 'U' and row 5 (USER0003) is marked 'D' WHEN the administrator submits the list THEN the Update User screen opens for USER0001, and USER0003 is neither updated nor deleted (USPM-C03-AC-03; USPM-BR-039)

### Requirement 2: USPM-REQ-F-035 (business rule)

**Business need (USPM-C03-N-01):** The system shall let the administrator mark one user on the list with 'U' or 'D' (either case) and open the Update User or Delete User screen for that user. Only the topmost marked row counts.

**As built today:** When the chosen row's selection code is 'U' or 'u' and the row has a user ID, the system shall pass that user ID to the Update User screen, starting it fresh, and leave the list.

#### Acceptance criteria

1. When the chosen row's selection code is 'U' or 'u' and the row has a user ID, the system shall pass that user ID to the Update User screen, starting it fresh, and leave the list. (rules USPM-BR-040)
2. GIVEN On the user list, the row for USER0002 is marked 'u' WHEN the administrator submits the list THEN the list is left and the Update User screen opens fresh with USER0002 (USPM-C03-AC-04; USPM-BR-040)

### Requirement 3: USPM-REQ-F-036 (business rule)

**Business need (USPM-C03-N-01):** The system shall let the administrator mark one user on the list with 'U' or 'D' (either case) and open the Update User or Delete User screen for that user. Only the topmost marked row counts.

**As built today:** When the chosen row's selection code is 'D' or 'd' and the row has a user ID, the system shall pass that user ID to the Delete User screen, starting it fresh, and leave the list.

#### Acceptance criteria

1. When the chosen row's selection code is 'D' or 'd' and the row has a user ID, the system shall pass that user ID to the Delete User screen, starting it fresh, and leave the list. (rules USPM-BR-041)
2. GIVEN On the user list, the row for USER0002 is marked 'd' WHEN the administrator submits the list THEN the list is left and the Delete User screen opens fresh with USER0002 (USPM-C03-AC-05; USPM-BR-041)

### Requirement 4: USPM-REQ-F-037 (business rule)

**Business need (USPM-C03-N-02):** The system shall reject any other code with 'Invalid selection. Valid values are U and D' and show the list again from page 1.

**As built today:** If the chosen row's selection code is anything other than 'U', 'u', 'D' or 'd', then the system shall show the message 'Invalid selection. Valid values are U and D', put the cursor on the search user ID field and show the list again from page 1.

#### Acceptance criteria

1. If the chosen row's selection code is anything other than 'U', 'u', 'D' or 'd', then the system shall show the message 'Invalid selection. Valid values are U and D', put the cursor on the search user ID field and show the list again from page 1. (rules USPM-BR-042)
2. GIVEN On page 2 of the user list, the row for USER0006 is marked 'X' WHEN the administrator submits the list THEN 'Invalid selection. Valid values are U and D' is shown, focus is in the search User ID field, and the list is shown from page 1 (USPM-C03-AC-06; USPM-BR-042)

### Requirement 5: USPM-REQ-F-038 (formatting)

**Business need (USPM-C03-N-03):** The system shall start no update or delete when no user with a User ID is marked, and shall just show the list again from page 1 (from the searched User ID if one was entered), with no message.

**As built today:** When the operator presses Enter with no selection code in any of rows 1 to 10, or the chosen row has no user ID, the system shall clear any pending selection action and selected user so that no update or delete is started, and show the list again from page 1, starting at the search user ID if one was entered, without any message.

#### Acceptance criteria

1. When the operator presses Enter with no selection code in any of rows 1 to 10, or the chosen row has no user ID, the system shall clear any pending selection action and selected user so that no update or delete is started, and show the list again from page 1, starting at the search user ID if one was entered, without any message. (rules USPM-BR-043, USPM-BR-044)
2. GIVEN Selection codes in rows 1-10: all blank; Key pressed: Enter WHEN the User List processes these inputs THEN No user screen is opened; the list is rebuilt from the search field. (USPM-C03-AC-01; USPM-BR-043) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Row 9 selection: 'U'; Row 9 user ID: blank (empty row) WHEN the User List processes these inputs THEN Nothing is opened; the list is redisplayed from page 1 with no message. (USPM-C03-AC-02; USPM-BR-044)
