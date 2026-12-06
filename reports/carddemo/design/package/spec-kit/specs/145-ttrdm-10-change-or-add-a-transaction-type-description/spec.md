# Feature specification: Change or add a transaction type description

**Feature:** TTRDM-C10 · Transaction Type Reference Data Maintenance · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C10)

As a transaction type maintainer, I want to enter or change a transaction type's description and confirm it with F5, so that the transaction type table holds the correct reference data.

An administrator adds a transaction type that was not found, or changes an existing type's description, and confirms the save. Descriptions are checked before saving. Only a validated, explicitly confirmed description may be saved, and a save that fails or meets a lock must be reported and never treated as done.

**Acceptance scenarios:**

1. **Given** Shown type: 01 Purchase; New description: Retail Purchase, **when** the Transaction Type Maintenance screen processes these inputs, **then** State 'N', prompt 'Changes validated.Press F5 to save'. (TTRDM-C10-AC-01)
2. **Given** State: R; Description: Retail Purchase; Key: Enter, **when** the Transaction Type Maintenance processes these inputs, **then** The message is 'Changes validated.Press F5 to save'. (TTRDM-C10-AC-02)
3. **Given** Type code searched: 07; Found: No (state 'X'); Key: F5, **when** the Transaction Type Maintenance processes these inputs, **then** The screen asks 'Enter new transaction type details.' for code '07'. (TTRDM-C10-AC-03)
4. **Given** Type code: 01; New description: Retail Purchase; State: N; Key: F5, **when** the Transaction Type Maintenance processes these inputs, **then** The description of type '01' is saved and the screen is shown again with the result. (TTRDM-C10-AC-04)
5. **Given** State: N; Key: Enter, **when** the Transaction Type Maintenance processes these inputs, **then** Nothing is saved; 'Changes validated.Press F5 to save' is shown again. (TTRDM-C10-AC-05)
6. **Given** Type code: 01; Database result: -911, **when** the Transaction Type Maintenance processes these inputs, **then** Nothing is saved; 'Could not lock record for update' and 'Changes unsuccessful' are shown. (TTRDM-C10-AC-06)
7. **Given** Type 01 is fetched with description 'Purchase' and no other message is pending, **when** the administrator changes the description to 'Purchase-Retail' and submits, **then** 'Transaction Desc can have numbers or alphabets only.' is shown, the description is marked red, the changes stay not accepted, and Save is not offered (TTRDM-C10-AC-07)
8. **Given** Type 01 exists as 'Purchase' and a change of its description to ' Retail Purchase ' is validated and awaiting confirmation, **when** the administrator confirms the save, **then** type 01's description is 'Retail Purchase', the change is committed, the step is done, and 'Changes committed to database' is shown (TTRDM-C10-AC-08)
9. **Given** Type 09 does not exist and a new entry with code 09 and description 'Cash Advance' is validated and awaiting confirmation, **when** the administrator confirms the save, **then** type 09 exists with description 'Cash Advance' and the insert is committed (TTRDM-C10-AC-09)
10. **Given** A validated change to existing type 01 (or a new type 09) is awaiting confirmation and the database update (or insert) fails with an error other than a lock, **when** the administrator confirms the save, **then** the error 'Error updating: TRANSACTION_TYPE Table. SQLCODE:' (or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:') is shown with the SQLCODE and the database message (TTRDM-C10-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C10-N-01**: The system shall accept a description of up to 50 characters made only of letters, digits and spaces, asking 'Changes validated.Press F5 to save', and reject any other with 'Transaction Desc can have numbers or alphabets only.' without offering a save. (restates TTRDM-REQ-F-112, TTRDM-REQ-F-113)
- **TTRDM-C10-N-02**: The system shall let the administrator add a transaction type for a code that was not found, prompting 'Enter new transaction type details.'. (restates TTRDM-REQ-F-114)
- **TTRDM-C10-N-03**: The system shall save validated changes only when the administrator explicitly confirms the save, and keep waiting otherwise. (restates TTRDM-REQ-F-115, TTRDM-REQ-F-116)
- **TTRDM-C10-N-04**: The system shall replace an existing type's description with the trimmed new one and report 'Changes committed to database', or add the type with its code and description when it does not yet exist. (restates TTRDM-REQ-F-117, TTRDM-REQ-F-118)
- **TTRDM-C10-N-05**: The system shall not save, and shall tell the administrator, when the save fails: 'Could not lock record for update' and 'Changes unsuccessful' when another user holds the record, or 'Error updating: TRANSACTION_TYPE Table. SQLCODE:…' or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:…' with the database message for any other failure. (restates TTRDM-REQ-F-119, TTRDM-REQ-F-120)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-112** (business rule): The system shall accept a description of up to 50 characters made only of letters, digits and spaces, asking 'Changes validated.Press F5 to save', and reject any other with 'Transaction Desc can have numbers or alphabets only.' without offering a save. *As built today:* If a changed description contains any character other than letters, digits and spaces, then the system shall reject it with 'Transaction Desc can have numbers or alphabets only.' (unless another message is already pending), mark the description red, and keep state 'E' without offering F5 to save. Rules: TTRDM-BR-125.
- **TTRDM-REQ-F-113** (business rule): The system shall accept a description of up to 50 characters made only of letters, digits and spaces, asking 'Changes validated.Press F5 to save', and reject any other with 'Transaction Desc can have numbers or alphabets only.' without offering a save. *As built today:* When a changed description of up to 50 characters is supplied and holds only letters, digits and spaces, the system shall mark the change validated and awaiting confirmation (state 'N'), show 'Changes validated.Press F5 to save' and offer F5 and F12. Rules: TTRDM-BR-126, TTRDM-BR-127.
- **TTRDM-REQ-F-114** (business rule): The system shall let the administrator add a transaction type for a code that was not found, prompting 'Enter new transaction type details.'. *As built today:* When the operator presses F5 after the searched transaction type code was not found (state 'X'), the system shall switch to creating a new record (state 'R') and show the message 'Enter new transaction type details.'. Rules: TTRDM-BR-128.
- **TTRDM-REQ-F-115** (business rule): The system shall save validated changes only when the administrator explicitly confirms the save, and keep waiting otherwise. *As built today:* When the operator presses F5 while edited transaction type changes have passed validation but are not yet confirmed (state 'N'), the system shall save the type code and description, redisplay the screen with the outcome and wait for the next input. Rules: TTRDM-BR-129, TTRDM-BR-127.
- **TTRDM-REQ-F-116** (business rule): The system shall save validated changes only when the administrator explicitly confirms the save, and keep waiting otherwise. *As built today:* While changes are awaiting confirmation (state 'N'), the system shall keep waiting for confirmation without saving when the operator presses Enter instead of F5. Rules: TTRDM-BR-130.
- **TTRDM-REQ-F-117** (business rule): The system shall replace an existing type's description with the trimmed new one and report 'Changes committed to database', or add the type with its code and description when it does not yet exist. *As built today:* When the save finds the transaction type already in the table, the system shall replace its description with the new (trimmed) description, commit the change, set the state to done ('C') and show 'Changes committed to database'. Rules: TTRDM-BR-131.
- **TTRDM-REQ-F-118** (business rule): The system shall replace an existing type's description with the trimmed new one and report 'Changes committed to database', or add the type with its code and description when it does not yet exist. *As built today:* When the save finds no row for the transaction type code, the system shall add a new row with the code and description and commit it. Rules: TTRDM-BR-132.
- **TTRDM-REQ-F-119** (error handling): The system shall not save, and shall tell the administrator, when the save fails: 'Could not lock record for update' and 'Changes unsuccessful' when another user holds the record, or 'Error updating: TRANSACTION_TYPE Table. SQLCODE:…' or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:…' with the database message for any other failure. *As built today:* If the database reports the transaction type row is locked by another user (SQLCODE -911), then the system shall not save, set the state to lock error ('L'), show 'Could not lock record for update' and the message 'Changes unsuccessful'. Rules: TTRDM-BR-133.
- **TTRDM-REQ-F-120** (error handling): The system shall not save, and shall tell the administrator, when the save fails: 'Could not lock record for update' and 'Changes unsuccessful' when another user holds the record, or 'Error updating: TRANSACTION_TYPE Table. SQLCODE:…' or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:…' with the database message for any other failure. *As built today:* If the update fails with any other database error, or the insert of a new type fails, then the system shall show an error naming the TRANSACTION_TYPE table, the SQLCODE and the database message ('Error updating: TRANSACTION_TYPE Table. SQLCODE:…' or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:…'). Rules: TTRDM-BR-134.

### Business rules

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

- SME-195: When a transaction type is edited and the description is missing or contains characters other than letters and numbers, what message should the operator see? (Business analyst) On TTRDM-BR-126.
- SME-196: On the transaction type maintenance screen, two change outcomes ('L' and 'F') are both labelled only as "changes failed". What different business situations do they represent, and should the new system tell them apart? (Business analyst) On TTRDM-BR-126.
- SME-198: When saving a change to a transaction type, when should the operator see "Update of record failed" and when should they be told someone else changed the record first? How should that conflict be detected, and what exact wording should the second message use? (Business analyst) On TTRDM-BR-129, TTRDM-BR-131, TTRDM-BR-134.
- SME-199: When a transaction type description is saved, the stored length is the full width of the field rather than the length of the text entered. Is this intended, or should the stored length match the actual text? (Data owner) On TTRDM-BR-129, TTRDM-BR-131, TTRDM-BR-134.
- SME-202: Is the rule "saving a transaction type needs confirmation, then updates the record or adds it if it does not exist" critical to the system's core purpose, or a rule that would be costly to get wrong (top priority)? (Business owner) On TTRDM-BR-132.
- DEF-069: Is this intended? The error messages for update and insert failures are written over the 'Update of record failed' flag text, so the later check never sees the failure and the state becomes 'C' with 'Changes committed to database' even though nothing was saved; the insert-failure message also shows the update's SQLCODE (100), not the insert's. The 'Record changed by some one else' state is tested but never set. (Subject-matter expert) On TTRDM-BR-129, TTRDM-BR-131, TTRDM-BR-132, TTRDM-BR-134.

### Decision table gaps

- Outcome of saving a transaction type on F5: The rules give no state or message shown after a successful insert of a new type (R4 gives 'C' and 'Changes committed to database' only for an update).
- Outcome of saving a transaction type on F5: The rules give no state for a failed update or insert other than the lock error; R20 mentions a failed update state 'F' that no save rule sets.
