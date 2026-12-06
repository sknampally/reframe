# Feature specification: Choose a user to update or delete

**Feature:** USPM-C03 · User Security Profile Management · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C03)

As an administrator, I want to mark a user on the list with U or D, so that I go straight to updating or deleting that user.

Lets an administrator pick a user from the list for update ('U') or deletion ('D') and go straight to that screen with the user loaded. Only the first marked row counts. The capability must never start an update or delete for a row that has no user, or on an invalid code.

**Acceptance scenarios:**

1. **Given** Selection codes in rows 1-10: all blank; Key pressed: Enter, **when** the User List processes these inputs, **then** No user screen is opened; the list is rebuilt from the search field. (USPM-C03-AC-01)
2. **Given** Row 9 selection: 'U'; Row 9 user ID: blank (empty row), **when** the User List processes these inputs, **then** Nothing is opened; the list is redisplayed from page 1 with no message. (USPM-C03-AC-02)
3. **Given** On the user list, row 3 (USER0001) is marked 'U' and row 5 (USER0003) is marked 'D', **when** the administrator submits the list, **then** the Update User screen opens for USER0001, and USER0003 is neither updated nor deleted (USPM-C03-AC-03)
4. **Given** On the user list, the row for USER0002 is marked 'u', **when** the administrator submits the list, **then** the list is left and the Update User screen opens fresh with USER0002 (USPM-C03-AC-04)
5. **Given** On the user list, the row for USER0002 is marked 'd', **when** the administrator submits the list, **then** the list is left and the Delete User screen opens fresh with USER0002 (USPM-C03-AC-05)
6. **Given** On page 2 of the user list, the row for USER0006 is marked 'X', **when** the administrator submits the list, **then** 'Invalid selection. Valid values are U and D' is shown, focus is in the search User ID field, and the list is shown from page 1 (USPM-C03-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C03-N-01**: The system shall let the administrator mark one user on the list with 'U' or 'D' (either case) and open the Update User or Delete User screen for that user. Only the topmost marked row counts. (restates USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036)
- **USPM-C03-N-02**: The system shall reject any other code with 'Invalid selection. Valid values are U and D' and show the list again from page 1. (restates USPM-REQ-F-037)
- **USPM-C03-N-03**: The system shall start no update or delete when no user with a User ID is marked, and shall just show the list again from page 1 (from the searched User ID if one was entered), with no message. (restates USPM-REQ-F-038)

## Requirements

### Functional requirements

- **USPM-REQ-F-034** (business rule): The system shall let the administrator mark one user on the list with 'U' or 'D' (either case) and open the Update User or Delete User screen for that user. Only the topmost marked row counts. *As built today:* When the operator presses Enter on the user list, the system shall take the selection code and user ID from the topmost of the 10 rows whose selection field is filled in, and ignore any selections typed in rows below it. Rules: USPM-BR-039.
- **USPM-REQ-F-035** (business rule): The system shall let the administrator mark one user on the list with 'U' or 'D' (either case) and open the Update User or Delete User screen for that user. Only the topmost marked row counts. *As built today:* When the chosen row's selection code is 'U' or 'u' and the row has a user ID, the system shall pass that user ID to the Update User screen, starting it fresh, and leave the list. Rules: USPM-BR-040.
- **USPM-REQ-F-036** (business rule): The system shall let the administrator mark one user on the list with 'U' or 'D' (either case) and open the Update User or Delete User screen for that user. Only the topmost marked row counts. *As built today:* When the chosen row's selection code is 'D' or 'd' and the row has a user ID, the system shall pass that user ID to the Delete User screen, starting it fresh, and leave the list. Rules: USPM-BR-041.
- **USPM-REQ-F-037** (business rule): The system shall reject any other code with 'Invalid selection. Valid values are U and D' and show the list again from page 1. *As built today:* If the chosen row's selection code is anything other than 'U', 'u', 'D' or 'd', then the system shall show the message 'Invalid selection. Valid values are U and D', put the cursor on the search user ID field and show the list again from page 1. Rules: USPM-BR-042.
- **USPM-REQ-F-038** (formatting): The system shall start no update or delete when no user with a User ID is marked, and shall just show the list again from page 1 (from the searched User ID if one was entered), with no message. *As built today:* When the operator presses Enter with no selection code in any of rows 1 to 10, or the chosen row has no user ID, the system shall clear any pending selection action and selected user so that no update or delete is started, and show the list again from page 1, starting at the search user ID if one was entered, without any message. Rules: USPM-BR-043, USPM-BR-044.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-039 | Capture selection from user row 1 | business rule | WHEN the operator presses Enter on the user list, THE User List SHALL take the selection code and user ID from the topmost of the 10 rows whose selection field is filled in, and ignore any selections typed in rows below it. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-216, app/cbl/COUSR00C.cbl:218-232, app/cbl/COUSR00C.cbl:66-75 |
| USPM-BR-040 | Transfer selected user for update or delete | business rule | WHEN the chosen row's selection code is 'U' or 'u' and the row has a user ID, THE User List SHALL pass that user ID to the Update User screen (COUSR02C), starting it fresh, and leave the list. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-216, app/cbl/COUSR00C.cbl:218-232, app/cbl/COUSR00C.cbl:66-75 |
| USPM-BR-041 | Transfer selected user for update or delete | business rule | WHEN the chosen row's selection code is 'D' or 'd' and the row has a user ID, THE User List SHALL pass that user ID to the Delete User screen (COUSR03C), starting it fresh, and leave the list. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-216, app/cbl/COUSR00C.cbl:218-232, app/cbl/COUSR00C.cbl:66-75 |
| USPM-BR-042 | Reject invalid selection action code | business rule | WHEN the chosen row's selection code is anything other than 'U', 'u', 'D' or 'd', THE User List SHALL show the message 'Invalid selection. Valid values are U and D', put the cursor on the search user ID field and show the list again from page 1. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-216, app/cbl/COUSR00C.cbl:218-232, app/cbl/COUSR00C.cbl:66-75 |
| USPM-BR-043 | Clear selection when no row marked | design note | WHEN the operator presses Enter with no selection code in any of rows 1 to 10, THE User List SHALL clear any pending selection action and selected user, so that no update or delete is started. | medium | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-216 |
| USPM-BR-044 | Row action selection routes to Update or Delete User | formatting | WHEN no row has a selection code, or the chosen row has no user ID, THE User List SHALL show the list again from page 1, starting at the search user ID if one was entered, without any message. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-216, app/cbl/COUSR00C.cbl:218-232, app/cbl/COUSR00C.cbl:66-75 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-205: On the user list screen, what should pressing PF3 do? (Business analyst) On USPM-BR-041, USPM-BR-042.
- SME-206: What should the user list screen do when it is opened directly, without being called from another screen? (Business analyst) On USPM-BR-041, USPM-BR-042.
- SME-207: When an administrator picks a user from the list with 'U' (update) or 'D' (delete), which screen should each action open? (Business analyst) On USPM-BR-041, USPM-BR-042.
- SME-210: Is the rule "selecting a row in the user list sends the user to the Update or Delete User screen" critical to the system's core purpose, or a rule that would be costly to get wrong (top priority)? (User administration business owner) On USPM-BR-044.
- DEF-049: Is this intended? Selections typed on more than one row are silently ignored except the topmost, and a selection typed on an empty row (no user ID) is silently ignored with no message, so the operator gets no feedback in either case. (Subject-matter expert) On USPM-BR-039, USPM-BR-041, USPM-BR-042, USPM-BR-044.

### Decision table gaps

- Row selection on Enter: Both R31 (invalid code message) and R32 (no user ID, no message) could apply; which one wins is not stated.
