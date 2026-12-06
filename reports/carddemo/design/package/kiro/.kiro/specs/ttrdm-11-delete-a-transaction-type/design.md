# Design: Delete a transaction type (TTRDM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

An administrator deletes the transaction type shown on the maintenance screen, confirming the delete before it happens. It must never delete without that confirmation, never delete a type other records still depend on, and never report a failed delete as done.

Runs as online. Journeys: J17.

## Screens and components

### Transaction type (S-TRAN-TYPE-EDIT)

Look up a transaction type by code to change its description or delete it; add it when the code is new.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-EDIT`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Delete | button | Enabled only while a stored type is shown; asks to confirm |  |  | TTRDM-REQ-F-121 |
| Delete transaction type? | dialog | Names the type; Delete / Cancel; refused with the reason when other records still use it |  |  | TTRDM-REQ-F-122, TTRDM-REQ-F-124 |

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
| TTRDM-BR-135 | Request delete confirmation | business rule | WHEN a transaction type's details are shown and the user presses F4, THE Transaction Type Maintenance screen SHALL ask for confirmation with the message 'Delete this record ? Press F4 to confirm' and SHALL keep showing the record. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:582-602, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234 |
| TTRDM-BR-136 | Execute confirmed deletion | business rule | WHEN the user presses F4 again while the delete confirmation is showing, THE Transaction Type Maintenance SHALL delete that transaction type from the transaction type table (CARDDEMO.TRANSACTION_TYPE) and show the result on the screen. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:582-602, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234 |
| TTRDM-BR-137 | Delete transaction type | business rule | WHEN the delete succeeds, THE Transaction Type Maintenance SHALL commit the change, mark the delete as done ('7') and show 'Delete successful.'; the next key pressed SHALL return the screen to the search prompt. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:582-602, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234 |
| TTRDM-BR-138 | Delete transaction type | error handling | WHEN the database refuses the delete because other records still depend on the type (SQLCODE -532), THE Transaction Type Maintenance SHALL show 'Please delete associated child records first:SQLCODE :' followed by the code and the database's message, and SHALL keep the type. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:582-602, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234 |
| TTRDM-BR-139 | Delete transaction type | error handling | WHEN the delete fails for any other database reason, THE Transaction Type Maintenance SHALL mark the delete as failed ('6'), show 'Delete failed with message:SQLCODE :' with the code and the database's message, show 'Changes unsuccessful' as the information message and highlight the type code in red. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:582-602, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234 |

### Worked examples

- TTRDM-BR-135: Screen state = details of type '01' shown; Key = F4 → Type '01' stays on screen with the message 'Delete this record ? Press F4 to confirm'; nothing is deleted yet.
- TTRDM-BR-136: Screen state = 'Delete this record ? Press F4 to confirm' shown for type '01'; Key = F4 → A delete of type '01' is attempted and its outcome is shown.
- TTRDM-BR-137: Type = '01'; Other records using type '01' = none → Type '01' is removed and committed; message 'Delete successful.'.

## Decision tables

#### Outcome of a confirmed delete

| Delete database result | Delete outcome | Rule |
|---|---|---|
| Success | Committed, state '7', 'Delete successful.'; next key returns to search prompt | TTRDM-BR-137 |
| Other records still depend on the type (SQLCODE -532) | 'Please delete associated child records first:SQLCODE :' with code and message; type kept | TTRDM-BR-138 |
| Any other database error | State '6', 'Delete failed with message:SQLCODE :' with code and message, 'Changes unsuccessful', type code in red | TTRDM-BR-139 |
| Other records still depend on the type (SQLCODE -532) | **Gap:** The rules give no resulting state for a delete refused because of dependent records. | |


## Design notes

None.

## Open questions

- SME-200: When deleting a transaction type is blocked because other records depend on it, what should the operator see, and what should they be able to do next? (Business analyst) On TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137, TTRDM-BR-139.
- SME-203: Is the rule "deleting a transaction type needs confirmation and is blocked if other records depend on it" critical to the system's core purpose, or a rule that would be costly to get wrong (top priority)? (Business owner) On TTRDM-BR-139.
- DEF-070: Is this intended? When the delete is blocked by dependent records (SQLCODE -532), the program does not mark the delete as failed: it stays in the 'start delete' state ('8'). So the information line falls back to 'Enter transaction type to be maintained', the type code is not shown in red, and the screen is not reset on the next key press as it is after other failures. The message for that case also adds the database's error text twice, and the result can be cut off at the 75-character limit of the message field. (Subject-matter expert) On TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137, TTRDM-BR-139.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).