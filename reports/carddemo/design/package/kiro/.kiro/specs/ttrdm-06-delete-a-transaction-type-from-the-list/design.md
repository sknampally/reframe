# Design: Delete a transaction type from the list (TTRDM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

An administrator marks one transaction type on the list for deletion and confirms it, and the type is removed from the reference data. A delete must never happen without confirmation for the same row and filters. A type that other records still depend on must never be deleted.

Runs as online. Journeys: J16.

## Screens and components

### Transaction types (S-TRAN-TYPE-LIST)

Filter and page transaction types, edit a description in its row, delete a type after confirming, or add a new one.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Delete | button |  |  |  | TTRDM-REQ-F-068 |
| Delete transaction type? | dialog | Names the type; Delete / Cancel; a type other records still use cannot be deleted and the dialog says so | Delete is carried out only while a delete is pending and the filters and row are unchanged since it was asked. |  | TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-073 |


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
| TTRDM-BR-076 | Present delete request for confirmation | business rule | WHEN the user marks exactly one listed transaction type with 'D' and presses Enter, THE Transaction Type List screen SHALL redisplay the current page with that row highlighted and the delete held pending confirmation, without deleting anything. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-077 | Prompt delete confirmation | formatting | WHEN a single delete has just been marked with Enter and the search filters are unchanged, THE Transaction Type List screen SHALL show the message 'Delete HIGHLIGHTED row ? Press F10 to confirm', unless another message has already been set. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-078 | Confirm and delete selected transaction type | business rule | WHEN the user presses F10 but no delete is pending, or the type filter, description filter or selected row has changed since the delete was marked, THE Transaction Type List screen SHALL treat the key as Enter and SHALL not delete anything. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-079 | Confirm and delete selected transaction type | business rule | WHEN the user presses F10 to confirm a pending delete, THE Transaction Type List screen SHALL delete the selected transaction type from the transaction type table (CARDDEMO.TRANSACTION_TYPE), commit the change, and show 'HIGHLIGHTED row deleted.Hit Enter to continue'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-080 | Confirm and delete selected transaction type | design note | WHEN a confirmed delete succeeds, THE Transaction Type List screen SHALL clear its paging and selection state so that the next key press starts again from the first page. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-081 | Delete selected transaction type | error handling | WHEN the database refuses a confirmed delete because other records still refer to the transaction type, THE Transaction Type List screen SHALL show 'Please delete associated child records first:' with the database error details, delete nothing, and keep the delete pending. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-082 | Delete selected transaction type | error handling | WHEN a confirmed delete fails for any other database reason, THE Transaction Type List screen SHALL show 'Delete failed with message:' with the database error details and SHALL not report the row as deleted. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |

### Worked examples

- TTRDM-BR-076: Row 3 type code = 07; Row 3 action = D; Key = Enter → Row 3 is highlighted, type 07 is still in the table, and the delete waits for F10.
- TTRDM-BR-077: Row 3 action = D; Filters = unchanged; Key = Enter → Message 'Delete HIGHLIGHTED row ? Press F10 to confirm' is shown.
- TTRDM-BR-078: Pending delete = type 07 on row 3; Type filter = changed to 05; Key = F10 → Nothing is deleted; the screen is processed as if Enter was pressed.
- TTRDM-BR-078: Pending delete = none; Key = F10 → Treated as Enter; nothing is deleted.
- TTRDM-BR-079: Pending delete = type 07; Key = F10 → Type 07 is removed and committed; message 'HIGHLIGHTED row deleted.Hit Enter to continue' is shown.
- TTRDM-BR-080: Page = 2; Delete of type 12 = succeeded; Next key = Enter → The list is shown again from page 1.
- TTRDM-BR-081: Pending delete = type 01, still used by transaction category records; Key = F10 → Type 01 is kept; message starts 'Please delete associated child records first:'.
- TTRDM-BR-082: Pending delete = type 07; Database result = row already removed by another user or other error; Key = F10 → Message starts 'Delete failed with message:'; no success message.

## Decision tables

#### F10 on the list with a delete

| Delete pending | Type filter, description filter and selected row unchanged since marked | Delete result | Result | Rule |
|---|---|---|---|---|
| no | any | - | Key treated as Enter; nothing deleted | TTRDM-BR-078 |
| yes | no | - | Key treated as Enter; nothing deleted | TTRDM-BR-078 |
| yes | yes | deleted | Type deleted and committed; 'HIGHLIGHTED row deleted.Hit Enter to continue' | TTRDM-BR-079 |
| yes | yes | refused: other records refer to the type | 'Please delete associated child records first:' with error details; nothing deleted; delete kept pending | TTRDM-BR-081 |
| yes | yes | other database error | 'Delete failed with message:' with error details; row not reported as deleted | TTRDM-BR-082 |


## Design notes

- TTRDM-BR-080: After a successful delete the service returns a cleared list state (no page anchor, page number, next-page flag or selection), so the client's next request loads the first page.

## Open questions

- SME-186: In transaction-type maintenance, a successful description update is saved for good. Should a confirmed delete also be saved for good, and when an update or delete fails, should any partial changes be undone? (Data architect) On TTRDM-BR-076, TTRDM-BR-077, TTRDM-BR-082.
- SME-194: Deleting a transaction type takes two steps: Enter, then F10 to confirm. Reviewers disagreed on whether this rule is critical to the system's core purpose or costly if wrong. Which is it? (Business owner) On TTRDM-BR-080.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).