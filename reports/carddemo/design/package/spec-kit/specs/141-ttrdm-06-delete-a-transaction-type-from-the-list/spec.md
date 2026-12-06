# Feature specification: Delete a transaction type from the list

**Feature:** TTRDM-C06 · Transaction Type Reference Data Maintenance · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C06)

As an administrator, I want to mark a listed transaction type for deletion and confirm it with F10, so that obsolete transaction types are removed from the reference data.

An administrator marks one transaction type on the list for deletion and confirms it, and the type is removed from the reference data. A delete must never happen without confirmation for the same row and filters. A type that other records still depend on must never be deleted.

**Acceptance scenarios:**

1. **Given** Row 3 type code: 07; Row 3 action: D; Key: Enter, **when** the Transaction Type List screen processes these inputs, **then** Row 3 is highlighted, type 07 is still in the table, and the delete waits for F10. (TTRDM-C06-AC-01)
2. **Given** Row 3 action: D; Filters: unchanged; Key: Enter, **when** the Transaction Type List screen processes these inputs, **then** Message 'Delete HIGHLIGHTED row ? Press F10 to confirm' is shown. (TTRDM-C06-AC-02)
3. **Given** Pending delete: type 07 on row 3; Type filter: changed to 05; Key: F10, **when** the Transaction Type List screen processes these inputs, **then** Nothing is deleted; the screen is processed as if Enter was pressed. (TTRDM-C06-AC-03)
4. **Given** Pending delete: none; Key: F10, **when** the Transaction Type List screen processes these inputs, **then** Treated as Enter; nothing is deleted. (TTRDM-C06-AC-04)
5. **Given** Pending delete: type 07; Key: F10, **when** the Transaction Type List screen processes these inputs, **then** Type 07 is removed and committed; message 'HIGHLIGHTED row deleted.Hit Enter to continue' is shown. (TTRDM-C06-AC-05)
6. **Given** Page: 2; Delete of type 12: succeeded; Next key: Enter, **when** the Transaction Type List screen processes these inputs, **then** The list is shown again from page 1. (TTRDM-C06-AC-06)
7. **Given** Pending delete: type 01, still used by transaction category records; Key: F10, **when** the Transaction Type List screen processes these inputs, **then** Type 01 is kept; message starts 'Please delete associated child records first:'. (TTRDM-C06-AC-07)
8. **Given** Pending delete: type 07; Database result: row already removed by another user or other error; Key: F10, **when** the Transaction Type List screen processes these inputs, **then** Message starts 'Delete failed with message:'; no success message. (TTRDM-C06-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C06-N-01**: The system shall delete a transaction type from the list only after the administrator marks exactly one row 'D' and then confirms with nothing changed since the request 'Delete HIGHLIGHTED row ? Press F10 to confirm'; any other confirmation deletes nothing. (restates TTRDM-REQ-F-068, TTRDM-REQ-F-069, TTRDM-REQ-F-070)
- **TTRDM-C06-N-02**: The system shall remove the confirmed transaction type, show 'HIGHLIGHTED row deleted.Hit Enter to continue', and start the list again from the first page. (restates TTRDM-REQ-F-071, TTRDM-REQ-F-072)
- **TTRDM-C06-N-03**: The system shall delete nothing when the delete fails, showing 'Please delete associated child records first:' with the details (and keeping the delete pending) when other records still refer to the type, or 'Delete failed with message:' with the details for any other failure. (restates TTRDM-REQ-F-073, TTRDM-REQ-F-074)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-068** (business rule): The system shall delete a transaction type from the list only after the administrator marks exactly one row 'D' and then confirms with nothing changed since the request 'Delete HIGHLIGHTED row ? Press F10 to confirm'; any other confirmation deletes nothing. *As built today:* When the user marks exactly one listed transaction type with 'D' and presses Enter, the system shall redisplay the current page with that row highlighted and the delete held pending confirmation, without deleting anything. Rules: TTRDM-BR-076.
- **TTRDM-REQ-F-069** (formatting): The system shall delete a transaction type from the list only after the administrator marks exactly one row 'D' and then confirms with nothing changed since the request 'Delete HIGHLIGHTED row ? Press F10 to confirm'; any other confirmation deletes nothing. *As built today:* When a single delete has just been marked with Enter and the search filters are unchanged, the system shall show the message 'Delete HIGHLIGHTED row ? Press F10 to confirm', unless another message has already been set. Rules: TTRDM-BR-077.
- **TTRDM-REQ-F-070** (business rule): The system shall delete a transaction type from the list only after the administrator marks exactly one row 'D' and then confirms with nothing changed since the request 'Delete HIGHLIGHTED row ? Press F10 to confirm'; any other confirmation deletes nothing. *As built today:* If the user presses F10 but no delete is pending, or the type filter, description filter or selected row has changed since the delete was marked, then the system shall treat the key as Enter and shall not delete anything. Rules: TTRDM-BR-078.
- **TTRDM-REQ-F-071** (business rule): The system shall remove the confirmed transaction type, show 'HIGHLIGHTED row deleted.Hit Enter to continue', and start the list again from the first page. *As built today:* When the user presses F10 to confirm a pending delete, the system shall delete the selected transaction type from the transaction type table (CARDDEMO.TRANSACTION_TYPE), commit the change, and show 'HIGHLIGHTED row deleted.Hit Enter to continue'. Rules: TTRDM-BR-079.
- **TTRDM-REQ-F-072** (design note): The system shall remove the confirmed transaction type, show 'HIGHLIGHTED row deleted.Hit Enter to continue', and start the list again from the first page. *As built today:* When a confirmed delete succeeds, the system shall clear its paging and selection state so that the next key press starts again from the first page. Rules: TTRDM-BR-080.
- **TTRDM-REQ-F-073** (error handling): The system shall delete nothing when the delete fails, showing 'Please delete associated child records first:' with the details (and keeping the delete pending) when other records still refer to the type, or 'Delete failed with message:' with the details for any other failure. *As built today:* If the database refuses a confirmed delete because other records still refer to the transaction type, then the system shall show 'Please delete associated child records first:' with the database error details, delete nothing, and keep the delete pending. Rules: TTRDM-BR-081.
- **TTRDM-REQ-F-074** (error handling): The system shall delete nothing when the delete fails, showing 'Please delete associated child records first:' with the details (and keeping the delete pending) when other records still refer to the type, or 'Delete failed with message:' with the details for any other failure. *As built today:* If a confirmed delete fails for any other database reason, then the system shall show 'Delete failed with message:' with the database error details and shall not report the row as deleted. Rules: TTRDM-BR-082.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-076 | Present delete request for confirmation | business rule | WHEN the user marks exactly one listed transaction type with 'D' and presses Enter, THE Transaction Type List screen SHALL redisplay the current page with that row highlighted and the delete held pending confirmation, without deleting anything. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-077 | Prompt delete confirmation | formatting | WHEN a single delete has just been marked with Enter and the search filters are unchanged, THE Transaction Type List screen SHALL show the message 'Delete HIGHLIGHTED row ? Press F10 to confirm', unless another message has already been set. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-078 | Confirm and delete selected transaction type | business rule | WHEN the user presses F10 but no delete is pending, or the type filter, description filter or selected row has changed since the delete was marked, THE Transaction Type List screen SHALL treat the key as Enter and SHALL not delete anything. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-079 | Confirm and delete selected transaction type | business rule | WHEN the user presses F10 to confirm a pending delete, THE Transaction Type List screen SHALL delete the selected transaction type from the transaction type table (CARDDEMO.TRANSACTION_TYPE), commit the change, and show 'HIGHLIGHTED row deleted.Hit Enter to continue'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-080 | Confirm and delete selected transaction type | design note | WHEN a confirmed delete succeeds, THE Transaction Type List screen SHALL clear its paging and selection state so that the next key press starts again from the first page. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-081 | Delete selected transaction type | error handling | WHEN the database refuses a confirmed delete because other records still refer to the transaction type, THE Transaction Type List screen SHALL show 'Please delete associated child records first:' with the database error details, delete nothing, and keep the delete pending. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |
| TTRDM-BR-082 | Delete selected transaction type | error handling | WHEN a confirmed delete fails for any other database reason, THE Transaction Type List screen SHALL show 'Delete failed with message:' with the database error details and SHALL not report the row as deleted. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:663-679, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:791-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:996-1052 |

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

- SME-186: In transaction-type maintenance, a successful description update is saved for good. Should a confirmed delete also be saved for good, and when an update or delete fails, should any partial changes be undone? (Data architect) On TTRDM-BR-076, TTRDM-BR-077, TTRDM-BR-082.
- SME-194: Deleting a transaction type takes two steps: Enter, then F10 to confirm. Reviewers disagreed on whether this rule is critical to the system's core purpose or costly if wrong. Which is it? (Business owner) On TTRDM-BR-080.

### Decision table gaps

None.
