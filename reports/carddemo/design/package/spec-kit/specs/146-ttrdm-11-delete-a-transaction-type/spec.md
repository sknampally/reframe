# Feature specification: Delete a transaction type

**Feature:** TTRDM-C11 · Transaction Type Reference Data Maintenance · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C11)

As a transaction type maintainer, I want to delete a transaction type after confirming with F4, so that obsolete type codes are removed from the reference table.

An administrator deletes the transaction type shown on the maintenance screen, confirming the delete before it happens. It must never delete without that confirmation, never delete a type other records still depend on, and never report a failed delete as done.

**Acceptance scenarios:**

1. **Given** Screen state: details of type '01' shown; Key: F4, **when** the Transaction Type Maintenance screen processes these inputs, **then** Type '01' stays on screen with the message 'Delete this record ? Press F4 to confirm'; nothing is deleted yet. (TTRDM-C11-AC-01)
2. **Given** Screen state: 'Delete this record ? Press F4 to confirm' shown for type '01'; Key: F4, **when** the Transaction Type Maintenance processes these inputs, **then** A delete of type '01' is attempted and its outcome is shown. (TTRDM-C11-AC-02)
3. **Given** Type: '01'; Other records using type '01': none, **when** the Transaction Type Maintenance processes these inputs, **then** Type '01' is removed and committed; message 'Delete successful.'. (TTRDM-C11-AC-03)
4. **Given** Type 01 is shown, the delete confirmation is showing, and other records still depend on type 01, **when** the administrator confirms the delete, **then** type 01 still exists and 'Please delete associated child records first:SQLCODE :' is shown followed by -532 and the database's message (TTRDM-C11-AC-04)
5. **Given** Type 01 is shown, the delete confirmation is showing, and the delete fails for a database reason other than dependent records, **when** the administrator confirms the delete, **then** the delete is marked failed, 'Delete failed with message:SQLCODE :' is shown with the code and the database's message, the information message is 'Changes unsuccessful', and the type code is highlighted in red (TTRDM-C11-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C11-N-01**: The system shall delete the shown transaction type only after the administrator asks to delete it and then confirms at 'Delete this record ? Press F4 to confirm', reporting 'Delete successful.' and returning to the search on the next action. (restates TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123)
- **TTRDM-C11-N-02**: The system shall keep a transaction type that other records still depend on, showing 'Please delete associated child records first:SQLCODE :' with the code and the database's message. (restates TTRDM-REQ-F-124)
- **TTRDM-C11-N-03**: The system shall report any other delete failure with 'Delete failed with message:SQLCODE :' with the code and the database's message, show 'Changes unsuccessful' and highlight the type code. (restates TTRDM-REQ-F-125)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-121** (business rule): The system shall delete the shown transaction type only after the administrator asks to delete it and then confirms at 'Delete this record ? Press F4 to confirm', reporting 'Delete successful.' and returning to the search on the next action. *As built today:* When a transaction type's details are shown and the user presses F4, the system shall ask for confirmation with the message 'Delete this record ? Press F4 to confirm' and keep showing the record. Rules: TTRDM-BR-135.
- **TTRDM-REQ-F-122** (business rule): The system shall delete the shown transaction type only after the administrator asks to delete it and then confirms at 'Delete this record ? Press F4 to confirm', reporting 'Delete successful.' and returning to the search on the next action. *As built today:* When the user presses F4 again while the delete confirmation is showing, the system shall delete that transaction type from the transaction type table (CARDDEMO.TRANSACTION_TYPE) and show the result on the screen. Rules: TTRDM-BR-136.
- **TTRDM-REQ-F-123** (business rule): The system shall delete the shown transaction type only after the administrator asks to delete it and then confirms at 'Delete this record ? Press F4 to confirm', reporting 'Delete successful.' and returning to the search on the next action. *As built today:* When the delete succeeds, the system shall commit the change, mark the delete as done ('7') and show 'Delete successful.', and the next key pressed shall return the screen to the search prompt. Rules: TTRDM-BR-137.
- **TTRDM-REQ-F-124** (error handling): The system shall keep a transaction type that other records still depend on, showing 'Please delete associated child records first:SQLCODE :' with the code and the database's message. *As built today:* If the database refuses the delete because other records still depend on the type (SQLCODE -532), then the system shall show 'Please delete associated child records first:SQLCODE :' followed by the code and the database's message, and keep the type. Rules: TTRDM-BR-138.
- **TTRDM-REQ-F-125** (error handling): The system shall report any other delete failure with 'Delete failed with message:SQLCODE :' with the code and the database's message, show 'Changes unsuccessful' and highlight the type code. *As built today:* If the delete fails for any other database reason, then the system shall mark the delete as failed ('6'), show 'Delete failed with message:SQLCODE :' with the code and the database's message, show 'Changes unsuccessful' as the information message and highlight the type code in red. Rules: TTRDM-BR-139.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-135 | Request delete confirmation | business rule | WHEN a transaction type's details are shown and the user presses F4, THE Transaction Type Maintenance screen SHALL ask for confirmation with the message 'Delete this record ? Press F4 to confirm' and SHALL keep showing the record. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:582-602, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234 |
| TTRDM-BR-136 | Execute confirmed deletion | business rule | WHEN the user presses F4 again while the delete confirmation is showing, THE Transaction Type Maintenance SHALL delete that transaction type from the transaction type table (CARDDEMO.TRANSACTION_TYPE) and show the result on the screen. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:582-602, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234 |
| TTRDM-BR-137 | Delete transaction type | business rule | WHEN the delete succeeds, THE Transaction Type Maintenance SHALL commit the change, mark the delete as done ('7') and show 'Delete successful.'; the next key pressed SHALL return the screen to the search prompt. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:582-602, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234 |
| TTRDM-BR-138 | Delete transaction type | error handling | WHEN the database refuses the delete because other records still depend on the type (SQLCODE -532), THE Transaction Type Maintenance SHALL show 'Please delete associated child records first:SQLCODE :' followed by the code and the database's message, and SHALL keep the type. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:582-602, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234 |
| TTRDM-BR-139 | Delete transaction type | error handling | WHEN the delete fails for any other database reason, THE Transaction Type Maintenance SHALL mark the delete as failed ('6'), show 'Delete failed with message:SQLCODE :' with the code and the database's message, show 'Changes unsuccessful' as the information message and highlight the type code in red. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:582-602, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234 |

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

- SME-200: When deleting a transaction type is blocked because other records depend on it, what should the operator see, and what should they be able to do next? (Business analyst) On TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137, TTRDM-BR-139.
- SME-203: Is the rule "deleting a transaction type needs confirmation and is blocked if other records depend on it" critical to the system's core purpose, or a rule that would be costly to get wrong (top priority)? (Business owner) On TTRDM-BR-139.
- DEF-070: Is this intended? When the delete is blocked by dependent records (SQLCODE -532), the program does not mark the delete as failed: it stays in the 'start delete' state ('8'). So the information line falls back to 'Enter transaction type to be maintained', the type code is not shown in red, and the screen is not reset on the next key press as it is after other failures. The message for that case also adds the database's error text twice, and the result can be cut off at the 75-character limit of the message field. (Subject-matter expert) On TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137, TTRDM-BR-139.

### Decision table gaps

- Outcome of a confirmed delete: The rules give no resulting state for a delete refused because of dependent records.
