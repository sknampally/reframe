# Design: Update or delete a transaction type from the list (TTRDM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

From the transaction type list, an administrator marks one row for update ('U') or delete ('D') and must confirm it before anything changes. The new description is checked first. Nothing may be changed on the wrong row: a confirmation counts only for the row and filters it was asked for, and only one row may be selected at a time.

Runs as online. Journeys: J16.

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