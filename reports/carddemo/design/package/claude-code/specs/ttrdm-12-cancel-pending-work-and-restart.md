# Cancel pending work and restart (TTRDM-C12)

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

## Screens and components

### Transaction type (S-TRAN-TYPE-EDIT)

Look up a transaction type by code to change its description or delete it; add it when the code is new.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-EDIT`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find | button |  | Unknown code: 'No record found for this key in database'; the page then offers to add it. |  |  |
| Cancel | button | Drops the pending change or delete and shows the stored values |  |  |  |
| Page message | message | Information and errors saying what to fix | Only the actions enabled for the current step work; any other key processes nothing and the page says 'Invalid key pressed'. |  |  |

Also in its journeys, with nothing of this capability: Transaction types (S-TRAN-TYPE-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-140 Cancel pending change or delete: an exit key.
- TTRDM-BR-143 Cancel pending change or delete: an exit key.
- TTRDM-BR-144 Restart after completed or cancelled work: an exit key.
- TTRDM-BR-146 Restart after completed or cancelled work: an unsupported key.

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
| TTRDM-BR-140 | Cancel pending change or delete | legacy interaction | WHEN the user presses F12 while validated changes to an existing transaction type are waiting for F5 confirmation (state 'N'), THE Transaction Type Maintenance SHALL discard the changes, show 'Update was cancelled', redisplay the stored code and description, and leave the description open for editing. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010 |
| TTRDM-BR-141 | Look up transaction type on search | business rule | WHEN the user presses F12 while a validated change awaits saving (state 'N') or a delete awaits confirmation, THE Transaction Type Maintenance screen SHALL discard the pending action, re-read the transaction type and show it as held in the table (state 'S'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |
| TTRDM-BR-142 | Cancel pending change or delete | business rule | WHEN the user presses F12 while a new transaction type (one not found in the table) is waiting for F5 confirmation, THE Transaction Type Maintenance SHALL show 'Update was cancelled', clear the fields and prompt 'Enter transaction type to be maintained' with the code open for entry. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010 |
| TTRDM-BR-143 | Cancel pending change or delete | legacy interaction | WHEN the user presses F12 at the delete confirmation (state '9'), THE Transaction Type Maintenance SHALL not delete the record, show 'Delete was cancelled', and return to an empty search screen prompting 'Enter transaction type to be maintained'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010 |
| TTRDM-BR-144 | Restart after completed or cancelled work | legacy interaction | WHEN the user presses F12 while a record is shown (state 'S'), after a code was not found (state 'X'), or while entering a new transaction type (state 'R'), THE Transaction Type Maintenance SHALL discard anything typed and return to an empty search screen prompting 'Enter transaction type to be maintained'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010 |
| TTRDM-BR-145 | Look up transaction type on search | business rule | WHEN F12 is pressed and the entered code is not marked valid, THE Transaction Type Maintenance screen SHALL cancel a pending delete with 'Delete was cancelled' and return to the search step, cancel a pending save with 'Update was cancelled' (state 'B'), and otherwise return to the search step. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |
| TTRDM-BR-146 | Restart after completed or cancelled work | legacy interaction | WHEN the previous step ended with an update saved ('C'), an update that failed ('L' or 'F'), a delete done ('7') or failed ('6'), or a cancelled new entry with no stored record ('B'), THE Transaction Type Maintenance SHALL treat the next key other than F3 as a fresh start and show the empty search screen. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010 |

### Worked examples

- TTRDM-BR-144: Code searched = '42' (not found); Step = 'Press F05 to add. F12 to cancel'; Key pressed = F12 → Empty search screen with 'Enter transaction type to be maintained'.
- TTRDM-BR-145: State = N (changes validated); Code validity flag = not valid; Key pressed = F12 → Message 'Update was cancelled', state 'B'.
- TTRDM-BR-145: State = delete awaiting confirmation; Code validity flag = not valid; Key pressed = F12 → Message 'Delete was cancelled'; screen returns to asking for a transaction type.
- TTRDM-BR-146: Previous result = 'Changes committed to database'; Key pressed = Enter → Empty search screen with 'Enter transaction type to be maintained'.
- TTRDM-BR-146: Previous result = 'Delete successful.'; Key pressed = F4 → Empty search screen with 'Enter transaction type to be maintained'; no 'Invalid key pressed' message.

## Decision tables

#### Effect of F12 by current step

| Current state | Transaction type stored in table | Entered code marked valid | F12 effect | Rule |
|---|---|---|---|---|
| 'N' (changes await confirmation) | Yes | Yes | Changes discarded, 'Update was cancelled', stored code and description redisplayed, description open for editing | TTRDM-BR-140 |
| 'N' (changes await confirmation) | Yes | Yes | Pending action discarded, transaction type re-read and shown as held (state 'S') | TTRDM-BR-141 |
| 'N' (changes await confirmation) | No | any | 'Update was cancelled', fields cleared, prompt 'Enter transaction type to be maintained' | TTRDM-BR-142 |
| 'N' (changes await confirmation) | any | No | 'Update was cancelled' (state 'B') | TTRDM-BR-145 |
| '9' (delete confirmation) | Yes | Yes | Not deleted, 'Delete was cancelled', empty search screen | TTRDM-BR-143 |
| '9' (delete confirmation) | Yes | Yes | Pending delete discarded, transaction type re-read and shown (state 'S') | TTRDM-BR-141 |
| '9' (delete confirmation) | any | No | 'Delete was cancelled', return to search step | TTRDM-BR-145 |
| 'S', 'X' or 'R' | any | any | Anything typed discarded, empty search screen prompting 'Enter transaction type to be maintained' | TTRDM-BR-144 |
| '9' (delete confirmation) | Yes | Yes | **Gap:** R18 returns to an empty search screen while R25 re-reads the type and shows it in state 'S'; an expert must say which applies. | |
| 'N' (changes await confirmation) | Yes | Yes | **Gap:** R16 and R25 both apply; R25 says state 'S' and re-read, R16 says 'Update was cancelled' with description open for editing — confirm they describe one outcome. | |


## Design notes

None.

## Open questions

- SME-195: When a transaction type is edited and the description is missing or contains characters other than letters and numbers, what message should the operator see? (Business analyst) On TTRDM-BR-146.
- SME-196: On the transaction type maintenance screen, two change outcomes ('L' and 'F') are both labelled only as "changes failed". What different business situations do they represent, and should the new system tell them apart? (Business analyst) On TTRDM-BR-146.
- SME-197: When looking up a transaction type fails for a reason other than "found" or "not found" (for example, a system error), what should the operator see and be able to do? (Business analyst) On TTRDM-BR-146, TTRDM-BR-145.
- SME-204: When an operator cancels (F12) a pending transaction type change, should the system re-read the stored record, or just restore the values that were on screen before the change? (Business owner) On TTRDM-BR-144.
- DEF-071: Is this intended? The found flag is never cleared before a lookup: on F12 from a pending save or delete it is forced on before the re-read, so a type deleted meanwhile or a failed read still shows state 'S'; on Enter a database error leaves state 'X' and offers 'Press F05 to add. F12 to cancel' as if the type were simply missing. (Subject-matter expert) On TTRDM-BR-145.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).
