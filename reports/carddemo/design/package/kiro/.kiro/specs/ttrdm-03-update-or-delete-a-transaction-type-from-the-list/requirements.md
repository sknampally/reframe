# Requirements: Update or delete a transaction type from the list (TTRDM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

From the transaction type list, an administrator marks one row for update ('U') or delete ('D') and must confirm it before anything changes. The new description is checked first. Nothing may be changed on the wrong row: a confirmation counts only for the row and filters it was asked for, and only one row may be selected at a time.

**User story:** As an administrator, I want to mark one listed transaction type for update or delete and confirm it, so that I can change a type's description or remove it safely without acting on the wrong row.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C03-N-01**: The system shall take the administrator's filters, row actions and edited descriptions from the list as entered, ignoring surrounding spaces and treating a description of '*' or blank as not supplied. (restates TTRDM-REQ-F-034)
- **TTRDM-C03-N-02**: The system shall discard row selections whenever a filter is changed, so an action is never applied to a row of a different list, and shall show no confirmation request in that case. (restates TTRDM-REQ-F-035, TTRDM-REQ-F-036)
- **TTRDM-C03-N-03**: The system shall allow exactly one row to be selected, with 'D' or 'U', rejecting any other action code with 'Action code selected is invalid' and more than one selection with 'Please select only 1 action', highlighting the offending rows and changing nothing. (restates TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040)
- **TTRDM-C03-N-04**: The system shall check a new description before an update can go ahead, showing 'No change detected with respect to database values.' when it differs from the stored one only in letter case or surrounding spaces, 'Transaction Desc must be supplied.' when it is blank or '*', and 'Transaction Desc can have numbers or alphabets only.' when it holds anything but letters, digits and spaces. (restates TTRDM-REQ-F-041, TTRDM-REQ-F-042, TTRDM-REQ-F-043, TTRDM-REQ-F-044)
- **TTRDM-C03-N-05**: The system shall open the selected row's description for editing and ask 'Update HIGHLIGHTED row. Press F10 to save' before saving anything, showing the administrator's entered description on that row and the stored description on every other row. (restates TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048)
- **TTRDM-C03-N-06**: The system shall honour a confirmation only for the action, row and filters it was asked for, treating any other confirmation as a plain refresh that changes nothing, and asking again when the selection moved to another row. (restates TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051, TTRDM-REQ-F-038)
- **TTRDM-C03-N-07**: The system shall not delete a transaction type that still has dependent records, keeping the delete pending and reporting 'Please delete associated child records first:'. (restates TTRDM-REQ-F-052)

## Requirements

### Requirement 1: TTRDM-REQ-F-034 (design note)

**Business need (TTRDM-C03-N-01):** The system shall take the administrator's filters, row actions and edited descriptions from the list as entered, ignoring surrounding spaces and treating a description of '*' or blank as not supplied.

**As built today:** When the user submits the transaction type list screen, the system shall capture the type code and description filters and, for each of the 7 rows, the action and type code, taking a row description with surrounding spaces trimmed and treating a description of '*' or blank as not supplied.

#### Acceptance criteria

1. When the user submits the transaction type list screen, the system shall capture the type code and description filters and, for each of the 7 rows, the action and type code, taking a row description with surrounding spaces trimmed and treating a description of '*' or blank as not supplied. (rules TTRDM-BR-040, TTRDM-BR-041)
2. GIVEN Row 2 description: '*' WHEN the Transaction Type List processes these inputs THEN Row 2 is treated as having no new description. (TTRDM-C03-AC-01; TTRDM-BR-040)
3. GIVEN Row description: * WHEN the Transaction Type List processes these inputs THEN The description counts as not supplied (empty). (TTRDM-C03-AC-02; TTRDM-BR-041)

### Requirement 2: TTRDM-REQ-F-035 (business rule)

**Business need (TTRDM-C03-N-02):** The system shall discard row selections whenever a filter is changed, so an action is never applied to a row of a different list, and shall show no confirmation request in that case.

**As built today:** When the list screen is submitted and either the type code filter or the description filter has changed, the system shall clear all row action selections without checking them.

#### Acceptance criteria

1. When the list screen is submitted and either the type code filter or the description filter has changed, the system shall clear all row action selections without checking them. (rules TTRDM-BR-042)
2. GIVEN Row 1 action: D; Type code filter: changed from blank to 05 WHEN the transaction type list processes these inputs THEN The selection on row 1 is dropped and no action is checked or carried out. (TTRDM-C03-AC-03; TTRDM-BR-042) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-036 (business rule)

**Business need (TTRDM-C03-N-02):** The system shall discard row selections whenever a filter is changed, so an action is never applied to a row of a different list, and shall show no confirmation request in that case.

**As built today:** When a filter is changed and an action code ('D' or 'U') is entered on a row in the same submission, the system shall keep that action code on the same screen line of the newly read list, without showing the delete or update confirmation message.

#### Acceptance criteria

1. When a filter is changed and an action code ('D' or 'U') is entered on a row in the same submission, the system shall keep that action code on the same screen line of the newly read list, without showing the delete or update confirmation message. (rules TTRDM-BR-043)
2. GIVEN Action code on line 3: D; Type code filter: changed from (blank) to 02 WHEN the transaction type list processes these inputs THEN The list is re-read with filter 02; 'D' still shows on line 3 next to whatever type is now there, and the message 'Delete HIGHLIGHTED row ? Press F10 to confirm' is not shown. (TTRDM-C03-AC-04; TTRDM-BR-043)

### Requirement 4: TTRDM-REQ-F-037 (design note)

**Business need (TTRDM-C03-N-03):** The system shall allow exactly one row to be selected, with 'D' or 'U', rejecting any other action code with 'Action code selected is invalid' and more than one selection with 'Please select only 1 action', highlighting the offending rows and changing nothing.

**As built today:** When the filters are unchanged, the system shall count the rows marked 'D' (delete), 'U' (update) and blank, treating every non-blank row as a requested action, and remember the topmost row marked 'D' or 'U' as the selected row.

#### Acceptance criteria

1. When the filters are unchanged, the system shall count the rows marked 'D' (delete), 'U' (update) and blank, treating every non-blank row as a requested action, and remember the topmost row marked 'D' or 'U' as the selected row. (rules TTRDM-BR-044)
2. GIVEN Row 3 action: U; Other rows: blank WHEN the transaction type list processes these inputs THEN One action is requested (an update) and row 3 is the selected row. (TTRDM-C03-AC-05; TTRDM-BR-044)

### Requirement 5: TTRDM-REQ-F-038 (design note)

**Business need (TTRDM-C03-N-03, TTRDM-C03-N-06):** The system shall allow exactly one row to be selected, with 'D' or 'U', rejecting any other action code with 'Action code selected is invalid' and more than one selection with 'Please select only 1 action', highlighting the offending rows and changing nothing. The system shall honour a confirmation only for the action, row and filters it was asked for, treating any other confirmation as a plain refresh that changes nothing, and asking again when the selection moved to another row.

**As built today:** When the row carrying an action code differs from the row recorded at the previous submission, the system shall record the new row as the selected row and treat the selection as changed, and otherwise treat the selection as unchanged.

#### Acceptance criteria

1. When the row carrying an action code differs from the row recorded at the previous submission, the system shall record the new row as the selected row and treat the selection as changed, and otherwise treat the selection as unchanged. (rules TTRDM-BR-045)
2. GIVEN Previously selected line: 3; Line with action code now: 5 WHEN the transaction type list processes these inputs THEN The selection is marked changed and line 5 is remembered. (TTRDM-C03-AC-06; TTRDM-BR-045)
3. GIVEN Previously selected line: 3; Line with action code now: 3 WHEN the transaction type list processes these inputs THEN The selection is marked unchanged. (TTRDM-C03-AC-07; TTRDM-BR-045)

### Requirement 6: TTRDM-REQ-F-039 (business rule)

**Business need (TTRDM-C03-N-03):** The system shall allow exactly one row to be selected, with 'D' or 'U', rejecting any other action code with 'Action code selected is invalid' and more than one selection with 'Please select only 1 action', highlighting the offending rows and changing nothing.

**As built today:** If any row's action is other than 'D', 'U' or blank, then the system shall reject the input with 'Action code selected is invalid', highlight that row's action field in red, and neither delete nor update anything.

#### Acceptance criteria

1. If any row's action is other than 'D', 'U' or blank, then the system shall reject the input with 'Action code selected is invalid', highlight that row's action field in red, and neither delete nor update anything. (rules TTRDM-BR-046)
2. GIVEN Row 2 action: X; Other rows: blank WHEN the transaction type list processes these inputs THEN The message 'Action code selected is invalid' is shown, row 2 is red, nothing changes. (TTRDM-C03-AC-08; TTRDM-BR-046)

### Requirement 7: TTRDM-REQ-F-040 (business rule)

**Business need (TTRDM-C03-N-03):** The system shall allow exactly one row to be selected, with 'D' or 'U', rejecting any other action code with 'Action code selected is invalid' and more than one selection with 'Please select only 1 action', highlighting the offending rows and changing nothing.

**As built today:** If 2 to 7 rows carry an action code, then the system shall reject the input with 'Please select only 1 action', replacing the invalid-code message, highlight every such row in red, and neither delete nor update anything.

#### Acceptance criteria

1. If 2 to 7 rows carry an action code, then the system shall reject the input with 'Please select only 1 action', replacing the invalid-code message, highlight every such row in red, and neither delete nor update anything. (rules TTRDM-BR-047)
2. GIVEN Row 1 action: D; Row 4 action: U WHEN the transaction type list processes these inputs THEN The message 'Please select only 1 action' is shown, rows 1 and 4 are red, nothing is deleted or updated. (TTRDM-C03-AC-09; TTRDM-BR-047)
3. GIVEN Row 1 action: D; Row 2 action: X WHEN the transaction type list processes these inputs THEN The message 'Please select only 1 action' is shown and rows 1 and 2 are red. (TTRDM-C03-AC-10; TTRDM-BR-047)

### Requirement 8: TTRDM-REQ-F-041 (business rule)

**Business need (TTRDM-C03-N-04):** The system shall check a new description before an update can go ahead, showing 'No change detected with respect to database values.' when it differs from the stored one only in letter case or surrounding spaces, 'Transaction Desc must be supplied.' when it is blank or '*', and 'Transaction Desc can have numbers or alphabets only.' when it holds anything but letters, digits and spaces.

**As built today:** When a row is marked 'U' and the search filters were not changed, the system shall check the row's new description before the update can go ahead, and a row marked 'D' or left blank shall get no description check.

#### Acceptance criteria

1. When a row is marked 'U' and the search filters were not changed, the system shall check the row's new description before the update can go ahead, and a row marked 'D' or left blank shall get no description check. (rules TTRDM-BR-048, TTRDM-BR-049)
2. GIVEN Row 3 action: U; Row 3 description: unchanged from the database WHEN the transaction type list processes these inputs THEN The message 'No change detected with respect to database values.' is set. (TTRDM-C03-AC-11; TTRDM-BR-048)
3. GIVEN Row 01 action: U; New description: Purchase Retail WHEN the transaction type list screen processes these inputs THEN The description is checked and passes; the row is highlighted for saving with F10 (TTRDM-C03-AC-12; TTRDM-BR-049)
4. GIVEN Row 01 action: D WHEN the transaction type list screen processes these inputs THEN No description check is made for the row (TTRDM-C03-AC-13; TTRDM-BR-049)

### Requirement 9: TTRDM-REQ-F-042 (business rule)

**Business need (TTRDM-C03-N-04):** The system shall check a new description before an update can go ahead, showing 'No change detected with respect to database values.' when it differs from the stored one only in letter case or surrounding spaces, 'Transaction Desc must be supplied.' when it is blank or '*', and 'Transaction Desc can have numbers or alphabets only.' when it holds anything but letters, digits and spaces.

**As built today:** When the new description of a 'U' row equals the stored description apart from upper/lower case and leading or trailing spaces, the system shall show 'No change detected with respect to database values.' and make no other description checks.

#### Acceptance criteria

1. When the new description of a 'U' row equals the stored description apart from upper/lower case and leading or trailing spaces, the system shall show 'No change detected with respect to database values.' and make no other description checks. (rules TTRDM-BR-050)
2. GIVEN Stored description: Purchase; New description: PURCHASE WHEN the transaction type list screen processes these inputs THEN 'No change detected with respect to database values.' (TTRDM-C03-AC-14; TTRDM-BR-050)
3. GIVEN Stored description: Purchase; New description: Purchase Retail WHEN the transaction type list screen processes these inputs THEN Treated as a change; the other description checks run (TTRDM-C03-AC-15; TTRDM-BR-050)

### Requirement 10: TTRDM-REQ-F-043 (business rule)

**Business need (TTRDM-C03-N-04):** The system shall check a new description before an update can go ahead, showing 'No change detected with respect to database values.' when it differs from the stored one only in letter case or surrounding spaces, 'Transaction Desc must be supplied.' when it is blank or '*', and 'Transaction Desc can have numbers or alphabets only.' when it holds anything but letters, digits and spaces.

**As built today:** If the new description of a 'U' row is blank or '*', then the system shall reject it with 'Transaction Desc must be supplied.', unless an earlier message is already set.

#### Acceptance criteria

1. If the new description of a 'U' row is blank or '*', then the system shall reject it with 'Transaction Desc must be supplied.', unless an earlier message is already set. (rules TTRDM-BR-051)
2. GIVEN The filters are unchanged, row 2 (type 02 'Payment') is the only row marked 'U', its description has been cleared to blank, and no earlier message is set WHEN the administrator submits the list THEN the update is rejected with 'Transaction Desc must be supplied.' and nothing is saved (TTRDM-C03-AC-27; TTRDM-BR-051)

### Requirement 11: TTRDM-REQ-F-044 (business rule)

**Business need (TTRDM-C03-N-04):** The system shall check a new description before an update can go ahead, showing 'No change detected with respect to database values.' when it differs from the stored one only in letter case or surrounding spaces, 'Transaction Desc must be supplied.' when it is blank or '*', and 'Transaction Desc can have numbers or alphabets only.' when it holds anything but letters, digits and spaces.

**As built today:** If the new description of a 'U' row contains anything other than letters, digits and spaces, then the system shall reject it with 'Transaction Desc can have numbers or alphabets only.', unless an earlier message is already set.

#### Acceptance criteria

1. If the new description of a 'U' row contains anything other than letters, digits and spaces, then the system shall reject it with 'Transaction Desc can have numbers or alphabets only.', unless an earlier message is already set. (rules TTRDM-BR-052)
2. GIVEN New description: Purchase Retail 2 WHEN the transaction type list screen processes these inputs THEN Accepted (TTRDM-C03-AC-16; TTRDM-BR-052)

### Requirement 12: TTRDM-REQ-F-045 (business rule)

**Business need (TTRDM-C03-N-05):** The system shall open the selected row's description for editing and ask 'Update HIGHLIGHTED row. Press F10 to save' before saving anything, showing the administrator's entered description on that row and the stored description on every other row.

**As built today:** When the user presses Enter with exactly one row marked 'U' and no other action selected, the system shall re-read and redisplay the current page with that row's description open for editing and the update pending, without saving anything.

#### Acceptance criteria

1. When the user presses Enter with exactly one row marked 'U' and no other action selected, the system shall re-read and redisplay the current page with that row's description open for editing and the update pending, without saving anything. (rules TTRDM-BR-053)
2. GIVEN The list shows page 1 and exactly one row, type 03, is marked 'U' with no other action selected WHEN the administrator submits the list (Enter) THEN page 1 is shown again with type 03's description open for editing and the update pending, and type 03 is unchanged in the database (TTRDM-C03-AC-28; TTRDM-BR-053)

### Requirement 13: TTRDM-REQ-F-046 (formatting)

**Business need (TTRDM-C03-N-05):** The system shall open the selected row's description for editing and ask 'Update HIGHLIGHTED row. Press F10 to save' before saving anything, showing the administrator's entered description on that row and the stored description on every other row.

**As built today:** When Enter is pressed with exactly one valid update selected, the type and description filters are unchanged and no other message is already set, the system shall show the message 'Update HIGHLIGHTED row. Press F10 to save'.

#### Acceptance criteria

1. When Enter is pressed with exactly one valid update selected, the type and description filters are unchanged and no other message is already set, the system shall show the message 'Update HIGHLIGHTED row. Press F10 to save'. (rules TTRDM-BR-054)
2. GIVEN Row selection: U on one row; Filters: unchanged; Key pressed: Enter WHEN the type and description filters are unchanged and no other message is already set, THE Transaction Type List screen processes these inputs THEN The screen shows 'Update HIGHLIGHTED row. Press F10 to save'. (TTRDM-C03-AC-17; TTRDM-BR-054) *Legacy interaction: Enter, F10. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Row selection: U on one row; Type filter: changed from blank to 05; Key pressed: Enter WHEN the type and description filters are unchanged and no other message is already set, THE Transaction Type List screen processes these inputs THEN The update prompt is not shown. (TTRDM-C03-AC-18; TTRDM-BR-054) *Legacy interaction: Enter, F10. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 14: TTRDM-REQ-F-047 (formatting)

**Business need (TTRDM-C03-N-05):** The system shall open the selected row's description for editing and ask 'Update HIGHLIGHTED row. Press F10 to save' before saving anything, showing the administrator's entered description on that row and the stored description on every other row.

**As built today:** When a listed row is the only row marked 'U', no row has an invalid action, and the operator changed its description to something not blank, the system shall show the operator's entered description in that row, even if it failed the letters-and-numbers check.

#### Acceptance criteria

1. When a listed row is the only row marked 'U', no row has an invalid action, and the operator changed its description to something not blank, the system shall show the operator's entered description in that row, even if it failed the letters-and-numbers check. (rules TTRDM-BR-055)
2. GIVEN Type 03 is stored as 'Credit', its row is the only row marked 'U', no row has an invalid action, and the administrator changed its description to 'Credit-Refund' WHEN the list is redisplayed THEN type 03's row shows 'Credit-Refund', even though it fails the letters-and-numbers check (TTRDM-C03-AC-29; TTRDM-BR-055)

### Requirement 15: TTRDM-REQ-F-048 (formatting)

**Business need (TTRDM-C03-N-05):** The system shall open the selected row's description for editing and ask 'Update HIGHLIGHTED row. Press F10 to save' before saving anything, showing the administrator's entered description on that row and the stored description on every other row.

**As built today:** When a listed row is not the single valid 'U' update selection, or it is but its description was not changed (ignoring upper/lower case and surrounding spaces), the system shall show the stored description for that row.

#### Acceptance criteria

1. When a listed row is not the single valid 'U' update selection, or it is but its description was not changed (ignoring upper/lower case and surrounding spaces), the system shall show the stored description for that row. (rules TTRDM-BR-056)
2. GIVEN Row 1 action: U; Row 2 action: D WHEN the Transaction Type List processes these inputs THEN More than one action is selected, so each row shows its stored description. (TTRDM-C03-AC-19; TTRDM-BR-056)

### Requirement 16: TTRDM-REQ-F-049 (business rule)

**Business need (TTRDM-C03-N-06):** The system shall honour a confirmation only for the action, row and filters it was asked for, treating any other confirmation as a plain refresh that changes nothing, and asking again when the selection moved to another row.

**As built today:** When the user presses F10 and no delete or update is awaiting confirmation, the system shall treat the key as Enter.

#### Acceptance criteria

1. When the user presses F10 and no delete or update is awaiting confirmation, the system shall treat the key as Enter. (rules TTRDM-BR-057)
2. GIVEN Pending confirmation: none; Key pressed: F10 WHEN the transaction type list processes these inputs THEN The screen is processed as Enter; nothing is deleted or updated. (TTRDM-C03-AC-20; TTRDM-BR-057) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 17: TTRDM-REQ-F-050 (business rule)

**Business need (TTRDM-C03-N-06):** The system shall honour a confirmation only for the action, row and filters it was asked for, treating any other confirmation as a plain refresh that changes nothing, and asking again when the selection moved to another row.

**As built today:** When the user presses F10 while a delete or update awaits confirmation, but the type code filter, the description filter or the selected row has changed since the prompt, the system shall treat the key as Enter and apply no delete or update.

#### Acceptance criteria

1. When the user presses F10 while a delete or update awaits confirmation, but the type code filter, the description filter or the selected row has changed since the prompt, the system shall treat the key as Enter and apply no delete or update. (rules TTRDM-BR-058)
2. GIVEN Pending confirmation: delete on line 3; Action code: 'D' moved to line 5; Key pressed: F10 WHEN the description filter or the selected row has changed since the prompt, THE transaction type list processes these inputs THEN No delete occurs; the request is processed as Enter. (TTRDM-C03-AC-21; TTRDM-BR-058) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Pending confirmation: delete on line 3; Filters and selected line: unchanged; Key pressed: F10 WHEN the description filter or the selected row has changed since the prompt, THE transaction type list processes these inputs THEN The delete is carried out. (TTRDM-C03-AC-22; TTRDM-BR-058) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 18: TTRDM-REQ-F-051 (formatting)

**Business need (TTRDM-C03-N-06):** The system shall honour a confirmation only for the action, row and filters it was asked for, treating any other confirmation as a plain refresh that changes nothing, and asking again when the selection moved to another row.

**As built today:** When F10 is treated as Enter after the action code was moved to another row and the filters are unchanged, the system shall ask for confirmation of the action on the newly selected row.

#### Acceptance criteria

1. When F10 is treated as Enter after the action code was moved to another row and the filters are unchanged, the system shall ask for confirmation of the action on the newly selected row. (rules TTRDM-BR-059)
2. GIVEN Action code: 'D' on line 5; Filters: unchanged WHEN the transaction type list processes these inputs THEN Line 5 is highlighted with the message 'Delete HIGHLIGHTED row ? Press F10 to confirm'. (TTRDM-C03-AC-23; TTRDM-BR-059) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Action code: 'U' on line 5; Filters: unchanged WHEN the transaction type list processes these inputs THEN The message 'Update HIGHLIGHTED row. Press F10 to save' is shown. (TTRDM-C03-AC-24; TTRDM-BR-059) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 19: TTRDM-REQ-F-052 (error handling)

**Business need (TTRDM-C03-N-07):** The system shall not delete a transaction type that still has dependent records, keeping the delete pending and reporting 'Please delete associated child records first:'.

**As built today:** If the transaction type still has dependent child records, then the system shall keep the delete pending and report 'Please delete associated child records first:'.

#### Acceptance criteria

1. If the transaction type still has dependent child records, then the system shall keep the delete pending and report 'Please delete associated child records first:'. (rules TTRDM-BR-060)
2. GIVEN Selected transaction type: '01' with rows in TRANSACTION_TYPE_CATEGORY; Action: 'D', then PF10 to confirm WHEN the Transaction Type Maintenance processes these inputs THEN Db2 refuses the delete (SQLCODE -532). The row stays marked for delete and the screen shows 'Please delete associated child records first:' followed by the SQLCODE and the Db2 message. (TTRDM-C03-AC-25; TTRDM-BR-060)
3. GIVEN Selected transaction type: '09' with no category rows; Action: 'D', then PF10 to confirm WHEN the Transaction Type Maintenance processes these inputs THEN The delete succeeds and is committed (SYNCPOINT), and the delete-success message is shown. (TTRDM-C03-AC-26; TTRDM-BR-060)
