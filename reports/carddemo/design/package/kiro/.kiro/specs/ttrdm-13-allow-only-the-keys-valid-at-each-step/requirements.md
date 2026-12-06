# Requirements: Allow only the keys valid at each step (TTRDM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

The transaction type maintenance screens offer each maintainer only the actions that make sense at the current step: Exit, Process, Delete, Save and Cancel. This keeps a maintainer from saving, deleting or cancelling by mistake. The screens must never act on an action that is not valid at the current step.

**User story:** As a transaction type maintainer, I want the screen to accept only the keys that make sense at the current step, so that I cannot trigger a save, delete or cancel by mistake.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C13-N-01**: The system shall let the maintainer exit at any step and process at any step except the delete confirmation. Delete shall be offered only while a transaction type is shown or at the delete confirmation. Save shall be offered only when validated changes await confirmation, when the searched code was not found, or during a delete. Cancel shall be offered only when changes await confirmation, a transaction type is shown, the code was not found, at the delete confirmation, or while a new transaction type is being entered. (restates TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135)
- **TTRDM-C13-N-02**: The system shall refuse any action that is not valid at the current step with the message 'Invalid key pressed' and leave the current step as it was, without acting on anything typed. Right after an update or delete has completed or failed, the system shall instead return the maintainer to the search step. (restates TTRDM-REQ-F-136)

## Requirements

### Requirement 1: TTRDM-REQ-F-133 (business rule)

**Business need (TTRDM-C13-N-01):** The system shall let the maintainer exit at any step and process at any step except the delete confirmation. Delete shall be offered only while a transaction type is shown or at the delete confirmation. Save shall be offered only when validated changes await confirmation, when the searched code was not found, or during a delete. Cancel shall be offered only when changes await confirmation, a transaction type is shown, the code was not found, at the delete confirmation, or while a new transaction type is being entered.

**As built today:** The system shall accept F3 at any step, Enter at any step except the delete confirmation, and F4 only when a record is shown or at the delete confirmation.

#### Acceptance criteria

1. The system shall accept F3 at any step, Enter at any step except the delete confirmation, and F4 only when a record is shown or at the delete confirmation. (rules TTRDM-BR-147)
2. GIVEN Step: 'Press F05 to add. F12 to cancel'; Key pressed: F4 WHEN the Transaction Type Maintenance processes these inputs THEN Message 'Invalid key pressed'. (TTRDM-C13-AC-01; TTRDM-BR-147) *Legacy interaction: F3, Enter, F4. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TTRDM-REQ-F-134 (business rule)

**Business need (TTRDM-C13-N-01):** The system shall let the maintainer exit at any step and process at any step except the delete confirmation. Delete shall be offered only while a transaction type is shown or at the delete confirmation. Save shall be offered only when validated changes await confirmation, when the searched code was not found, or during a delete. Cancel shall be offered only when changes await confirmation, a transaction type is shown, the code was not found, at the delete confirmation, or while a new transaction type is being entered.

**As built today:** The system shall accept F5 only when validated changes await confirmation (state 'N'), when the searched code was not found (state 'X'), or during a delete (states '6' to '9').

#### Acceptance criteria

1. The system shall accept F5 only when validated changes await confirmation (state 'N'), when the searched code was not found (state 'X'), or during a delete (states '6' to '9'). (rules TTRDM-BR-148)
2. GIVEN Step: 'Changes validated.Press F5 to save'; Key pressed: F5 WHEN the Transaction Type Maintenance processes these inputs THEN Accepted: the change is saved. (TTRDM-C13-AC-02; TTRDM-BR-148) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-135 (business rule)

**Business need (TTRDM-C13-N-01):** The system shall let the maintainer exit at any step and process at any step except the delete confirmation. Delete shall be offered only while a transaction type is shown or at the delete confirmation. Save shall be offered only when validated changes await confirmation, when the searched code was not found, or during a delete. Cancel shall be offered only when changes await confirmation, a transaction type is shown, the code was not found, at the delete confirmation, or while a new transaction type is being entered.

**As built today:** The system shall accept F12 only when changes await confirmation (state 'N'), a record is shown (state 'S'), the code was not found (state 'X'), at the delete confirmation (state '9'), or while entering a new transaction type (state 'R').

#### Acceptance criteria

1. The system shall accept F12 only when changes await confirmation (state 'N'), a record is shown (state 'S'), the code was not found (state 'X'), at the delete confirmation (state '9'), or while entering a new transaction type (state 'R'). (rules TTRDM-BR-149)
2. GIVEN Step: empty search screen; Key pressed: F12 WHEN the Transaction Type Maintenance processes these inputs THEN Message 'Invalid key pressed'. (TTRDM-C13-AC-03; TTRDM-BR-149) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TTRDM-REQ-F-136 (legacy interaction)

**Business need (TTRDM-C13-N-02):** The system shall refuse any action that is not valid at the current step with the message 'Invalid key pressed' and leave the current step as it was, without acting on anything typed. Right after an update or delete has completed or failed, the system shall instead return the maintainer to the search step.

**As built today:** If the user presses a key that is not allowed at the current step and no other message is already set, then the system shall show 'Invalid key pressed' and redisplay the current step without processing anything typed, except right after a completed or failed update or delete, where it restarts at the search screen.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.
