# Feature specification: Update a transaction type description from the list

**Feature:** TTRDM-C05 · Transaction Type Reference Data Maintenance · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C05)

As an administrator, I want to change a listed transaction type's description and confirm it with F10, so that the reference data shows the correct description.

After an administrator confirms an update on the transaction type list, the new description is saved, trimmed, for the selected type. The list then shows the result. It must save only a confirmed update for the row and filters that were confirmed, and must not lose the pending update when the save fails.

**Acceptance scenarios:**

1. **Given** Pending update: none; Key pressed: F10, **when** the Transaction Type List screen processes these inputs, **then** Handled as Enter; nothing is saved. (TTRDM-C05-AC-01)
2. **Given** Pending update: row 02; Description filter: changed; Key pressed: F10, **when** the Transaction Type List screen processes these inputs, **then** Handled as Enter; nothing is saved. (TTRDM-C05-AC-02)
3. **Given** Pending update type code: 02; Type 02 in table: deleted by another user; Key pressed: F10, **when** the Transaction Type Maintenance processes these inputs, **then** Nothing is saved; the message starts 'Record not found. Deleted by others ? ' and the update stays pending. (TTRDM-C05-AC-03)
4. **Given** Pending update type code: 02; Database result: deadlock (SQLCODE -911), **when** the Transaction Type Maintenance processes these inputs, **then** Nothing is saved; the message starts 'Deadlock. Someone else updating ?' and the update stays pending. (TTRDM-C05-AC-04)
5. **Given** Pending update type code: 02; Database result: error SQLCODE -805, **when** the Transaction Type Maintenance processes these inputs, **then** Nothing is saved; the message starts 'Update failed with' and the update stays pending. (TTRDM-C05-AC-05)
6. **Given** Type 02 is stored with description 'Payment' and an update of row 02 to ' Card Payment ' is pending confirmation with the filters and selection unchanged, **when** the administrator confirms the update, **then** type 02's description in the transaction type table is 'Card Payment' and the change is committed (TTRDM-C05-AC-06)
7. **Given** The list is on a page starting at type code 08 and a confirmed update of type 09 has been saved successfully, **when** the list is shown, **then** the page is read again from type code 08, type 09 shows its new description with no action selection, and the message 'HIGHLIGHTED row was updated' is shown (TTRDM-C05-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C05-N-01**: The system shall save an update only when the administrator confirms a pending update with nothing changed since the confirmation request, and otherwise treat the confirmation as a plain refresh. (restates TTRDM-REQ-F-062)
- **TTRDM-C05-N-02**: The system shall save the confirmed description, with surrounding spaces removed, for the selected transaction type, then refresh the current page, clear the selection and show 'HIGHLIGHTED row was updated'. (restates TTRDM-REQ-F-063, TTRDM-REQ-F-064)
- **TTRDM-C05-N-03**: The system shall keep a confirmed update pending when it cannot be saved, telling the administrator why: 'Record not found. Deleted by others ? ' when the type no longer exists, 'Deadlock. Someone else updating ?' when another user is updating it, or 'Update failed with' for any other failure. (restates TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-062** (business rule): The system shall save an update only when the administrator confirms a pending update with nothing changed since the confirmation request, and otherwise treat the confirmation as a plain refresh. *As built today:* If F10 is pressed on the Transaction Type List screen when no delete or update is pending, or when the filters or row selection changed since the prompt, then the system shall treat F10 as Enter. Rules: TTRDM-BR-070.
- **TTRDM-REQ-F-063** (business rule): The system shall save the confirmed description, with surrounding spaces removed, for the selected transaction type, then refresh the current page, clear the selection and show 'HIGHLIGHTED row was updated'. *As built today:* When the user presses F10 to confirm a pending update, the system shall set the transaction type's description in the transaction type table (CARDDEMO.TRANSACTION_TYPE) to the entered description with leading and trailing spaces removed, for the selected row's type code, and commit the change. Rules: TTRDM-BR-071.
- **TTRDM-REQ-F-064** (formatting): The system shall save the confirmed description, with surrounding spaces removed, for the selected transaction type, then refresh the current page, clear the selection and show 'HIGHLIGHTED row was updated'. *As built today:* When a confirmed update is saved successfully, the system shall re-read the list from the first type code of the current page and show the message 'HIGHLIGHTED row was updated', with the row's selection cleared. Rules: TTRDM-BR-072.
- **TTRDM-REQ-F-065** (error handling): The system shall keep a confirmed update pending when it cannot be saved, telling the administrator why: 'Record not found. Deleted by others ? ' when the type no longer exists, 'Deadlock. Someone else updating ?' when another user is updating it, or 'Update failed with' for any other failure. *As built today:* If the selected transaction type no longer exists when the update is saved, then the system shall keep the update pending and, if no message is already set, show a database message beginning 'Record not found. Deleted by others ? '. Rules: TTRDM-BR-073.
- **TTRDM-REQ-F-066** (error handling): The system shall keep a confirmed update pending when it cannot be saved, telling the administrator why: 'Record not found. Deleted by others ? ' when the type no longer exists, 'Deadlock. Someone else updating ?' when another user is updating it, or 'Update failed with' for any other failure. *As built today:* If saving the update hits a deadlock, then the system shall keep the update pending, treat the request as an input error and, if no message is already set, show a database message beginning 'Deadlock. Someone else updating ?'. Rules: TTRDM-BR-074.
- **TTRDM-REQ-F-067** (error handling): The system shall keep a confirmed update pending when it cannot be saved, telling the administrator why: 'Record not found. Deleted by others ? ' when the type no longer exists, 'Deadlock. Someone else updating ?' when another user is updating it, or 'Update failed with' for any other failure. *As built today:* If saving the update fails with any other database error, then the system shall keep the update pending and, if no message is already set, show a database message beginning 'Update failed with'. Rules: TTRDM-BR-075.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-070 | Update confirmed transaction type | business rule | THE Transaction Type List screen SHALL accept F10 only when a delete or update is pending; otherwise, or when the filters or row selection changed since the prompt, F10 SHALL be treated as Enter. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-071 | Save new description for selected type | business rule | WHEN the user presses F10 to confirm a pending update, THE Transaction Type Maintenance SHALL set the transaction type's description in the transaction type table (CARDDEMO.TRANSACTION_TYPE) to the entered description with leading and trailing spaces removed, for the selected row's type code, and commit the change. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-072 | Announce successful row update | formatting | WHEN a confirmed update is saved successfully, THE Transaction Type List screen SHALL re-read the list from the first type code of the current page and show the message 'HIGHLIGHTED row was updated', with the row's selection cleared. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-073 | Keep update pending when type missing | error handling | WHEN the selected transaction type no longer exists when the update is saved, THE Transaction Type Maintenance SHALL keep the update pending and, if no message is already set, show a database message beginning 'Record not found. Deleted by others ? '. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-074 | Update description requires confirm and handles concurrency outcomes | error handling | WHEN saving the update hits a deadlock, THE Transaction Type Maintenance SHALL keep the update pending, treat the request as an input error and, if no message is already set, show a database message beginning 'Deadlock. Someone else updating ?'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |
| TTRDM-BR-075 | Update description requires confirm and handles concurrency outcomes | error handling | WHEN saving the update fails with any other database error, THE Transaction Type Maintenance SHALL keep the update pending and, if no message is already set, show a database message beginning 'Update failed with'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:838-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:882-892 |

### Key entities

- TRANSACTION_TYPE (table)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSDB2RPY (working storage)
- CSDB2RWY (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVACT02Y (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-186: In transaction-type maintenance, a successful description update is saved for good. Should a confirmed delete also be saved for good, and when an update or delete fails, should any partial changes be undone? (Data architect) On TTRDM-BR-071, TTRDM-BR-072, TTRDM-BR-073.
- DEF-068: Is this intended? The saved description is trimmed, but its stored length is set to the full 50-character size of the screen field rather than the trimmed length. The description is therefore saved padded with trailing spaces. (Subject-matter expert) On TTRDM-BR-071, TTRDM-BR-072, TTRDM-BR-073, TTRDM-BR-075.

### Decision table gaps

None.
