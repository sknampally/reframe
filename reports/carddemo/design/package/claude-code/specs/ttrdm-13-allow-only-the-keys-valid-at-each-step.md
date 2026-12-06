# Allow only the keys valid at each step (TTRDM-C13)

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

## Screens and components

### Transaction type (S-TRAN-TYPE-EDIT)

Look up a transaction type by code to change its description or delete it; add it when the code is new.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-EDIT`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save | button | Saves the change, or adds the type when the code is new; enabled only when validated changes await saving or the code was not found |  |  | TTRDM-REQ-F-134 |
| Delete | button | Enabled only while a stored type is shown; asks to confirm |  |  |  |
| Cancel | button | Drops the pending change or delete and shows the stored values |  |  | TTRDM-REQ-F-135 |
| Back to transaction types | link |  |  | S-TRAN-TYPE-LIST | TTRDM-REQ-F-133 |
| Page message | message | Information and errors saying what to fix | Only the actions enabled for the current step work; any other key processes nothing and the page says 'Invalid key pressed'. |  | TTRDM-REQ-F-136 |

Also in its journeys, with nothing of this capability: Transaction types (S-TRAN-TYPE-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-150 Redisplay screen for invalid key: an unsupported key.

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
| TTRDM-BR-147 | Flag keys invalid for current state | business rule | THE Transaction Type Maintenance SHALL accept F3 at any step, Enter at any step except the delete confirmation, and F4 only when a record is shown or at the delete confirmation. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:193-194, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:307-313, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-419 |
| TTRDM-BR-148 | Flag keys invalid for current state | business rule | THE Transaction Type Maintenance SHALL accept F5 only when validated changes await confirmation (state 'N'), when the searched code was not found (state 'X'), or during a delete (states '6' to '9'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:193-194, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:307-313, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-419 |
| TTRDM-BR-149 | Flag keys invalid for current state | business rule | THE Transaction Type Maintenance SHALL accept F12 only when changes await confirmation (state 'N'), a record is shown (state 'S'), the code was not found (state 'X'), at the delete confirmation (state '9'), or while entering a new transaction type (state 'R'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:193-194, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:307-313, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-419 |
| TTRDM-BR-150 | Redisplay screen for invalid key | legacy interaction | WHEN the user presses a key that is not allowed at the current step and no other message is already set, THE Transaction Type Maintenance SHALL show 'Invalid key pressed' and redisplay the current step without processing anything typed, except right after a completed or failed update or delete, where it restarts at the search screen. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:193-194, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:307-313, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-419 |

### Worked examples

- TTRDM-BR-147: Step = 'Press F05 to add. F12 to cancel'; Key pressed = F4 → Message 'Invalid key pressed'.
- TTRDM-BR-148: Step = 'Changes validated.Press F5 to save'; Key pressed = F5 → Accepted: the change is saved.
- TTRDM-BR-149: Step = empty search screen; Key pressed = F12 → Message 'Invalid key pressed'.
- TTRDM-BR-150: Step = 'Delete this record ? Press F4 to confirm'; Key pressed = Enter → Message 'Invalid key pressed'; the delete confirmation is shown again.

## Decision tables

#### Keys accepted by step

| Key pressed | Current step | Accepted or 'Invalid key pressed' | Rule |
|---|---|---|---|
| F3 | Any step | Accepted | TTRDM-BR-147 |
| Enter | Any step except delete confirmation | Accepted | TTRDM-BR-147 |
| F4 | Record shown or delete confirmation | Accepted | TTRDM-BR-147 |
| F5 | 'N', 'X', or '6' to '9' | Accepted | TTRDM-BR-148 |
| F12 | 'N', 'S', 'X', '9' or 'R' | Accepted | TTRDM-BR-149 |
| Any key not allowed | Any step other than right after a completed or failed update or delete | 'Invalid key pressed', current step redisplayed, nothing typed processed | TTRDM-BR-150 |
| Any key not allowed | Right after a completed or failed update or delete | Restart at search screen | TTRDM-BR-150 |
| F5 | '6', '7' or '8' | **Gap:** R29 accepts F5 during a delete (states '6' to '9') but no rule says what F5 does there; R20 treats any key after '6' or '7' as a fresh start. | |
| F4 or F5 or F12 | 'E' (description rejected) | **Gap:** No rule says which keys other than F3 and Enter are accepted in state 'E'. | |


## Design notes

None.

## Open questions

- SME-195: When a transaction type is edited and the description is missing or contains characters other than letters and numbers, what message should the operator see? (Business analyst) On TTRDM-BR-150.
- SME-196: On the transaction type maintenance screen, two change outcomes ('L' and 'F') are both labelled only as "changes failed". What different business situations do they represent, and should the new system tell them apart? (Business analyst) On TTRDM-BR-150.
- DEF-088: Is this intended? F5 is accepted at the delete confirmation (and other delete states) although the screen does not offer F5 there and no F5 action exists for that step, so it falls into ordinary input processing; the comment says the key check should mirror the key display, which offers F5 only for 'N' and 'X'. (Subject-matter expert) On TTRDM-BR-150.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).
