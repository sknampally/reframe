# Feature specification: Cancel pending work and restart

**Feature:** TTRDM-C12 · Transaction Type Reference Data Maintenance · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C12)

As a transaction type maintainer, I want to cancel a pending change, add or delete with F12 and start over after finished work, so that nothing is saved or deleted that I did not intend.

On the maintenance screen, an administrator can cancel a pending change, add or delete, and starts afresh after finished work. It must never save or delete anything the administrator cancelled. After a cancel it must show what is really stored.

**Acceptance scenarios:**

1. **Given** State: N (changes validated); Code validity flag: not valid; Key pressed: F12, **when** the Transaction Type Maintenance screen processes these inputs, **then** Message 'Update was cancelled', state 'B'. (TTRDM-C12-AC-01)
2. **Given** State: delete awaiting confirmation; Code validity flag: not valid; Key pressed: F12, **when** the Transaction Type Maintenance screen processes these inputs, **then** Message 'Delete was cancelled'; screen returns to asking for a transaction type. (TTRDM-C12-AC-02)
3. **Given** Type 01 is stored as 'Purchase' and a validated change to 'Retail Purchase' is waiting for the save to be confirmed, **when** the administrator selects Cancel, **then** the change is discarded, 'Update was cancelled' is shown, code 01 and description 'Purchase' are shown, and the description is open for editing (TTRDM-C12-AC-03)
4. **Given** Type 09 was not found and a new entry for 09 'Cash Advance' is waiting for the save to be confirmed, **when** the administrator selects Cancel, **then** nothing is saved, 'Update was cancelled' is shown, the fields are cleared, and 'Enter transaction type to be maintained' is shown with the code open for entry (TTRDM-C12-AC-04)
5. **Given** Type 01 is shown and the delete confirmation is showing, **when** the administrator selects Cancel, **then** type 01 is not deleted, 'Delete was cancelled' is shown, and the empty search screen prompts 'Enter transaction type to be maintained' (TTRDM-C12-AC-05)
6. **Given** Type 01 is stored as 'Purchase' and a validated change to 'Retail Purchase' is waiting to be saved, **when** the administrator selects Cancel, **then** the pending change is discarded, type 01 is read again, and it is shown as 'Purchase' as held in the table (TTRDM-C12-AC-06)
7. **Given** Type 01 is shown and the administrator has typed 'Retail' into the description, **when** the administrator selects Cancel, **then** the typed text is discarded and the empty search screen prompts 'Enter transaction type to be maintained' (TTRDM-C12-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C12-N-01**: The system shall discard a pending update of an existing transaction type when the administrator cancels it, showing 'Update was cancelled' and the type as stored, with the description open for editing again. (restates TTRDM-REQ-F-126, TTRDM-REQ-F-129, TTRDM-REQ-F-131)
- **TTRDM-C12-N-02**: The system shall discard a pending new transaction type when the administrator cancels it, showing 'Update was cancelled' and an empty search prompting 'Enter transaction type to be maintained'. (restates TTRDM-REQ-F-127, TTRDM-REQ-F-131)
- **TTRDM-C12-N-03**: The system shall not delete a transaction type when the administrator cancels at the delete confirmation, showing 'Delete was cancelled'. (restates TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-131)
- **TTRDM-C12-N-04**: The system shall return to an empty search prompting 'Enter transaction type to be maintained', discarding anything typed, when the administrator cancels while viewing a type, after a code was not found, or while entering a new type, and on the next action after a save, failed save, delete, failed delete or cancelled add. (restates TTRDM-REQ-F-130, TTRDM-REQ-F-131, TTRDM-REQ-F-132)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-126** (business rule): The system shall discard a pending update of an existing transaction type when the administrator cancels it, showing 'Update was cancelled' and the type as stored, with the description open for editing again. *As built today:* When the user presses F12 while validated changes to an existing transaction type are waiting for F5 confirmation (state 'N'), the system shall discard the changes, show 'Update was cancelled', redisplay the stored code and description, and leave the description open for editing. Rules: TTRDM-BR-140, TTRDM-BR-141.
- **TTRDM-REQ-F-127** (business rule): The system shall discard a pending new transaction type when the administrator cancels it, showing 'Update was cancelled' and an empty search prompting 'Enter transaction type to be maintained'. *As built today:* When the user presses F12 while a new transaction type (one not found in the table) is waiting for F5 confirmation, the system shall show 'Update was cancelled', clear the fields and prompt 'Enter transaction type to be maintained' with the code open for entry. Rules: TTRDM-BR-142.
- **TTRDM-REQ-F-128** (legacy interaction): The system shall not delete a transaction type when the administrator cancels at the delete confirmation, showing 'Delete was cancelled'. *As built today:* When the user presses F12 at the delete confirmation (state '9'), the system shall not delete the record, show 'Delete was cancelled', and return to an empty search screen prompting 'Enter transaction type to be maintained'. Rules: TTRDM-BR-143.
- **TTRDM-REQ-F-129** (business rule): The system shall discard a pending update of an existing transaction type when the administrator cancels it, showing 'Update was cancelled' and the type as stored, with the description open for editing again. The system shall not delete a transaction type when the administrator cancels at the delete confirmation, showing 'Delete was cancelled'. *As built today:* When the user presses F12 while a validated change awaits saving (state 'N') or a delete awaits confirmation, the system shall discard the pending action, re-read the transaction type and show it as held in the table (state 'S'). Rules: TTRDM-BR-141.
- **TTRDM-REQ-F-130** (legacy interaction): The system shall return to an empty search prompting 'Enter transaction type to be maintained', discarding anything typed, when the administrator cancels while viewing a type, after a code was not found, or while entering a new type, and on the next action after a save, failed save, delete, failed delete or cancelled add. *As built today:* When the user presses F12 while a record is shown (state 'S'), after a code was not found (state 'X'), or while entering a new transaction type (state 'R'), the system shall discard anything typed and return to an empty search screen prompting 'Enter transaction type to be maintained'. Rules: TTRDM-BR-144.
- **TTRDM-REQ-F-131** (business rule): The system shall discard a pending update of an existing transaction type when the administrator cancels it, showing 'Update was cancelled' and the type as stored, with the description open for editing again. The system shall discard a pending new transaction type when the administrator cancels it, showing 'Update was cancelled' and an empty search prompting 'Enter transaction type to be maintained'. The system shall not delete a transaction type when the administrator cancels at the delete confirmation, showing 'Delete was cancelled'. The system shall return to an empty search prompting 'Enter transaction type to be maintained', discarding anything typed, when the administrator cancels while viewing a type, after a code was not found, or while entering a new type, and on the next action after a save, failed save, delete, failed delete or cancelled add. *As built today:* When F12 is pressed and the entered code is not marked valid, the system shall cancel a pending delete with 'Delete was cancelled' and return to the search step, cancel a pending save with 'Update was cancelled' (state 'B'), and otherwise return to the search step. Rules: TTRDM-BR-145.
- **TTRDM-REQ-F-132** (legacy interaction): The system shall return to an empty search prompting 'Enter transaction type to be maintained', discarding anything typed, when the administrator cancels while viewing a type, after a code was not found, or while entering a new type, and on the next action after a save, failed save, delete, failed delete or cancelled add. *As built today:* When the previous step ended with an update saved ('C'), an update that failed ('L' or 'F'), a delete done ('7') or failed ('6'), or a cancelled new entry with no stored record ('B'), the system shall treat the next key other than F3 as a fresh start and show the empty search screen. Rules: TTRDM-BR-146.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-140 | Cancel pending change or delete | legacy interaction | WHEN the user presses F12 while validated changes to an existing transaction type are waiting for F5 confirmation (state 'N'), THE Transaction Type Maintenance SHALL discard the changes, show 'Update was cancelled', redisplay the stored code and description, and leave the description open for editing. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010 |
| TTRDM-BR-141 | Look up transaction type on search | business rule | WHEN the user presses F12 while a validated change awaits saving (state 'N') or a delete awaits confirmation, THE Transaction Type Maintenance screen SHALL discard the pending action, re-read the transaction type and show it as held in the table (state 'S'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |
| TTRDM-BR-142 | Cancel pending change or delete | business rule | WHEN the user presses F12 while a new transaction type (one not found in the table) is waiting for F5 confirmation, THE Transaction Type Maintenance SHALL show 'Update was cancelled', clear the fields and prompt 'Enter transaction type to be maintained' with the code open for entry. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010 |
| TTRDM-BR-143 | Cancel pending change or delete | legacy interaction | WHEN the user presses F12 at the delete confirmation (state '9'), THE Transaction Type Maintenance SHALL not delete the record, show 'Delete was cancelled', and return to an empty search screen prompting 'Enter transaction type to be maintained'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010 |
| TTRDM-BR-144 | Restart after completed or cancelled work | legacy interaction | WHEN the user presses F12 while a record is shown (state 'S'), after a code was not found (state 'X'), or while entering a new transaction type (state 'R'), THE Transaction Type Maintenance SHALL discard anything typed and return to an empty search screen prompting 'Enter transaction type to be maintained'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010 |
| TTRDM-BR-145 | Look up transaction type on search | business rule | WHEN F12 is pressed and the entered code is not marked valid, THE Transaction Type Maintenance screen SHALL cancel a pending delete with 'Delete was cancelled' and return to the search step, cancel a pending save with 'Update was cancelled' (state 'B'), and otherwise return to the search step. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |
| TTRDM-BR-146 | Restart after completed or cancelled work | legacy interaction | WHEN the previous step ended with an update saved ('C'), an update that failed ('L' or 'F'), a delete done ('7') or failed ('6'), or a cancelled new entry with no stored record ('B'), THE Transaction Type Maintenance SHALL treat the next key other than F3 as a fresh start and show the empty search screen. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010 |

### Key entities

- CSMSG02Y (file record)
- TRANSACTION_TYPE (table)
- TRANSACTION_TYPE_CATEGORY (table)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-195: When a transaction type is edited and the description is missing or contains characters other than letters and numbers, what message should the operator see? (Business analyst) On TTRDM-BR-146.
- SME-196: On the transaction type maintenance screen, two change outcomes ('L' and 'F') are both labelled only as "changes failed". What different business situations do they represent, and should the new system tell them apart? (Business analyst) On TTRDM-BR-146.
- SME-197: When looking up a transaction type fails for a reason other than "found" or "not found" (for example, a system error), what should the operator see and be able to do? (Business analyst) On TTRDM-BR-146, TTRDM-BR-145.
- SME-204: When an operator cancels (F12) a pending transaction type change, should the system re-read the stored record, or just restore the values that were on screen before the change? (Business owner) On TTRDM-BR-144.
- DEF-071: Is this intended? The found flag is never cleared before a lookup: on F12 from a pending save or delete it is forced on before the re-read, so a type deleted meanwhile or a failed read still shows state 'S'; on Enter a database error leaves state 'X' and offers 'Press F05 to add. F12 to cancel' as if the type were simply missing. (Subject-matter expert) On TTRDM-BR-145.

### Decision table gaps

- Effect of F12 by current step: R18 returns to an empty search screen while R25 re-reads the type and shows it in state 'S'; an expert must say which applies.
- Effect of F12 by current step: R16 and R25 both apply; R25 says state 'S' and re-read, R16 says 'Update was cancelled' with description open for editing — confirm they describe one outcome.
