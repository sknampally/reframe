# Requirements: Delete a transaction type (TTRDM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

An administrator deletes the transaction type shown on the maintenance screen, confirming the delete before it happens. It must never delete without that confirmation, never delete a type other records still depend on, and never report a failed delete as done.

**User story:** As a transaction type maintainer, I want to delete a transaction type after confirming with F4, so that obsolete type codes are removed from the reference table.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C11-N-01**: The system shall delete the shown transaction type only after the administrator asks to delete it and then confirms at 'Delete this record ? Press F4 to confirm', reporting 'Delete successful.' and returning to the search on the next action. (restates TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123)
- **TTRDM-C11-N-02**: The system shall keep a transaction type that other records still depend on, showing 'Please delete associated child records first:SQLCODE :' with the code and the database's message. (restates TTRDM-REQ-F-124)
- **TTRDM-C11-N-03**: The system shall report any other delete failure with 'Delete failed with message:SQLCODE :' with the code and the database's message, show 'Changes unsuccessful' and highlight the type code. (restates TTRDM-REQ-F-125)

## Requirements

### Requirement 1: TTRDM-REQ-F-121 (business rule)

**Business need (TTRDM-C11-N-01):** The system shall delete the shown transaction type only after the administrator asks to delete it and then confirms at 'Delete this record ? Press F4 to confirm', reporting 'Delete successful.' and returning to the search on the next action.

**As built today:** When a transaction type's details are shown and the user presses F4, the system shall ask for confirmation with the message 'Delete this record ? Press F4 to confirm' and keep showing the record.

#### Acceptance criteria

1. When a transaction type's details are shown and the user presses F4, the system shall ask for confirmation with the message 'Delete this record ? Press F4 to confirm' and keep showing the record. (rules TTRDM-BR-135)
2. GIVEN Screen state: details of type '01' shown; Key: F4 WHEN the Transaction Type Maintenance screen processes these inputs THEN Type '01' stays on screen with the message 'Delete this record ? Press F4 to confirm'; nothing is deleted yet. (TTRDM-C11-AC-01; TTRDM-BR-135) *Legacy interaction: F4. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TTRDM-REQ-F-122 (business rule)

**Business need (TTRDM-C11-N-01):** The system shall delete the shown transaction type only after the administrator asks to delete it and then confirms at 'Delete this record ? Press F4 to confirm', reporting 'Delete successful.' and returning to the search on the next action.

**As built today:** When the user presses F4 again while the delete confirmation is showing, the system shall delete that transaction type from the transaction type table (CARDDEMO.TRANSACTION_TYPE) and show the result on the screen.

#### Acceptance criteria

1. When the user presses F4 again while the delete confirmation is showing, the system shall delete that transaction type from the transaction type table (CARDDEMO.TRANSACTION_TYPE) and show the result on the screen. (rules TTRDM-BR-136)
2. GIVEN Screen state: 'Delete this record ? Press F4 to confirm' shown for type '01'; Key: F4 WHEN the Transaction Type Maintenance processes these inputs THEN A delete of type '01' is attempted and its outcome is shown. (TTRDM-C11-AC-02; TTRDM-BR-136) *Legacy interaction: F4. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-123 (business rule)

**Business need (TTRDM-C11-N-01):** The system shall delete the shown transaction type only after the administrator asks to delete it and then confirms at 'Delete this record ? Press F4 to confirm', reporting 'Delete successful.' and returning to the search on the next action.

**As built today:** When the delete succeeds, the system shall commit the change, mark the delete as done ('7') and show 'Delete successful.', and the next key pressed shall return the screen to the search prompt.

#### Acceptance criteria

1. When the delete succeeds, the system shall commit the change, mark the delete as done ('7') and show 'Delete successful.', and the next key pressed shall return the screen to the search prompt. (rules TTRDM-BR-137)
2. GIVEN Type: '01'; Other records using type '01': none WHEN the Transaction Type Maintenance processes these inputs THEN Type '01' is removed and committed; message 'Delete successful.'. (TTRDM-C11-AC-03; TTRDM-BR-137)

### Requirement 4: TTRDM-REQ-F-124 (error handling)

**Business need (TTRDM-C11-N-02):** The system shall keep a transaction type that other records still depend on, showing 'Please delete associated child records first:SQLCODE :' with the code and the database's message.

**As built today:** If the database refuses the delete because other records still depend on the type (SQLCODE -532), then the system shall show 'Please delete associated child records first:SQLCODE :' followed by the code and the database's message, and keep the type.

#### Acceptance criteria

1. If the database refuses the delete because other records still depend on the type (SQLCODE -532), then the system shall show 'Please delete associated child records first:SQLCODE :' followed by the code and the database's message, and keep the type. (rules TTRDM-BR-138)
2. GIVEN Type 01 is shown, the delete confirmation is showing, and other records still depend on type 01 WHEN the administrator confirms the delete THEN type 01 still exists and 'Please delete associated child records first:SQLCODE :' is shown followed by -532 and the database's message (TTRDM-C11-AC-04; TTRDM-BR-138)

### Requirement 5: TTRDM-REQ-F-125 (error handling)

**Business need (TTRDM-C11-N-03):** The system shall report any other delete failure with 'Delete failed with message:SQLCODE :' with the code and the database's message, show 'Changes unsuccessful' and highlight the type code.

**As built today:** If the delete fails for any other database reason, then the system shall mark the delete as failed ('6'), show 'Delete failed with message:SQLCODE :' with the code and the database's message, show 'Changes unsuccessful' as the information message and highlight the type code in red.

#### Acceptance criteria

1. If the delete fails for any other database reason, then the system shall mark the delete as failed ('6'), show 'Delete failed with message:SQLCODE :' with the code and the database's message, show 'Changes unsuccessful' as the information message and highlight the type code in red. (rules TTRDM-BR-139)
2. GIVEN Type 01 is shown, the delete confirmation is showing, and the delete fails for a database reason other than dependent records WHEN the administrator confirms the delete THEN the delete is marked failed, 'Delete failed with message:SQLCODE :' is shown with the code and the database's message, the information message is 'Changes unsuccessful', and the type code is highlighted in red (TTRDM-C11-AC-05; TTRDM-BR-139)
