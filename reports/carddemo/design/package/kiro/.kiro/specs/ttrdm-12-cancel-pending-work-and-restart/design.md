# Design: Cancel pending work and restart (TTRDM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

On the maintenance screen, an administrator can cancel a pending change, add or delete, and starts afresh after finished work. It must never save or delete anything the administrator cancelled. After a cancel it must show what is really stored.

Runs as online. Journeys: J17.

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