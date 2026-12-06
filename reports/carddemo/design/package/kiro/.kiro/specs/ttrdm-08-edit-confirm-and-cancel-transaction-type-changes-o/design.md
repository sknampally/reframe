# Design: Edit, confirm and cancel transaction type changes on the maintenance screen (TTRDM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

On the maintenance screen, an administrator edits a fetched transaction type. The change is checked and must be explicitly saved or cancelled. The screen shows either what the administrator typed or what is stored, depending on the step. It must never offer to save an unchanged or invalid entry, and a cancel must restore the stored values.

Runs as online. Journeys: J17.

## Screens and components

### Transaction type (S-TRAN-TYPE-EDIT)

Look up a transaction type by code to change its description or delete it; add it when the code is new.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-EDIT`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Transaction type | page |  |  |  |  |
| Description | text | Up to 50 characters | Required: 'Transaction Desc must be supplied.' Letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.' Unchanged: 'No change detected with respect to database values.' |  | TTRDM-REQ-F-094, TTRDM-REQ-F-096 |
| Save | button | Saves the change, or adds the type when the code is new; enabled only when validated changes await saving or the code was not found |  |  |  |

Also in its journeys, with nothing of this capability: Transaction types (S-TRAN-TYPE-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-114 Route request by key and update state: an exit key.

## Data models

#### CSMSG02Y

File record of COTRTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### TRANSACTION_TYPE

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

#### TRANSACTION_TYPE_CATEGORY

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYCAT.ddl`.

Table `TRANSACTION_TYPE_CATEGORY`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRC_TYPE_CODE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TRC_TYPE_CATEGORY | primary | CHAR(4) NOT NULL | text, 4 characters | string | VARCHAR(4) |  |
| TRC_CAT_DATA |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRCAT, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTUPC): see data-contracts.md.
- COTTL01Y (working storage of COTRTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTUPC): see data-contracts.md.
- CSSETATY (working storage of COTRTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COTRTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-102 | Process operator entries | design note | WHEN the key pressed is valid for the current step and it is not an exit (F3), a first entry, a delete (F4), an add or save (F5) or a cancel (F12) handled on its own, THE Transaction Type Maintenance SHALL read the entered code and description, stage and validate them, decide the next step and redisplay the screen. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:548-556, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:625-636 |
| TTRDM-BR-103 | Route request by key and update state | design note | WHEN a valid key is pressed and none of exit, fresh start, delete, add, save or cancel applies, THE Transaction Type Maintenance SHALL read the screen, check the input, decide the next step and show the screen again. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:548-555, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:988-1008, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1221-1228 |
| TTRDM-BR-104 | Stop editing when no changes or already confirmed | business rule | WHEN the search code is valid and the entered code and description match the fetched ones, ignoring upper/lower case and leading or trailing spaces, THE Transaction Type Maintenance SHALL skip the description check, leave the step unchanged and show 'No change detected with respect to values fetched.' | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-714, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-751, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-803, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1060-1061 |
| TTRDM-BR-105 | Detect changes against original values | business rule | WHEN the code and the description entered match the stored values once surrounding spaces and letter case are ignored, and no other message is already set, THE Transaction Type Maintenance SHALL show 'No change detected with respect to values fetched.', offer no save, and keep showing the record. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-816, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:179-180, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030 |
| TTRDM-BR-106 | Detect changes against original values | business rule | WHEN the code or the description entered differs from the stored values after ignoring surrounding spaces and letter case, and no other message is already set, THE Transaction Type Maintenance SHALL treat it as a change and go on to validate the description before offering the F5 save. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-816, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:179-180, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030 |
| TTRDM-BR-107 | Require alphanumeric text value | business rule | WHEN the user changes a transaction type's description and leaves it blank (or enters only '*'), THE Transaction Type Maintenance screen SHALL reject it with 'Transaction Desc must be supplied.' (unless another message is already pending), mark the description red with '*', and keep the changes not accepted (state 'E'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:678-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:849-905, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:230-237 |
| TTRDM-BR-108 | Keep edit-error states and reopen backed-out edits | business rule | WHEN the step is changes not OK ('E') after the inputs are processed, THE Transaction Type Maintenance SHALL keep that step so the operator can correct the details. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1035-1047, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:746-753, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:728-731 |
| TTRDM-BR-109 | Keep screen for edit errors or pending confirmation | business rule | WHEN entered changes to a transaction type fail validation ('E'), THE Transaction Type Maintenance SHALL keep the details as entered on screen with the prompt 'Update transaction type details shown.' so the user can correct them. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1035-1036, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1060-1061, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:746-753, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:772-776 |
| TTRDM-BR-110 | Keep edit-error states and reopen backed-out edits | business rule | WHEN the step is changes backed out ('B') and the operator presses Enter without changing the fetched values, THE Transaction Type Maintenance SHALL move the step to changes not OK ('E'). | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1035-1047, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:746-753, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:728-731 |
| TTRDM-BR-111 | Stop editing when no changes or already confirmed | business rule | WHEN the step is changes validated awaiting confirmation ('N') and the operator presses Enter, THE Transaction Type Maintenance SHALL not re-check the code or description and SHALL keep the step awaiting confirmation. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-714, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-751, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-803, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1060-1061 |
| TTRDM-BR-112 | Keep screen for edit errors or pending confirmation | business rule | WHEN validated changes are waiting for the user to press F5 ('N') and the user presses Enter, THE Transaction Type Maintenance SHALL keep waiting and show the entered details again with 'Changes validated.Press F5 to save'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1035-1036, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1060-1061, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:746-753, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:772-776 |
| TTRDM-BR-113 | Route request by key and update state | business rule | WHEN the user presses F12 while validated changes await F5 ('N'), THE Transaction Type Maintenance SHALL cancel the update without reading the screen, show 'Update was cancelled', restore the stored values and prompt 'Update transaction type details shown.'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:548-555, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:988-1008, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1221-1228 |
| TTRDM-BR-114 | Route request by key and update state | legacy interaction | WHEN the user presses F12 while a delete awaits F4 confirmation ('9'), THE Transaction Type Maintenance SHALL cancel the delete, show 'Delete was cancelled' and return to an empty search screen with 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:548-555, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:988-1008, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1221-1228 |
| TTRDM-BR-115 | Inform user of update lock failure | error handling | WHEN saving confirmed changes fails because the database record could not be locked (SQLCODE -911), THE Transaction Type Maintenance screen SHALL show the information message 'Changes unsuccessful' and the error 'Could not lock record for update'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1241-1242, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1561-1566, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1580-1582, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520 |
| TTRDM-BR-116 | Prompt to update shown details | formatting | WHEN the maintenance step is changes backed out ('B') for a record that was fetched, or changes not OK ('E'), THE Transaction Type Maintenance screen SHALL show the information message 'Update transaction type details shown.' | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1221-1228, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:155-156, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1003-1005 |
| TTRDM-BR-117 | Default to search prompt when no message | formatting | WHEN the screen is redisplayed and the maintenance step matches none of the steps that set their own information message (in practice, a delete blocked by dependent records, which leaves the step at start-delete '8'), THE Transaction Type Maintenance screen SHALL show the information message 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1210-1247, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:142-148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-489 |
| TTRDM-BR-118 | Show entered values during edits or creation | formatting | WHEN the screen is redisplayed after first entry and the step is changes not OK ('E'), awaiting confirmation ('N'), save failed ('L' or 'F'), not found ('X'), create new record ('R') or saved ('C'), THE Transaction Type Maintenance screen SHALL show the code and description as the operator entered them. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1157-1164, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1197-1201, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:728-731 |
| TTRDM-BR-119 | Show stored values for viewed or deleting record | formatting | WHEN the maintenance screen is shown again while a record is displayed ('S'), a delete awaits confirmation ('9'), a delete has just succeeded ('7') or failed ('6'), or a pending update was cancelled ('B'), THE Transaction Type Maintenance screen SHALL show the type code and description as last read from the database, discarding any typed changes. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1142-1156, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1185-1191, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:298-327, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498 |
| TTRDM-BR-120 | Default to stored values for other states | formatting | WHEN the screen is redisplayed after first entry and the maintenance step is none of the explicitly handled steps (in practice start-delete '8', left when a delete is blocked by dependent records), THE Transaction Type Maintenance screen SHALL show the code and description as originally fetched. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1165-1168, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1185-1191, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1638-1649 |

### Worked examples

- TTRDM-BR-102: Key = Enter; Step = details shown ('S'); Description = changed text → The inputs are validated and the screen is redisplayed with 'Changes validated.Press F5 to save'
- TTRDM-BR-103: key = Enter; typed type code = '01' → Type '01' is checked and looked up, and the result is shown.
- TTRDM-BR-104: Fetched description = Purchase; Entered description = PURCHASE; Code = 01 (unchanged) → No validation; message 'No change detected with respect to values fetched.'
- TTRDM-BR-108: Description = Cash@Advance → Step stays 'E' with 'Update transaction type details shown.'
- TTRDM-BR-109: typed description = blank; key = Enter → The screen stays on the record with the entered values and 'Update transaction type details shown.'.
- TTRDM-BR-110: Step = 'B' after F12 on a validated change; Key = Enter → Step becomes 'E'; message 'Update transaction type details shown.'
- TTRDM-BR-111: Step = 'N'; Key = Enter → Screen stays with 'Changes validated.Press F5 to save'
- TTRDM-BR-112: screen message = 'Changes validated.Press F5 to save'; key = Enter → Nothing is saved; the same message and values are shown again.
- TTRDM-BR-113: screen message = 'Changes validated.Press F5 to save'; key = F12 → Nothing is saved; 'Update was cancelled' is shown with the stored description.
- TTRDM-BR-114: screen message = 'Delete this record ? Press F4 to confirm'; key = F12 → The record is kept; 'Delete was cancelled' is shown on an empty search screen.
- TTRDM-BR-115: key = F5 after 'Changes validated.Press F5 to save'; database result = SQLCODE -911 (record locked) → The screen shows 'Changes unsuccessful' and 'Could not lock record for update'.
- TTRDM-BR-116: Step = 'E' (description failed validation) → Message 'Update transaction type details shown.'
- TTRDM-BR-116: Step = 'B' after F12 on a validated change of type '01' → Message 'Update transaction type details shown.'
- TTRDM-BR-117: Action = F4 to confirm delete of type '01'; Database result = SQLCODE -532 (child records exist) → The screen shows 'Enter transaction type to be maintained' as the information message, with the error 'Please delete associated child records first:...'
- TTRDM-BR-118: Step = 'C' → Screen shows the saved values with 'Changes committed to database'

## Decision tables

#### Code and description shown by maintenance step

| Maintenance step | Code and description shown | Rule |
|---|---|---|
| first entry | Blank |  |
| no record fetched (after first display) | Empty, ready for a new code |  |
| 'E', 'N', 'L', 'F', 'X', 'R' or 'C' | As the operator entered them | TTRDM-BR-118 |
| 'S', '9', '7', '6' or 'B' (pending update cancelled) | As last read from the database, typed changes discarded | TTRDM-BR-119 |
| any other step (in practice '8') | As originally fetched | TTRDM-BR-120 |

#### F12 by maintenance step

| Maintenance step when F12 pressed | Result | Rule |
|---|---|---|
| 'S', 'X' or 'R' | Return to empty search screen |  |
| 'N' | Update cancelled; 'Update was cancelled'; stored values restored; 'Update transaction type details shown.' | TTRDM-BR-113 |
| '9' | Delete cancelled; 'Delete was cancelled'; empty search screen with 'Enter transaction type to be maintained' | TTRDM-BR-114 |
| 'E' | **Gap:** No rule says what F12 does while changes are not OK. | |
| '8' | **Gap:** No rule says what F12 does after a delete blocked by dependent records. | |

#### Entered changes compared with fetched values

| Entered code and description match fetched (ignoring case and surrounding spaces) | Description blank or '*' | Result | Rule |
|---|---|---|---|
| yes | - | 'No change detected with respect to values fetched.'; no save offered; step unchanged | TTRDM-BR-105 |
| no | yes | 'Transaction Desc must be supplied.'; description red with '*'; step 'E' | TTRDM-BR-107 |
| no | no | Treated as a change; description validated before offering F5 save | TTRDM-BR-106 |
| no | no | **Gap:** No rule states any description check beyond 'must be supplied' before the step moves to awaiting confirmation ('N'). | |


## Design notes

- TTRDM-BR-102: Model the maintenance screen as an explicit state machine (search, shown, not found, new entry, changes not OK, awaiting confirmation, saved, save failed, delete pending, deleted, delete failed); the default submit action normalises and validates the entered values and returns the next state with the values to display.
- TTRDM-BR-103: Same handler as the default submit: exit, delete, add/save and cancel are their own endpoints or actions, and every other submission goes through one validate-and-transition operation.

## Open questions

- SME-195: When a transaction type is edited and the description is missing or contains characters other than letters and numbers, what message should the operator see? (Business analyst) On TTRDM-BR-111, TTRDM-BR-114, TTRDM-BR-112, TTRDM-BR-106, TTRDM-BR-107.
- SME-196: On the transaction type maintenance screen, two change outcomes ('L' and 'F') are both labelled only as "changes failed". What different business situations do they represent, and should the new system tell them apart? (Business analyst) On TTRDM-BR-111, TTRDM-BR-114, TTRDM-BR-112, TTRDM-BR-106, TTRDM-BR-107.
- SME-197: When looking up a transaction type fails for a reason other than "found" or "not found" (for example, a system error), what should the operator see and be able to do? (Business analyst) On TTRDM-BR-117.
- SME-198: When saving a change to a transaction type, when should the operator see "Update of record failed" and when should they be told someone else changed the record first? How should that conflict be detected, and what exact wording should the second message use? (Business analyst) On TTRDM-BR-115.
- SME-199: When a transaction type description is saved, the stored length is the full width of the field rather than the length of the text entered. Is this intended, or should the stored length match the actual text? (Data owner) On TTRDM-BR-115.
- SME-201: If the transaction type maintenance screen finds itself in an unexpected state, should the new system stop with a diagnostic message or return the operator to the search screen? (Business analyst) On TTRDM-BR-120, TTRDM-BR-118, TTRDM-BR-119.
- DEF-028: Confirm this is deliberate: A description change that only alters letter case or surrounding spaces (e.g. 'Purchase' to 'PURCHASE') is reported as no change and can never be saved. (Subject-matter expert) On TTRDM-BR-106.
- DEF-142: Is this intended? When a delete is refused because dependent records exist (SQLCODE -532), the step is left at start-delete '8' instead of delete-failed, so the screen prompts for a new search while still showing the old record, and a later Enter can fall into the 'UNEXPECTED DATA SCENARIO' abend in the decide-action step. (Subject-matter expert) On TTRDM-BR-117.
- DEF-144: Is this intended? The invalid-search-key step ('K') is set and immediately overwritten by not fetched in the same field, so the dedicated handling for invalid keys in decide-action, screen values and messages never takes effect. (Subject-matter expert) On TTRDM-BR-110.
- DEF-146: Is this intended? A delete blocked by dependent records (SQLCODE -532) leaves the step at '8' instead of delete-failed ('6'), unlike the other delete failure branch, so the screen falls through to default handling. (Subject-matter expert) On TTRDM-BR-120.
- DEF-149: Is this intended? An invalid search key sets the invalid-search-key state ('K') and then immediately overwrites it with 'not fetched', so every action and message tied to 'K' never applies. (Subject-matter expert) On TTRDM-BR-112.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (19 in all).