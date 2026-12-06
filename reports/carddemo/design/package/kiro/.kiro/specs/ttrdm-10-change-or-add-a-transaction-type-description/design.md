# Design: Change or add a transaction type description (TTRDM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

An administrator adds a transaction type that was not found, or changes an existing type's description, and confirms the save. Descriptions are checked before saving. Only a validated, explicitly confirmed description may be saved, and a save that fails or meets a lock must be reported and never treated as done.

Runs as online. Journeys: J17.

## Screens and components

### Transaction type (S-TRAN-TYPE-EDIT)

Look up a transaction type by code to change its description or delete it; add it when the code is new.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-EDIT`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Description | text | Up to 50 characters | Required: 'Transaction Desc must be supplied.' Letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.' Unchanged: 'No change detected with respect to database values.' |  | TTRDM-REQ-F-112 |
| Save | button | Saves the change, or adds the type when the code is new; enabled only when validated changes await saving or the code was not found |  |  | TTRDM-REQ-F-114, TTRDM-REQ-F-115 |

Also in its journeys, with nothing of this capability: Transaction types (S-TRAN-TYPE-LIST).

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
| TTRDM-BR-125 | Require alphanumeric text value | business rule | WHEN a changed description contains any character other than letters, digits and spaces, THE Transaction Type Maintenance screen SHALL reject it with 'Transaction Desc can have numbers or alphabets only.' (unless another message is already pending), mark the description red, and keep state 'E' without offering F5 to save. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:678-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:849-905, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:230-237 |
| TTRDM-BR-126 | Validate changed description for confirmation | business rule | WHEN a changed description of up to 50 characters is supplied and holds only letters, digits and spaces, THE Transaction Type Maintenance screen SHALL mark the change validated and awaiting confirmation (state 'N'), show 'Changes validated.Press F5 to save' and offer F5 and F12. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:678-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:849-905, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:230-237 |
| TTRDM-BR-127 | Ask to confirm validated changes | formatting | WHEN the entered or changed description passes its edits, THE Transaction Type Maintenance SHALL set the state to awaiting confirmation ('N') and show 'Changes validated.Press F5 to save', and F5 then saves the record. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:500-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1053-1061, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:746-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1235-1238 |
| TTRDM-BR-128 | Start new record from not-found | business rule | WHEN the operator presses F5 after the searched transaction type code was not found (state 'X'), THE Transaction Type Maintenance SHALL switch to creating a new record (state 'R') and show the message 'Enter new transaction type details.'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:500-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1053-1061, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:746-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1235-1238 |
| TTRDM-BR-129 | Save validated changes on confirmation key | business rule | WHEN the operator presses F5 while edited transaction type changes have passed validation but are not yet confirmed (state 'N'), THE Transaction Type Maintenance SHALL save the type code and description, redisplay the screen with the outcome and wait for the next input. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1623, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1239-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:157-188 |
| TTRDM-BR-130 | Handle add request and unconfirmed save | business rule | WHEN changes are awaiting confirmation (state 'N') and the operator presses Enter instead of F5, THE Transaction Type Maintenance SHALL keep waiting for confirmation without saving. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:500-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1053-1061, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:746-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1235-1238 |
| TTRDM-BR-131 | Update transaction type description | business rule | WHEN the save finds the transaction type already in the table, THE Transaction Type Maintenance SHALL replace its description with the new (trimmed) description, commit the change, set the state to done ('C') and show 'Changes committed to database'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1623, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1239-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:157-188 |
| TTRDM-BR-132 | Insert transaction type when absent | business rule | WHEN the save finds no row for the transaction type code, THE Transaction Type Maintenance SHALL add a new row with the code and description and commit it. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1623, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1239-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:157-188 |
| TTRDM-BR-133 | Update transaction type description | error handling | WHEN the database reports the transaction type row is locked by another user (SQLCODE -911), THE Transaction Type Maintenance SHALL not save, set the state to lock error ('L'), show 'Could not lock record for update' and the message 'Changes unsuccessful'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1623, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1239-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:157-188 |
| TTRDM-BR-134 | Insert transaction type when absent | error handling | WHEN the update fails with any other database error, or the insert of a new type fails, THE Transaction Type Maintenance SHALL show an error naming the TRANSACTION_TYPE table, the SQLCODE and the database message ('Error updating: TRANSACTION_TYPE Table. SQLCODE:…' or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:…'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1623, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1239-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:157-188 |

### Worked examples

- TTRDM-BR-126: Shown type = 01 Purchase; New description = Retail Purchase → State 'N', prompt 'Changes validated.Press F5 to save'.
- TTRDM-BR-127: State = R; Description = Retail Purchase; Key = Enter → The message is 'Changes validated.Press F5 to save'.
- TTRDM-BR-128: Type code searched = 07; Found = No (state 'X'); Key = F5 → The screen asks 'Enter new transaction type details.' for code '07'.
- TTRDM-BR-129: Type code = 01; New description = Retail Purchase; State = N; Key = F5 → The description of type '01' is saved and the screen is shown again with the result.
- TTRDM-BR-130: State = N; Key = Enter → Nothing is saved; 'Changes validated.Press F5 to save' is shown again.
- TTRDM-BR-133: Type code = 01; Database result = -911 → Nothing is saved; 'Could not lock record for update' and 'Changes unsuccessful' are shown.

## Decision tables

#### Outcome of saving a transaction type on F5

| Transaction type already in table | Database result | Save outcome | Rule |
|---|---|---|---|
| Yes | Success | Description replaced with new (trimmed) description, committed, state 'C', 'Changes committed to database' | TTRDM-BR-131 |
| No | Success | New row added with code and description and committed | TTRDM-BR-132 |
| Yes | Row locked by another user (SQLCODE -911) | Not saved, state 'L', 'Could not lock record for update' and 'Changes unsuccessful' | TTRDM-BR-133 |
| Yes | Any other database error | 'Error updating: TRANSACTION_TYPE Table. SQLCODE:…' with database message | TTRDM-BR-134 |
| No | Insert fails | 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:…' with database message | TTRDM-BR-134 |
| No | Success | **Gap:** The rules give no state or message shown after a successful insert of a new type (R4 gives 'C' and 'Changes committed to database' only for an update). | |
| Yes or No | Any database error other than -911 | **Gap:** The rules give no state for a failed update or insert other than the lock error; R20 mentions a failed update state 'F' that no save rule sets. | |


## Design notes

None.

## Open questions

- SME-195: When a transaction type is edited and the description is missing or contains characters other than letters and numbers, what message should the operator see? (Business analyst) On TTRDM-BR-126.
- SME-196: On the transaction type maintenance screen, two change outcomes ('L' and 'F') are both labelled only as "changes failed". What different business situations do they represent, and should the new system tell them apart? (Business analyst) On TTRDM-BR-126.
- SME-198: When saving a change to a transaction type, when should the operator see "Update of record failed" and when should they be told someone else changed the record first? How should that conflict be detected, and what exact wording should the second message use? (Business analyst) On TTRDM-BR-129, TTRDM-BR-131, TTRDM-BR-134.
- SME-199: When a transaction type description is saved, the stored length is the full width of the field rather than the length of the text entered. Is this intended, or should the stored length match the actual text? (Data owner) On TTRDM-BR-129, TTRDM-BR-131, TTRDM-BR-134.
- SME-202: Is the rule "saving a transaction type needs confirmation, then updates the record or adds it if it does not exist" critical to the system's core purpose, or a rule that would be costly to get wrong (top priority)? (Business owner) On TTRDM-BR-132.
- DEF-069: Is this intended? The error messages for update and insert failures are written over the 'Update of record failed' flag text, so the later check never sees the failure and the state becomes 'C' with 'Changes committed to database' even though nothing was saved; the insert-failure message also shows the update's SQLCODE (100), not the insert's. The 'Record changed by some one else' state is tested but never set. (Subject-matter expert) On TTRDM-BR-129, TTRDM-BR-131, TTRDM-BR-132, TTRDM-BR-134.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).