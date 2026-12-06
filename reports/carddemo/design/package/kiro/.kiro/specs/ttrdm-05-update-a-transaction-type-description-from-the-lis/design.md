# Design: Update a transaction type description from the list (TTRDM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

After an administrator confirms an update on the transaction type list, the new description is saved, trimmed, for the selected type. The list then shows the result. It must save only a confirmed update for the row and filters that were confirmed, and must not lose the pending update when the save fails.

Runs as online. Journeys: J16.

## Screens and components

### Transaction types (S-TRAN-TYPE-LIST)

Filter and page transaction types, edit a description in its row, delete a type after confirming, or add a new one.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save description | button | Asks to confirm, then saves; changing the filters or row first cancels the pending save | The save is honoured only while an update is pending and nothing changed since the prompt. |  | TTRDM-REQ-F-063 |
| Page message | message | Information and errors saying what to fix |  |  |  |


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
| TTRDM-BR-070 | Update confirmed transaction type | business rule | THE Transaction Type List screen SHALL accept F10 only when a delete or update is pending; otherwise, or when the filters or row selection changed since the prompt, F10 SHALL be treated as Enter. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-071 | Save new description for selected type | business rule | WHEN the user presses F10 to confirm a pending update, THE Transaction Type Maintenance SHALL set the transaction type's description in the transaction type table (CARDDEMO.TRANSACTION_TYPE) to the entered description with leading and trailing spaces removed, for the selected row's type code, and commit the change. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-072 | Announce successful row update | formatting | WHEN a confirmed update is saved successfully, THE Transaction Type List screen SHALL re-read the list from the first type code of the current page and show the message 'HIGHLIGHTED row was updated', with the row's selection cleared. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-073 | Keep update pending when type missing | error handling | WHEN the selected transaction type no longer exists when the update is saved, THE Transaction Type Maintenance SHALL keep the update pending and, if no message is already set, show a database message beginning 'Record not found. Deleted by others ? '. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-074 | Update description requires confirm and handles concurrency outcomes | error handling | WHEN saving the update hits a deadlock, THE Transaction Type Maintenance SHALL keep the update pending, treat the request as an input error and, if no message is already set, show a database message beginning 'Deadlock. Someone else updating ?'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-075 | Update description requires confirm and handles concurrency outcomes | error handling | WHEN saving the update fails with any other database error, THE Transaction Type Maintenance SHALL keep the update pending and, if no message is already set, show a database message beginning 'Update failed with'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |

### Worked examples

- TTRDM-BR-070: Pending update = none; Key pressed = F10 → Handled as Enter; nothing is saved.
- TTRDM-BR-070: Pending update = row 02; Description filter = changed; Key pressed = F10 → Handled as Enter; nothing is saved.
- TTRDM-BR-073: Pending update type code = 02; Type 02 in table = deleted by another user; Key pressed = F10 → Nothing is saved; the message starts 'Record not found. Deleted by others ? ' and the update stays pending.
- TTRDM-BR-074: Pending update type code = 02; Database result = deadlock (SQLCODE -911) → Nothing is saved; the message starts 'Deadlock. Someone else updating ?' and the update stays pending.
- TTRDM-BR-075: Pending update type code = 02; Database result = error SQLCODE -805 → Nothing is saved; the message starts 'Update failed with' and the update stays pending.

## Decision tables

#### F10 on the list with an update

| Update pending | Filters and row selection unchanged since prompt | Save result | Result | Rule |
|---|---|---|---|---|
| no | any | - | F10 treated as Enter | TTRDM-BR-070 |
| yes | no | - | F10 treated as Enter | TTRDM-BR-070 |
| yes | yes | saved | Description saved and committed; list re-read from first code of page; 'HIGHLIGHTED row was updated'; selection cleared | TTRDM-BR-072 |
| yes | yes | type no longer exists | Update kept pending; 'Record not found. Deleted by others ? ' | TTRDM-BR-073 |
| yes | yes | deadlock | Update kept pending; input error; 'Deadlock. Someone else updating ?' | TTRDM-BR-074 |
| yes | yes | other database error | Update kept pending; 'Update failed with' | TTRDM-BR-075 |


## Design notes

None.

## Open questions

- SME-186: In transaction-type maintenance, a successful description update is saved for good. Should a confirmed delete also be saved for good, and when an update or delete fails, should any partial changes be undone? (Data architect) On TTRDM-BR-071, TTRDM-BR-072, TTRDM-BR-073.
- DEF-068: Is this intended? The saved description is trimmed, but its stored length is set to the full 50-character size of the screen field rather than the trimmed length. The description is therefore saved padded with trailing spaces. (Subject-matter expert) On TTRDM-BR-071, TTRDM-BR-072, TTRDM-BR-073, TTRDM-BR-075.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).