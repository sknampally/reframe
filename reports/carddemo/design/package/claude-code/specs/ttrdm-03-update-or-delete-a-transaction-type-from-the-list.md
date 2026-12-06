# Update or delete a transaction type from the list (TTRDM-C03)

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

## Screens and components

### Transaction types (S-TRAN-TYPE-LIST)

Filter and page transaction types, edit a description in its row, delete a type after confirming, or add a new one.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Edit description | button | Row action making that row's description editable; one row at a time, so no action code is typed | One row at a time (legacy 'Action code selected is invalid', 'Please select only 1 action'). |  | TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041 |
| Description | text | The row's description while editing | Required: 'Transaction Desc must be supplied.' Letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.' Unchanged: 'No change detected with respect to database values.' |  | TTRDM-REQ-F-042, TTRDM-REQ-F-043, TTRDM-REQ-F-044 |
| Save description | button | Asks to confirm, then saves; changing the filters or row first cancels the pending save | The save is honoured only while an update is pending and nothing changed since the prompt. |  | TTRDM-REQ-F-049, TTRDM-REQ-F-050 |
| Save description? | dialog | Old and new description; Save / Cancel |  |  | TTRDM-REQ-F-045 |
| Delete transaction type? | dialog | Names the type; Delete / Cancel; a type other records still use cannot be deleted and the dialog says so | Delete is carried out only while a delete is pending and the filters and row are unchanged since it was asked. |  |  |


## Data models

#### TRANSACTION_TYPE

Table of COTRTLIC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTLIC): see data-contracts.md.
- COTTL01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RPY (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RWY (working storage of COTRTLIC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTLIC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTLIC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTLIC): see data-contracts.md.
- CVACT02Y (working storage of COTRTLIC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTLIC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-040 | Capture filters, actions and edited descriptions | design note | WHEN the user submits the transaction type list screen, THE Transaction Type List SHALL capture the type code and description filters and, for each of the 7 rows, the action and type code. A row description of '*' or blank is treated as not supplied; any other description is taken with surrounding spaces trimmed. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:930-953, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:55, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60 |
| TTRDM-BR-041 | Interpret row description entries | design note | WHEN the operator submits the transaction type list, THE Transaction Type List SHALL read each of the 7 screen rows' action and type code, and take the row's description with surrounding spaces trimmed, treating a description of '*' or all spaces as not supplied. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:940-953, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:55, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60 |
| TTRDM-BR-042 | Count requested row actions | business rule | WHEN the list screen is submitted and either the type code filter or the description filter has changed, THE transaction type list SHALL clear all row action selections without checking them. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1052, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:180-207, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:257-260, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1076 |
| TTRDM-BR-043 | Drop selections when filters change | business rule | WHEN a filter is changed and an action code ('D' or 'U') is entered on a row in the same submission, THE transaction type list SHALL keep that action code on the same screen line of the newly read list, without showing the delete or update confirmation message. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:498-502, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:960-976, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1047, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1125-1137 |
| TTRDM-BR-044 | Count requested row actions | design note | WHEN the filters are unchanged, THE transaction type list SHALL count the rows marked 'D' (delete), 'U' (update) and blank, treating every non-blank row as a requested action (7 minus the blank rows), and remember the topmost row marked 'D' or 'U' as the selected row. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1052, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:180-207, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:257-260, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1076 |
| TTRDM-BR-045 | Detect change of selected row | design note | WHEN the row carrying an action code differs from the row recorded at the previous submission, THE transaction type list SHALL record the new row as the selected row and treat the selection as changed; otherwise it SHALL treat the selection as unchanged. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1042-1047, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:794-806 |
| TTRDM-BR-046 | Reject invalid row action code | business rule | WHEN any row's action is other than 'D', 'U' or blank, THE transaction type list SHALL reject the input with 'Action code selected is invalid', highlight that row's action field in red, and neither delete nor update anything. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1052, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:180-207, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:257-260, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1076 |
| TTRDM-BR-047 | Reject multiple row actions | business rule | WHEN 2 to 7 rows carry an action code, THE transaction type list SHALL reject the input with 'Please select only 1 action' (this message replaces the invalid-code message), highlight every such row in red, and neither delete nor update anything. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1052, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:180-207, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:257-260, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1076 |
| TTRDM-BR-048 | Validate row action codes | business rule | WHEN a row is marked 'U', THE transaction type list SHALL check that row's new description before the update can go ahead. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:982-1052, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:180-207, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:257-260, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1076 |
| TTRDM-BR-049 | Check description for update selections | business rule | WHEN a row on the transaction type list is marked 'U' and the search filters were not changed, THE transaction type list screen SHALL check the row's new description; a row marked 'D' or left blank gets no description check. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:991-994, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1017-1040, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:940-953, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1090 |
| TTRDM-BR-050 | Detect unchanged update description | business rule | WHEN the new description of a 'U' row equals the stored description apart from upper/lower case and leading or trailing spaces, THE transaction type list screen SHALL show 'No change detected with respect to database values.' and make no other description checks. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:991-994, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1017-1040, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:940-953, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1090 |
| TTRDM-BR-051 | Require updated description | business rule | WHEN the new description of a 'U' row is blank or '*', THE transaction type list screen SHALL reject it with 'Transaction Desc must be supplied.', unless an earlier message is already set. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:991-994, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1017-1040, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:940-953, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1090 |
| TTRDM-BR-052 | Restrict description to letters and digits | business rule | WHEN the new description of a 'U' row contains anything other than letters, digits and spaces, THE transaction type list screen SHALL reject it with 'Transaction Desc can have numbers or alphabets only.', unless an earlier message is already set. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:991-994, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1017-1040, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:940-953, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1090 |
| TTRDM-BR-053 | Present update request for confirmation | business rule | WHEN the user presses Enter with exactly one row marked 'U' and no other action selected, THE Transaction Type List screen SHALL re-read and redisplay the current page with that row's description open for editing and the update pending, without saving anything. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-054 | Prompt update confirmation | formatting | WHEN Enter is pressed with exactly one valid update selected, the type and description filters are unchanged and no other message is already set, THE Transaction Type List screen SHALL show the message 'Update HIGHLIGHTED row. Press F10 to save'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-055 | Show operator's pending edited description | formatting | WHEN a listed row is the only row marked 'U' for update, no row has an invalid action, and the operator changed its description to something not blank, THE Transaction Type List SHALL show the operator's entered description in that row, even if it failed the letters-and-numbers check. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1404-1419, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1090, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:133-140, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1207-1231 |
| TTRDM-BR-056 | Show stored description for other rows | formatting | WHEN a listed row is not the single valid 'U' update selection, or it is but its description was not changed (ignoring upper/lower case and surrounding spaces), THE Transaction Type List SHALL show the stored description for that row. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1404-1425, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1060-1076 |
| TTRDM-BR-057 | Downgrade confirmation when criteria changed | business rule | WHEN the user presses F10 and no delete or update is awaiting confirmation, THE transaction type list SHALL treat the key as Enter. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1042-1047, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:794-806 |
| TTRDM-BR-058 | Downgrade confirmation when criteria changed | business rule | WHEN the user presses F10 while a delete or update awaits confirmation, but the type code filter, the description filter or the selected row has changed since the prompt, THE transaction type list SHALL treat the key as Enter and apply no delete or update. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1042-1047, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:794-806 |
| TTRDM-BR-059 | F10 confirmation is only honoured if nothing changed since the prompt | formatting | WHEN F10 is treated as Enter after the action code was moved to another row and the filters are unchanged, THE transaction type list SHALL ask for confirmation of the action on the newly selected row. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1042-1047, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:794-806 |
| TTRDM-BR-060 | Block delete with dependent records | error handling | IF the transaction type still has dependent child records, THEN THE Transaction Type Maintenance SHALL keep the delete pending and report 'Please delete associated child records first:' | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1914-1915,1917-1923,1925, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1907-1935 |

### Worked examples

- TTRDM-BR-040: Row 2 description = '*' → Row 2 is treated as having no new description.
- TTRDM-BR-041: Row description = * → The description counts as not supplied (empty).
- TTRDM-BR-042: Row 1 action = D; Type code filter = changed from blank to 05 → The selection on row 1 is dropped and no action is checked or carried out.
- TTRDM-BR-043: Action code on line 3 = D; Type code filter = changed from (blank) to 02 → The list is re-read with filter 02; 'D' still shows on line 3 next to whatever type is now there, and the message 'Delete HIGHLIGHTED row ? Press F10 to confirm' is not shown.
- TTRDM-BR-044: Row 3 action = U; Other rows = blank → One action is requested (an update) and row 3 is the selected row.
- TTRDM-BR-045: Previously selected line = 3; Line with action code now = 5 → The selection is marked changed and line 5 is remembered.
- TTRDM-BR-045: Previously selected line = 3; Line with action code now = 3 → The selection is marked unchanged.
- TTRDM-BR-046: Row 2 action = X; Other rows = blank → The message 'Action code selected is invalid' is shown, row 2 is red, nothing changes.
- TTRDM-BR-047: Row 1 action = D; Row 4 action = U → The message 'Please select only 1 action' is shown, rows 1 and 4 are red, nothing is deleted or updated.
- TTRDM-BR-047: Row 1 action = D; Row 2 action = X → The message 'Please select only 1 action' is shown and rows 1 and 2 are red.
- TTRDM-BR-048: Row 3 action = U; Row 3 description = unchanged from the database → The message 'No change detected with respect to database values.' is set.
- TTRDM-BR-049: Row 01 action = U; New description = Purchase Retail → The description is checked and passes; the row is highlighted for saving with F10
- TTRDM-BR-049: Row 01 action = D → No description check is made for the row
- TTRDM-BR-050: Stored description = Purchase; New description = PURCHASE → 'No change detected with respect to database values.'
- TTRDM-BR-050: Stored description = Purchase; New description = Purchase Retail → Treated as a change; the other description checks run
- TTRDM-BR-052: New description = Purchase Retail 2 → Accepted
- TTRDM-BR-054: Row selection = U on one row; Filters = unchanged; Key pressed = Enter → The screen shows 'Update HIGHLIGHTED row. Press F10 to save'.
- TTRDM-BR-054: Row selection = U on one row; Type filter = changed from blank to 05; Key pressed = Enter → The update prompt is not shown.
- TTRDM-BR-056: Row 1 action = U; Row 2 action = D → More than one action is selected, so each row shows its stored description.
- TTRDM-BR-057: Pending confirmation = none; Key pressed = F10 → The screen is processed as Enter; nothing is deleted or updated.
- TTRDM-BR-058: Pending confirmation = delete on line 3; Action code = 'D' moved to line 5; Key pressed = F10 → No delete occurs; the request is processed as Enter.
- TTRDM-BR-058: Pending confirmation = delete on line 3; Filters and selected line = unchanged; Key pressed = F10 → The delete is carried out.
- TTRDM-BR-059: Action code = 'D' on line 5; Filters = unchanged → Line 5 is highlighted with the message 'Delete HIGHLIGHTED row ? Press F10 to confirm'.
- TTRDM-BR-059: Action code = 'U' on line 5; Filters = unchanged → The message 'Update HIGHLIGHTED row. Press F10 to save' is shown.
- TTRDM-BR-060: Selected transaction type = '01' with rows in TRANSACTION_TYPE_CATEGORY; Action = 'D', then PF10 to confirm → Db2 refuses the delete (SQLCODE -532). The row stays marked for delete and the screen shows 'Please delete associated child records first:' followed by the SQLCODE and the Db2 message.
- TTRDM-BR-060: Selected transaction type = '09' with no category rows; Action = 'D', then PF10 to confirm → The delete succeeds and is committed (SYNCPOINT), and the delete-success message is shown.

## Decision tables

#### Row action selection on Enter

| Filters changed | Invalid action code on any row | Rows carrying an action code | Selection result | Rule |
|---|---|---|---|---|
| Yes | - | - | Clear all row action selections without checking them | TTRDM-BR-042 |
| Yes | - | 1 ('D' or 'U') | Keep action code on the same screen line of the newly read list; no confirmation message | TTRDM-BR-043 |
| No | Yes | - | Reject with 'Action code selected is invalid'; row highlighted red; no delete or update | TTRDM-BR-046 |
| No | - | 2 to 7 | Reject with 'Please select only 1 action'; rows highlighted red; no delete or update | TTRDM-BR-047 |
| No | No | 1 ('U') | Redisplay page with description open for editing, update pending; show 'Update HIGHLIGHTED row. Press F10 to save' | TTRDM-BR-054 |
| No | No | 1 ('D') | **Gap:** No rule says what the list shows or prompts when exactly one row is marked 'D' with unchanged filters. | |
| Yes | - | 1 ('D' or 'U') | **Gap:** R37 clears all row action selections while R58 keeps the action code on the same screen line; an expert should confirm which applies. | |

#### New description check for a 'U' row

| Equals stored description (ignoring case and surrounding spaces) | Blank or '*' | Only letters, digits and spaces | Description check result | Rule |
|---|---|---|---|---|
| Yes | - | - | Show 'No change detected with respect to database values.'; no other checks | TTRDM-BR-050 |
| No | Yes | - | Reject with 'Transaction Desc must be supplied.' unless an earlier message is set | TTRDM-BR-051 |
| No | No | No | Reject with 'Transaction Desc can have numbers or alphabets only.' unless an earlier message is set | TTRDM-BR-052 |
| No | No | Yes | **Gap:** No rule states that a changed, letters-and-digits description passes the check; only the confirmation prompt for a valid update (R60) implies it. | |

#### F10 confirmation handling

| Delete or update awaiting confirmation | Filters or selected row changed since prompt | Filters unchanged and action moved to another row | F10 result | Rule |
|---|---|---|---|---|
| No | - | - | Treat F10 as Enter | TTRDM-BR-057 |
| Yes | Yes | - | Treat F10 as Enter; apply no delete or update | TTRDM-BR-058 |
| Yes | Yes | Yes | Ask for confirmation of the action on the newly selected row | TTRDM-BR-059 |
| Yes | No | - | **Gap:** No rule says that the pending update or delete is saved, or what message follows, when F10 is pressed and nothing changed since the prompt (apart from a delete with child records being kept pending, R13). | |


## Design notes

- TTRDM-BR-040: The list's submit request carries the two filters and, for each listed row, its type code, action and edited description; the service trims descriptions and treats '*' or blank as absent before any check.
- TTRDM-BR-041: Same input normalisation as the list submit: one shared function trims each row's description and maps '*' or all spaces to 'not supplied', so every check sees the same value.
- TTRDM-BR-044: Selection checking is a small pure function over the submitted rows: it counts 'D', 'U', blank and other actions and returns the topmost 'D' or 'U' row as the selected row; it runs only when the filters are unchanged.
- TTRDM-BR-045: Keep the selected row's type code (not its screen position) in the pending-action state returned to the client, and compare it on the next submit; a different row means the selection changed and any confirmation is not honoured.

## Open questions

- SME-185: The error message for the transaction-type code filter says it must be a 2-digit number, but the system only checks that it is a number. Should the new system also require exactly 2 digits? (Business analyst) On TTRDM-BR-040, TTRDM-BR-047, TTRDM-BR-048, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052, TTRDM-BR-045, TTRDM-BR-043.
- SME-186: In transaction-type maintenance, a successful description update is saved for good. Should a confirmed delete also be saved for good, and when an update or delete fails, should any partial changes be undone? (Data architect) On TTRDM-BR-060, TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-058, TTRDM-BR-053, TTRDM-BR-054.
- SME-187: On the transaction-type maintenance list, PF3 restarts the list when the user arrives from the add/update screen, but it also exits to the previous screen. When both could apply, which should happen? (Business analyst) On TTRDM-BR-041, TTRDM-BR-044, TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052.
- SME-188: When no transaction types match the filters entered, should the system show a message, and if so, what should it say? (Business analyst) On TTRDM-BR-041, TTRDM-BR-044, TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052.
- SME-189: When reading the transaction-type data fails, what diagnostic message should be shown, and to whom? (Application architect) On TTRDM-BR-041, TTRDM-BR-044, TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052.
- SME-193: After the user is asked to confirm an update or delete, should changing the action on the same row (update to delete), or moving to another page and selecting the same row position, require a new confirmation? Today neither change is detected. (Business owner) On TTRDM-BR-059.
- DEF-026: Is this intended? The 'No change detected with respect to database values.' result does not flag the input as in error. The row is still marked as waiting for an update, so pressing F10 runs the database update with the unchanged description. (Subject-matter expert) On TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052.
- DEF-067: Is this intended? The check meant to drop row selections when a filter changes tests the filter-changed flags before this submission sets them, so it never fires. The 'D' or 'U' stays on the same line of the re-filtered list, and the pending-action flag is set for it. If the user then presses F10, the filters and the selected line are unchanged, so the record now shown on that line is deleted or updated, not the one the user originally marked. (Subject-matter expert) On TTRDM-BR-043.
- DEF-068: Is this intended? The saved description is trimmed, but its stored length is set to the full 50-character size of the screen field rather than the trimmed length. The description is therefore saved padded with trailing spaces. (Subject-matter expert) On TTRDM-BR-053, TTRDM-BR-054.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (29 in all).
