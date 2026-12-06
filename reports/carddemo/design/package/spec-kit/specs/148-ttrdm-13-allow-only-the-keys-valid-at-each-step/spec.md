# Feature specification: Allow only the keys valid at each step

**Feature:** TTRDM-C13 · Transaction Type Reference Data Maintenance · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C13)

As a transaction type maintainer, I want the screen to accept only the keys that make sense at the current step, so that I cannot trigger a save, delete or cancel by mistake.

The transaction type maintenance screens offer each maintainer only the actions that make sense at the current step: Exit, Process, Delete, Save and Cancel. This keeps a maintainer from saving, deleting or cancelling by mistake. The screens must never act on an action that is not valid at the current step.

**Acceptance scenarios:**

1. **Given** Step: 'Press F05 to add. F12 to cancel'; Key pressed: F4, **when** the Transaction Type Maintenance processes these inputs, **then** Message 'Invalid key pressed'. (TTRDM-C13-AC-01)
2. **Given** Step: 'Changes validated.Press F5 to save'; Key pressed: F5, **when** the Transaction Type Maintenance processes these inputs, **then** Accepted: the change is saved. (TTRDM-C13-AC-02)
3. **Given** Step: empty search screen; Key pressed: F12, **when** the Transaction Type Maintenance processes these inputs, **then** Message 'Invalid key pressed'. (TTRDM-C13-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C13-N-01**: The system shall let the maintainer exit at any step and process at any step except the delete confirmation. Delete shall be offered only while a transaction type is shown or at the delete confirmation. Save shall be offered only when validated changes await confirmation, when the searched code was not found, or during a delete. Cancel shall be offered only when changes await confirmation, a transaction type is shown, the code was not found, at the delete confirmation, or while a new transaction type is being entered. (restates TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135)
- **TTRDM-C13-N-02**: The system shall refuse any action that is not valid at the current step with the message 'Invalid key pressed' and leave the current step as it was, without acting on anything typed. Right after an update or delete has completed or failed, the system shall instead return the maintainer to the search step. (restates TTRDM-REQ-F-136)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-133** (business rule): The system shall let the maintainer exit at any step and process at any step except the delete confirmation. Delete shall be offered only while a transaction type is shown or at the delete confirmation. Save shall be offered only when validated changes await confirmation, when the searched code was not found, or during a delete. Cancel shall be offered only when changes await confirmation, a transaction type is shown, the code was not found, at the delete confirmation, or while a new transaction type is being entered. *As built today:* The system shall accept F3 at any step, Enter at any step except the delete confirmation, and F4 only when a record is shown or at the delete confirmation. Rules: TTRDM-BR-147.
- **TTRDM-REQ-F-134** (business rule): The system shall let the maintainer exit at any step and process at any step except the delete confirmation. Delete shall be offered only while a transaction type is shown or at the delete confirmation. Save shall be offered only when validated changes await confirmation, when the searched code was not found, or during a delete. Cancel shall be offered only when changes await confirmation, a transaction type is shown, the code was not found, at the delete confirmation, or while a new transaction type is being entered. *As built today:* The system shall accept F5 only when validated changes await confirmation (state 'N'), when the searched code was not found (state 'X'), or during a delete (states '6' to '9'). Rules: TTRDM-BR-148.
- **TTRDM-REQ-F-135** (business rule): The system shall let the maintainer exit at any step and process at any step except the delete confirmation. Delete shall be offered only while a transaction type is shown or at the delete confirmation. Save shall be offered only when validated changes await confirmation, when the searched code was not found, or during a delete. Cancel shall be offered only when changes await confirmation, a transaction type is shown, the code was not found, at the delete confirmation, or while a new transaction type is being entered. *As built today:* The system shall accept F12 only when changes await confirmation (state 'N'), a record is shown (state 'S'), the code was not found (state 'X'), at the delete confirmation (state '9'), or while entering a new transaction type (state 'R'). Rules: TTRDM-BR-149.
- **TTRDM-REQ-F-136** (legacy interaction): The system shall refuse any action that is not valid at the current step with the message 'Invalid key pressed' and leave the current step as it was, without acting on anything typed. Right after an update or delete has completed or failed, the system shall instead return the maintainer to the search step. *As built today:* If the user presses a key that is not allowed at the current step and no other message is already set, then the system shall show 'Invalid key pressed' and redisplay the current step without processing anything typed, except right after a completed or failed update or delete, where it restarts at the search screen. Rules: TTRDM-BR-150.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-147 | Flag keys invalid for current state | business rule | THE Transaction Type Maintenance SHALL accept F3 at any step, Enter at any step except the delete confirmation, and F4 only when a record is shown or at the delete confirmation. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:193-194, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:307-313, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-419 |
| TTRDM-BR-148 | Flag keys invalid for current state | business rule | THE Transaction Type Maintenance SHALL accept F5 only when validated changes await confirmation (state 'N'), when the searched code was not found (state 'X'), or during a delete (states '6' to '9'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:193-194, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:307-313, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-419 |
| TTRDM-BR-149 | Flag keys invalid for current state | business rule | THE Transaction Type Maintenance SHALL accept F12 only when changes await confirmation (state 'N'), a record is shown (state 'S'), the code was not found (state 'X'), at the delete confirmation (state '9'), or while entering a new transaction type (state 'R'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:193-194, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:307-313, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-419 |
| TTRDM-BR-150 | Redisplay screen for invalid key | legacy interaction | WHEN the user presses a key that is not allowed at the current step and no other message is already set, THE Transaction Type Maintenance SHALL show 'Invalid key pressed' and redisplay the current step without processing anything typed, except right after a completed or failed update or delete, where it restarts at the search screen. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:193-194, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:307-313, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-419 |

### Key entities

- CSMSG02Y (file record)
- TRANSACTION_TYPE (table)
- TRANSACTION_TYPE_CATEGORY (table)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-195: When a transaction type is edited and the description is missing or contains characters other than letters and numbers, what message should the operator see? (Business analyst) On TTRDM-BR-150.
- SME-196: On the transaction type maintenance screen, two change outcomes ('L' and 'F') are both labelled only as "changes failed". What different business situations do they represent, and should the new system tell them apart? (Business analyst) On TTRDM-BR-150.
- DEF-088: Is this intended? F5 is accepted at the delete confirmation (and other delete states) although the screen does not offer F5 there and no F5 action exists for that step, so it falls into ordinary input processing; the comment says the key check should mirror the key display, which offers F5 only for 'N' and 'X'. (Subject-matter expert) On TTRDM-BR-150.

### Decision table gaps

- Keys accepted by step: R29 accepts F5 during a delete (states '6' to '9') but no rule says what F5 does there; R20 treats any key after '6' or '7' as a fresh start.
- Keys accepted by step: No rule says which keys other than F3 and Enter are accepted in state 'E'.
