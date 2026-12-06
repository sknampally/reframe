# Requirements: Edit, confirm and cancel transaction type changes on the maintenance screen (TTRDM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

On the maintenance screen, an administrator edits a fetched transaction type. The change is checked and must be explicitly saved or cancelled. The screen shows either what the administrator typed or what is stored, depending on the step. It must never offer to save an unchanged or invalid entry, and a cancel must restore the stored values.

**User story:** As an administrator, I want to change a fetched transaction type's details, have them validated and confirm or cancel the change, so that only valid, intended changes are saved to the transaction type reference data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C08-N-01**: The system shall check each submitted change against the stored transaction type and decide the next step, telling the administrator 'No change detected with respect to values fetched.' and offering no save when nothing differs apart from letter case or surrounding spaces. (restates TTRDM-REQ-F-093, TTRDM-REQ-F-094, TTRDM-REQ-F-095)
- **TTRDM-C08-N-02**: The system shall reject a changed description that is blank or '*' with 'Transaction Desc must be supplied.', highlighting it. (restates TTRDM-REQ-F-096)
- **TTRDM-C08-N-03**: The system shall keep rejected changes on screen for correction, with 'Update transaction type details shown.'. (restates TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-103)
- **TTRDM-C08-N-04**: The system shall keep validated changes waiting for an explicit save, repeating 'Changes validated.Press F5 to save' and not re-checking them, until the administrator saves or cancels. (restates TTRDM-REQ-F-099)
- **TTRDM-C08-N-05**: The system shall let the administrator cancel a pending update ('Update was cancelled', stored values restored) or a pending delete ('Delete was cancelled', back to an empty search prompting 'Enter transaction type to be maintained'). (restates TTRDM-REQ-F-100, TTRDM-REQ-F-101)
- **TTRDM-C08-N-06**: The system shall tell the administrator 'Changes unsuccessful' and 'Could not lock record for update' when a save fails because another user holds the record. (restates TTRDM-REQ-F-102)
- **TTRDM-C08-N-07**: The system shall show what the administrator entered while changes are being made, checked, saved or added, and the stored values while a record is viewed, being deleted, after a delete or a cancelled update, or when a delete was blocked by dependent records (prompting 'Enter transaction type to be maintained' in that case). (restates TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106, TTRDM-REQ-F-107)

## Requirements

### Requirement 1: TTRDM-REQ-F-093 (design note)

**Business need (TTRDM-C08-N-01):** The system shall check each submitted change against the stored transaction type and decide the next step, telling the administrator 'No change detected with respect to values fetched.' and offering no save when nothing differs apart from letter case or surrounding spaces.

**As built today:** When a valid key is pressed for the current step and none of exit (F3), first entry or fresh start, delete (F4), add or save (F5) or cancel (F12) applies, the system shall read the entered code and description, stage and validate them, decide the next step and redisplay the screen.

#### Acceptance criteria

1. When a valid key is pressed for the current step and none of exit (F3), first entry or fresh start, delete (F4), add or save (F5) or cancel (F12) applies, the system shall read the entered code and description, stage and validate them, decide the next step and redisplay the screen. (rules TTRDM-BR-102, TTRDM-BR-103)
2. GIVEN Key: Enter; Step: details shown ('S'); Description: changed text WHEN the Transaction Type Maintenance processes these inputs THEN The inputs are validated and the screen is redisplayed with 'Changes validated.Press F5 to save' (TTRDM-C08-AC-01; TTRDM-BR-102) *Legacy interaction: F3, F4, F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN key: Enter; typed type code: '01' WHEN the Transaction Type Maintenance processes these inputs THEN Type '01' is checked and looked up, and the result is shown. (TTRDM-C08-AC-02; TTRDM-BR-103)

### Requirement 2: TTRDM-REQ-F-094 (business rule)

**Business need (TTRDM-C08-N-01):** The system shall check each submitted change against the stored transaction type and decide the next step, telling the administrator 'No change detected with respect to values fetched.' and offering no save when nothing differs apart from letter case or surrounding spaces.

**As built today:** When the search code is valid and the entered code and description match the fetched ones, ignoring upper/lower case and leading or trailing spaces, and no other message is already set, the system shall skip the description check, leave the step unchanged, offer no save, keep showing the record and show 'No change detected with respect to values fetched.'

#### Acceptance criteria

1. When the search code is valid and the entered code and description match the fetched ones, ignoring upper/lower case and leading or trailing spaces, and no other message is already set, the system shall skip the description check, leave the step unchanged, offer no save, keep showing the record and show 'No change detected with respect to values fetched.' (rules TTRDM-BR-104, TTRDM-BR-105)
2. GIVEN Fetched description: Purchase; Entered description: PURCHASE; Code: 01 (unchanged) WHEN the Transaction Type Maintenance processes these inputs THEN No validation; message 'No change detected with respect to values fetched.' (TTRDM-C08-AC-03; TTRDM-BR-104)

### Requirement 3: TTRDM-REQ-F-095 (business rule)

**Business need (TTRDM-C08-N-01):** The system shall check each submitted change against the stored transaction type and decide the next step, telling the administrator 'No change detected with respect to values fetched.' and offering no save when nothing differs apart from letter case or surrounding spaces.

**As built today:** When the code or the description entered differs from the stored values after ignoring surrounding spaces and letter case, and no other message is already set, the system shall treat it as a change and go on to validate the description before offering the F5 save.

#### Acceptance criteria

1. When the code or the description entered differs from the stored values after ignoring surrounding spaces and letter case, and no other message is already set, the system shall treat it as a change and go on to validate the description before offering the F5 save. (rules TTRDM-BR-106)
2. GIVEN Type 01 is fetched with description 'Purchase' and no other message is set WHEN the administrator changes the description to 'Retail Purchase' and submits THEN the entry is treated as a change and the description is validated before a save is offered (TTRDM-C08-AC-15; TTRDM-BR-106)

### Requirement 4: TTRDM-REQ-F-096 (business rule)

**Business need (TTRDM-C08-N-02):** The system shall reject a changed description that is blank or '*' with 'Transaction Desc must be supplied.', highlighting it.

**As built today:** If the user changes a transaction type's description and leaves it blank (or enters only '*'), then the system shall reject it with 'Transaction Desc must be supplied.' (unless another message is already pending), mark the description red with '*', and keep the changes not accepted (state 'E').

#### Acceptance criteria

1. If the user changes a transaction type's description and leaves it blank (or enters only '*'), then the system shall reject it with 'Transaction Desc must be supplied.' (unless another message is already pending), mark the description red with '*', and keep the changes not accepted (state 'E'). (rules TTRDM-BR-107)
2. GIVEN Type 01 is fetched with description 'Purchase' and no other message is pending WHEN the administrator changes the description to blank (or '*') and submits THEN 'Transaction Desc must be supplied.' is shown, the description is marked red with '*', and the changes stay not accepted with no save offered (TTRDM-C08-AC-16; TTRDM-BR-107)

### Requirement 5: TTRDM-REQ-F-097 (business rule)

**Business need (TTRDM-C08-N-03):** The system shall keep rejected changes on screen for correction, with 'Update transaction type details shown.'.

**As built today:** While the step is changes not OK ('E') after the inputs are processed, the system shall keep that step and keep the details as entered on screen with the prompt 'Update transaction type details shown.' so the operator can correct them.

#### Acceptance criteria

1. While the step is changes not OK ('E') after the inputs are processed, the system shall keep that step and keep the details as entered on screen with the prompt 'Update transaction type details shown.' so the operator can correct them. (rules TTRDM-BR-108, TTRDM-BR-109)
2. GIVEN Description: Cash@Advance WHEN the Transaction Type Maintenance processes these inputs THEN Step stays 'E' with 'Update transaction type details shown.' (TTRDM-C08-AC-04; TTRDM-BR-108)
3. GIVEN typed description: blank; key: Enter WHEN the Transaction Type Maintenance processes these inputs THEN The screen stays on the record with the entered values and 'Update transaction type details shown.'. (TTRDM-C08-AC-05; TTRDM-BR-109)

### Requirement 6: TTRDM-REQ-F-098 (business rule)

**Business need (TTRDM-C08-N-03):** The system shall keep rejected changes on screen for correction, with 'Update transaction type details shown.'.

**As built today:** While the step is changes backed out ('B'), when the operator presses Enter without changing the fetched values, the system shall move the step to changes not OK ('E').

#### Acceptance criteria

1. While the step is changes backed out ('B'), when the operator presses Enter without changing the fetched values, the system shall move the step to changes not OK ('E'). (rules TTRDM-BR-110)
2. GIVEN Step: 'B' after F12 on a validated change; Key: Enter WHEN the Transaction Type Maintenance processes these inputs THEN Step becomes 'E'; message 'Update transaction type details shown.' (TTRDM-C08-AC-06; TTRDM-BR-110) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: TTRDM-REQ-F-099 (business rule)

**Business need (TTRDM-C08-N-04):** The system shall keep validated changes waiting for an explicit save, repeating 'Changes validated.Press F5 to save' and not re-checking them, until the administrator saves or cancels.

**As built today:** While validated changes are awaiting confirmation ('N'), when the operator presses Enter, the system shall not re-check the code or description, shall keep the step awaiting confirmation, and shall show the entered details again with 'Changes validated.Press F5 to save'.

#### Acceptance criteria

1. While validated changes are awaiting confirmation ('N'), when the operator presses Enter, the system shall not re-check the code or description, shall keep the step awaiting confirmation, and shall show the entered details again with 'Changes validated.Press F5 to save'. (rules TTRDM-BR-111, TTRDM-BR-112)
2. GIVEN Step: 'N'; Key: Enter WHEN the Transaction Type Maintenance processes these inputs THEN Screen stays with 'Changes validated.Press F5 to save' (TTRDM-C08-AC-07; TTRDM-BR-111) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN screen message: 'Changes validated.Press F5 to save'; key: Enter WHEN the Transaction Type Maintenance processes these inputs THEN Nothing is saved; the same message and values are shown again. (TTRDM-C08-AC-08; TTRDM-BR-112) *Legacy interaction: F5, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: TTRDM-REQ-F-100 (business rule)

**Business need (TTRDM-C08-N-05):** The system shall let the administrator cancel a pending update ('Update was cancelled', stored values restored) or a pending delete ('Delete was cancelled', back to an empty search prompting 'Enter transaction type to be maintained').

**As built today:** While validated changes await F5 ('N'), when the user presses F12, the system shall cancel the update without reading the screen, show 'Update was cancelled', restore the stored values and prompt 'Update transaction type details shown.'.

#### Acceptance criteria

1. While validated changes await F5 ('N'), when the user presses F12, the system shall cancel the update without reading the screen, show 'Update was cancelled', restore the stored values and prompt 'Update transaction type details shown.'. (rules TTRDM-BR-113)
2. GIVEN screen message: 'Changes validated.Press F5 to save'; key: F12 WHEN the Transaction Type Maintenance processes these inputs THEN Nothing is saved; 'Update was cancelled' is shown with the stored description. (TTRDM-C08-AC-09; TTRDM-BR-113) *Legacy interaction: F12, F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: TTRDM-REQ-F-101 (legacy interaction)

**Business need (TTRDM-C08-N-05):** The system shall let the administrator cancel a pending update ('Update was cancelled', stored values restored) or a pending delete ('Delete was cancelled', back to an empty search prompting 'Enter transaction type to be maintained').

**As built today:** While a delete awaits F4 confirmation ('9'), when the user presses F12, the system shall cancel the delete, show 'Delete was cancelled' and return to an empty search screen with 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. While a delete awaits F4 confirmation ('9'), when the user presses F12, the system shall cancel the delete, show 'Delete was cancelled' and return to an empty search screen with 'Enter transaction type to be maintained'. (rules TTRDM-BR-114)
2. GIVEN A delete of type 01 is waiting for confirmation WHEN the administrator selects Cancel THEN type 01 is not deleted, 'Delete was cancelled' is shown, and the empty search screen is shown with 'Enter transaction type to be maintained' (TTRDM-C08-AC-17; TTRDM-BR-114)

### Requirement 10: TTRDM-REQ-F-102 (error handling)

**Business need (TTRDM-C08-N-06):** The system shall tell the administrator 'Changes unsuccessful' and 'Could not lock record for update' when a save fails because another user holds the record.

**As built today:** If saving confirmed changes fails because the database record could not be locked (SQLCODE -911), then the system shall show the information message 'Changes unsuccessful' and the error 'Could not lock record for update'.

#### Acceptance criteria

1. If saving confirmed changes fails because the database record could not be locked (SQLCODE -911), then the system shall show the information message 'Changes unsuccessful' and the error 'Could not lock record for update'. (rules TTRDM-BR-115)
2. GIVEN key: F5 after 'Changes validated.Press F5 to save'; database result: SQLCODE -911 (record locked) WHEN the Transaction Type Maintenance screen processes these inputs THEN The screen shows 'Changes unsuccessful' and 'Could not lock record for update'. (TTRDM-C08-AC-10; TTRDM-BR-115)

### Requirement 11: TTRDM-REQ-F-103 (formatting)

**Business need (TTRDM-C08-N-03):** The system shall keep rejected changes on screen for correction, with 'Update transaction type details shown.'.

**As built today:** When the maintenance step is changes backed out ('B') for a record that was fetched, or changes not OK ('E'), the system shall show the information message 'Update transaction type details shown.'

#### Acceptance criteria

1. When the maintenance step is changes backed out ('B') for a record that was fetched, or changes not OK ('E'), the system shall show the information message 'Update transaction type details shown.' (rules TTRDM-BR-116)
2. GIVEN Step: 'E' (description failed validation) WHEN the Transaction Type Maintenance screen processes these inputs THEN Message 'Update transaction type details shown.' (TTRDM-C08-AC-11; TTRDM-BR-116)
3. GIVEN Step: 'B' after F12 on a validated change of type '01' WHEN the Transaction Type Maintenance screen processes these inputs THEN Message 'Update transaction type details shown.' (TTRDM-C08-AC-12; TTRDM-BR-116)

### Requirement 12: TTRDM-REQ-F-104 (formatting)

**Business need (TTRDM-C08-N-07):** The system shall show what the administrator entered while changes are being made, checked, saved or added, and the stored values while a record is viewed, being deleted, after a delete or a cancelled update, or when a delete was blocked by dependent records (prompting 'Enter transaction type to be maintained' in that case).

**As built today:** When the screen is redisplayed and the maintenance step matches none of the steps that set their own information message (in practice, a delete blocked by dependent records, which leaves the step at start-delete '8'), the system shall show the information message 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When the screen is redisplayed and the maintenance step matches none of the steps that set their own information message (in practice, a delete blocked by dependent records, which leaves the step at start-delete '8'), the system shall show the information message 'Enter transaction type to be maintained'. (rules TTRDM-BR-117)
2. GIVEN Action: F4 to confirm delete of type '01'; Database result: SQLCODE -532 (child records exist) WHEN the Transaction Type Maintenance screen processes these inputs THEN The screen shows 'Enter transaction type to be maintained' as the information message, with the error 'Please delete associated child records first:...' (TTRDM-C08-AC-13; TTRDM-BR-117) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: TTRDM-REQ-F-105 (formatting)

**Business need (TTRDM-C08-N-07):** The system shall show what the administrator entered while changes are being made, checked, saved or added, and the stored values while a record is viewed, being deleted, after a delete or a cancelled update, or when a delete was blocked by dependent records (prompting 'Enter transaction type to be maintained' in that case).

**As built today:** When the screen is redisplayed after first entry and the step is changes not OK ('E'), awaiting confirmation ('N'), save failed ('L' or 'F'), not found ('X'), create new record ('R') or saved ('C'), the system shall show the code and description as the operator entered them.

#### Acceptance criteria

1. When the screen is redisplayed after first entry and the step is changes not OK ('E'), awaiting confirmation ('N'), save failed ('L' or 'F'), not found ('X'), create new record ('R') or saved ('C'), the system shall show the code and description as the operator entered them. (rules TTRDM-BR-118)
2. GIVEN Step: 'C' WHEN the Transaction Type Maintenance screen processes these inputs THEN Screen shows the saved values with 'Changes committed to database' (TTRDM-C08-AC-14; TTRDM-BR-118)

### Requirement 14: TTRDM-REQ-F-106 (formatting)

**Business need (TTRDM-C08-N-07):** The system shall show what the administrator entered while changes are being made, checked, saved or added, and the stored values while a record is viewed, being deleted, after a delete or a cancelled update, or when a delete was blocked by dependent records (prompting 'Enter transaction type to be maintained' in that case).

**As built today:** When the maintenance screen is shown again while a record is displayed ('S'), a delete awaits confirmation ('9'), a delete has just succeeded ('7') or failed ('6'), or a pending update was cancelled ('B'), the system shall show the type code and description as last read from the database, discarding any typed changes.

#### Acceptance criteria

1. When the maintenance screen is shown again while a record is displayed ('S'), a delete awaits confirmation ('9'), a delete has just succeeded ('7') or failed ('6'), or a pending update was cancelled ('B'), the system shall show the type code and description as last read from the database, discarding any typed changes. (rules TTRDM-BR-119)
2. GIVEN Type 01 is stored as 'Purchase', a delete of it is waiting for confirmation, and the administrator has typed 'Retail' into the description WHEN the screen is shown again THEN the code 01 and description 'Purchase' are shown as stored, and the typed 'Retail' is discarded (TTRDM-C08-AC-18; TTRDM-BR-119)

### Requirement 15: TTRDM-REQ-F-107 (formatting)

**Business need (TTRDM-C08-N-07):** The system shall show what the administrator entered while changes are being made, checked, saved or added, and the stored values while a record is viewed, being deleted, after a delete or a cancelled update, or when a delete was blocked by dependent records (prompting 'Enter transaction type to be maintained' in that case).

**As built today:** When the screen is redisplayed after first entry and the maintenance step is none of the explicitly handled steps (in practice start-delete '8', left when a delete is blocked by dependent records), the system shall show the code and description as originally fetched.

#### Acceptance criteria

1. When the screen is redisplayed after first entry and the maintenance step is none of the explicitly handled steps (in practice start-delete '8', left when a delete is blocked by dependent records), the system shall show the code and description as originally fetched. (rules TTRDM-BR-120)
2. GIVEN Type 01 was fetched as 'Purchase' and a delete of it was blocked by dependent records WHEN the screen is shown again THEN the code 01 and description 'Purchase' are shown as originally fetched (TTRDM-C08-AC-19; TTRDM-BR-120)
