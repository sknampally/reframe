# Requirements: Cancel pending work and restart (TTRDM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

On the maintenance screen, an administrator can cancel a pending change, add or delete, and starts afresh after finished work. It must never save or delete anything the administrator cancelled. After a cancel it must show what is really stored.

**User story:** As a transaction type maintainer, I want to cancel a pending change, add or delete with F12 and start over after finished work, so that nothing is saved or deleted that I did not intend.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C12-N-01**: The system shall discard a pending update of an existing transaction type when the administrator cancels it, showing 'Update was cancelled' and the type as stored, with the description open for editing again. (restates TTRDM-REQ-F-126, TTRDM-REQ-F-129, TTRDM-REQ-F-131)
- **TTRDM-C12-N-02**: The system shall discard a pending new transaction type when the administrator cancels it, showing 'Update was cancelled' and an empty search prompting 'Enter transaction type to be maintained'. (restates TTRDM-REQ-F-127, TTRDM-REQ-F-131)
- **TTRDM-C12-N-03**: The system shall not delete a transaction type when the administrator cancels at the delete confirmation, showing 'Delete was cancelled'. (restates TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-131)
- **TTRDM-C12-N-04**: The system shall return to an empty search prompting 'Enter transaction type to be maintained', discarding anything typed, when the administrator cancels while viewing a type, after a code was not found, or while entering a new type, and on the next action after a save, failed save, delete, failed delete or cancelled add. (restates TTRDM-REQ-F-130, TTRDM-REQ-F-131, TTRDM-REQ-F-132)

## Requirements

### Requirement 1: TTRDM-REQ-F-126 (business rule)

**Business need (TTRDM-C12-N-01):** The system shall discard a pending update of an existing transaction type when the administrator cancels it, showing 'Update was cancelled' and the type as stored, with the description open for editing again.

**As built today:** When the user presses F12 while validated changes to an existing transaction type are waiting for F5 confirmation (state 'N'), the system shall discard the changes, show 'Update was cancelled', redisplay the stored code and description, and leave the description open for editing.

#### Acceptance criteria

1. When the user presses F12 while validated changes to an existing transaction type are waiting for F5 confirmation (state 'N'), the system shall discard the changes, show 'Update was cancelled', redisplay the stored code and description, and leave the description open for editing. (rules TTRDM-BR-140, TTRDM-BR-141)
2. GIVEN Type 01 is stored as 'Purchase' and a validated change to 'Retail Purchase' is waiting for the save to be confirmed WHEN the administrator selects Cancel THEN the change is discarded, 'Update was cancelled' is shown, code 01 and description 'Purchase' are shown, and the description is open for editing (TTRDM-C12-AC-03; TTRDM-BR-140)

### Requirement 2: TTRDM-REQ-F-127 (business rule)

**Business need (TTRDM-C12-N-02):** The system shall discard a pending new transaction type when the administrator cancels it, showing 'Update was cancelled' and an empty search prompting 'Enter transaction type to be maintained'.

**As built today:** When the user presses F12 while a new transaction type (one not found in the table) is waiting for F5 confirmation, the system shall show 'Update was cancelled', clear the fields and prompt 'Enter transaction type to be maintained' with the code open for entry.

#### Acceptance criteria

1. When the user presses F12 while a new transaction type (one not found in the table) is waiting for F5 confirmation, the system shall show 'Update was cancelled', clear the fields and prompt 'Enter transaction type to be maintained' with the code open for entry. (rules TTRDM-BR-142)
2. GIVEN Type 09 was not found and a new entry for 09 'Cash Advance' is waiting for the save to be confirmed WHEN the administrator selects Cancel THEN nothing is saved, 'Update was cancelled' is shown, the fields are cleared, and 'Enter transaction type to be maintained' is shown with the code open for entry (TTRDM-C12-AC-04; TTRDM-BR-142)

### Requirement 3: TTRDM-REQ-F-128 (legacy interaction)

**Business need (TTRDM-C12-N-03):** The system shall not delete a transaction type when the administrator cancels at the delete confirmation, showing 'Delete was cancelled'.

**As built today:** When the user presses F12 at the delete confirmation (state '9'), the system shall not delete the record, show 'Delete was cancelled', and return to an empty search screen prompting 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When the user presses F12 at the delete confirmation (state '9'), the system shall not delete the record, show 'Delete was cancelled', and return to an empty search screen prompting 'Enter transaction type to be maintained'. (rules TTRDM-BR-143)
2. GIVEN Type 01 is shown and the delete confirmation is showing WHEN the administrator selects Cancel THEN type 01 is not deleted, 'Delete was cancelled' is shown, and the empty search screen prompts 'Enter transaction type to be maintained' (TTRDM-C12-AC-05; TTRDM-BR-143)

### Requirement 4: TTRDM-REQ-F-129 (business rule)

**Business need (TTRDM-C12-N-01, TTRDM-C12-N-03):** The system shall discard a pending update of an existing transaction type when the administrator cancels it, showing 'Update was cancelled' and the type as stored, with the description open for editing again. The system shall not delete a transaction type when the administrator cancels at the delete confirmation, showing 'Delete was cancelled'.

**As built today:** When the user presses F12 while a validated change awaits saving (state 'N') or a delete awaits confirmation, the system shall discard the pending action, re-read the transaction type and show it as held in the table (state 'S').

#### Acceptance criteria

1. When the user presses F12 while a validated change awaits saving (state 'N') or a delete awaits confirmation, the system shall discard the pending action, re-read the transaction type and show it as held in the table (state 'S'). (rules TTRDM-BR-141)
2. GIVEN Type 01 is stored as 'Purchase' and a validated change to 'Retail Purchase' is waiting to be saved WHEN the administrator selects Cancel THEN the pending change is discarded, type 01 is read again, and it is shown as 'Purchase' as held in the table (TTRDM-C12-AC-06; TTRDM-BR-141)

### Requirement 5: TTRDM-REQ-F-130 (legacy interaction)

**Business need (TTRDM-C12-N-04):** The system shall return to an empty search prompting 'Enter transaction type to be maintained', discarding anything typed, when the administrator cancels while viewing a type, after a code was not found, or while entering a new type, and on the next action after a save, failed save, delete, failed delete or cancelled add.

**As built today:** When the user presses F12 while a record is shown (state 'S'), after a code was not found (state 'X'), or while entering a new transaction type (state 'R'), the system shall discard anything typed and return to an empty search screen prompting 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When the user presses F12 while a record is shown (state 'S'), after a code was not found (state 'X'), or while entering a new transaction type (state 'R'), the system shall discard anything typed and return to an empty search screen prompting 'Enter transaction type to be maintained'. (rules TTRDM-BR-144)
2. GIVEN Type 01 is shown and the administrator has typed 'Retail' into the description WHEN the administrator selects Cancel THEN the typed text is discarded and the empty search screen prompts 'Enter transaction type to be maintained' (TTRDM-C12-AC-07; TTRDM-BR-144)

### Requirement 6: TTRDM-REQ-F-131 (business rule)

**Business need (TTRDM-C12-N-01, TTRDM-C12-N-02, TTRDM-C12-N-03, TTRDM-C12-N-04):** The system shall discard a pending update of an existing transaction type when the administrator cancels it, showing 'Update was cancelled' and the type as stored, with the description open for editing again. The system shall discard a pending new transaction type when the administrator cancels it, showing 'Update was cancelled' and an empty search prompting 'Enter transaction type to be maintained'. The system shall not delete a transaction type when the administrator cancels at the delete confirmation, showing 'Delete was cancelled'. The system shall return to an empty search prompting 'Enter transaction type to be maintained', discarding anything typed, when the administrator cancels while viewing a type, after a code was not found, or while entering a new type, and on the next action after a save, failed save, delete, failed delete or cancelled add.

**As built today:** When F12 is pressed and the entered code is not marked valid, the system shall cancel a pending delete with 'Delete was cancelled' and return to the search step, cancel a pending save with 'Update was cancelled' (state 'B'), and otherwise return to the search step.

#### Acceptance criteria

1. When F12 is pressed and the entered code is not marked valid, the system shall cancel a pending delete with 'Delete was cancelled' and return to the search step, cancel a pending save with 'Update was cancelled' (state 'B'), and otherwise return to the search step. (rules TTRDM-BR-145)
2. GIVEN State: N (changes validated); Code validity flag: not valid; Key pressed: F12 WHEN the Transaction Type Maintenance screen processes these inputs THEN Message 'Update was cancelled', state 'B'. (TTRDM-C12-AC-01; TTRDM-BR-145) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN State: delete awaiting confirmation; Code validity flag: not valid; Key pressed: F12 WHEN the Transaction Type Maintenance screen processes these inputs THEN Message 'Delete was cancelled'; screen returns to asking for a transaction type. (TTRDM-C12-AC-02; TTRDM-BR-145) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: TTRDM-REQ-F-132 (legacy interaction)

**Business need (TTRDM-C12-N-04):** The system shall return to an empty search prompting 'Enter transaction type to be maintained', discarding anything typed, when the administrator cancels while viewing a type, after a code was not found, or while entering a new type, and on the next action after a save, failed save, delete, failed delete or cancelled add.

**As built today:** When the previous step ended with an update saved ('C'), an update that failed ('L' or 'F'), a delete done ('7') or failed ('6'), or a cancelled new entry with no stored record ('B'), the system shall treat the next key other than F3 as a fresh start and show the empty search screen.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.
