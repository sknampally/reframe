# Requirements: Change or add a transaction type description (TTRDM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

An administrator adds a transaction type that was not found, or changes an existing type's description, and confirms the save. Descriptions are checked before saving. Only a validated, explicitly confirmed description may be saved, and a save that fails or meets a lock must be reported and never treated as done.

**User story:** As a transaction type maintainer, I want to enter or change a transaction type's description and confirm it with F5, so that the transaction type table holds the correct reference data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C10-N-01**: The system shall accept a description of up to 50 characters made only of letters, digits and spaces, asking 'Changes validated.Press F5 to save', and reject any other with 'Transaction Desc can have numbers or alphabets only.' without offering a save. (restates TTRDM-REQ-F-112, TTRDM-REQ-F-113)
- **TTRDM-C10-N-02**: The system shall let the administrator add a transaction type for a code that was not found, prompting 'Enter new transaction type details.'. (restates TTRDM-REQ-F-114)
- **TTRDM-C10-N-03**: The system shall save validated changes only when the administrator explicitly confirms the save, and keep waiting otherwise. (restates TTRDM-REQ-F-115, TTRDM-REQ-F-116)
- **TTRDM-C10-N-04**: The system shall replace an existing type's description with the trimmed new one and report 'Changes committed to database', or add the type with its code and description when it does not yet exist. (restates TTRDM-REQ-F-117, TTRDM-REQ-F-118)
- **TTRDM-C10-N-05**: The system shall not save, and shall tell the administrator, when the save fails: 'Could not lock record for update' and 'Changes unsuccessful' when another user holds the record, or 'Error updating: TRANSACTION_TYPE Table. SQLCODE:…' or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:…' with the database message for any other failure. (restates TTRDM-REQ-F-119, TTRDM-REQ-F-120)

## Requirements

### Requirement 1: TTRDM-REQ-F-112 (business rule)

**Business need (TTRDM-C10-N-01):** The system shall accept a description of up to 50 characters made only of letters, digits and spaces, asking 'Changes validated.Press F5 to save', and reject any other with 'Transaction Desc can have numbers or alphabets only.' without offering a save.

**As built today:** If a changed description contains any character other than letters, digits and spaces, then the system shall reject it with 'Transaction Desc can have numbers or alphabets only.' (unless another message is already pending), mark the description red, and keep state 'E' without offering F5 to save.

#### Acceptance criteria

1. If a changed description contains any character other than letters, digits and spaces, then the system shall reject it with 'Transaction Desc can have numbers or alphabets only.' (unless another message is already pending), mark the description red, and keep state 'E' without offering F5 to save. (rules TTRDM-BR-125)
2. GIVEN Type 01 is fetched with description 'Purchase' and no other message is pending WHEN the administrator changes the description to 'Purchase-Retail' and submits THEN 'Transaction Desc can have numbers or alphabets only.' is shown, the description is marked red, the changes stay not accepted, and Save is not offered (TTRDM-C10-AC-07; TTRDM-BR-125)

### Requirement 2: TTRDM-REQ-F-113 (business rule)

**Business need (TTRDM-C10-N-01):** The system shall accept a description of up to 50 characters made only of letters, digits and spaces, asking 'Changes validated.Press F5 to save', and reject any other with 'Transaction Desc can have numbers or alphabets only.' without offering a save.

**As built today:** When a changed description of up to 50 characters is supplied and holds only letters, digits and spaces, the system shall mark the change validated and awaiting confirmation (state 'N'), show 'Changes validated.Press F5 to save' and offer F5 and F12.

#### Acceptance criteria

1. When a changed description of up to 50 characters is supplied and holds only letters, digits and spaces, the system shall mark the change validated and awaiting confirmation (state 'N'), show 'Changes validated.Press F5 to save' and offer F5 and F12. (rules TTRDM-BR-126, TTRDM-BR-127)
2. GIVEN Shown type: 01 Purchase; New description: Retail Purchase WHEN the Transaction Type Maintenance screen processes these inputs THEN State 'N', prompt 'Changes validated.Press F5 to save'. (TTRDM-C10-AC-01; TTRDM-BR-126) *Legacy interaction: F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN State: R; Description: Retail Purchase; Key: Enter WHEN the Transaction Type Maintenance processes these inputs THEN The message is 'Changes validated.Press F5 to save'. (TTRDM-C10-AC-02; TTRDM-BR-127) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-114 (business rule)

**Business need (TTRDM-C10-N-02):** The system shall let the administrator add a transaction type for a code that was not found, prompting 'Enter new transaction type details.'.

**As built today:** When the operator presses F5 after the searched transaction type code was not found (state 'X'), the system shall switch to creating a new record (state 'R') and show the message 'Enter new transaction type details.'.

#### Acceptance criteria

1. When the operator presses F5 after the searched transaction type code was not found (state 'X'), the system shall switch to creating a new record (state 'R') and show the message 'Enter new transaction type details.'. (rules TTRDM-BR-128)
2. GIVEN Type code searched: 07; Found: No (state 'X'); Key: F5 WHEN the Transaction Type Maintenance processes these inputs THEN The screen asks 'Enter new transaction type details.' for code '07'. (TTRDM-C10-AC-03; TTRDM-BR-128) *Legacy interaction: F5, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TTRDM-REQ-F-115 (business rule)

**Business need (TTRDM-C10-N-03):** The system shall save validated changes only when the administrator explicitly confirms the save, and keep waiting otherwise.

**As built today:** When the operator presses F5 while edited transaction type changes have passed validation but are not yet confirmed (state 'N'), the system shall save the type code and description, redisplay the screen with the outcome and wait for the next input.

#### Acceptance criteria

1. When the operator presses F5 while edited transaction type changes have passed validation but are not yet confirmed (state 'N'), the system shall save the type code and description, redisplay the screen with the outcome and wait for the next input. (rules TTRDM-BR-129, TTRDM-BR-127)
2. GIVEN Type code: 01; New description: Retail Purchase; State: N; Key: F5 WHEN the Transaction Type Maintenance processes these inputs THEN The description of type '01' is saved and the screen is shown again with the result. (TTRDM-C10-AC-04; TTRDM-BR-129) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: TTRDM-REQ-F-116 (business rule)

**Business need (TTRDM-C10-N-03):** The system shall save validated changes only when the administrator explicitly confirms the save, and keep waiting otherwise.

**As built today:** While changes are awaiting confirmation (state 'N'), the system shall keep waiting for confirmation without saving when the operator presses Enter instead of F5.

#### Acceptance criteria

1. While changes are awaiting confirmation (state 'N'), the system shall keep waiting for confirmation without saving when the operator presses Enter instead of F5. (rules TTRDM-BR-130)
2. GIVEN State: N; Key: Enter WHEN the Transaction Type Maintenance processes these inputs THEN Nothing is saved; 'Changes validated.Press F5 to save' is shown again. (TTRDM-C10-AC-05; TTRDM-BR-130) *Legacy interaction: Enter, F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: TTRDM-REQ-F-117 (business rule)

**Business need (TTRDM-C10-N-04):** The system shall replace an existing type's description with the trimmed new one and report 'Changes committed to database', or add the type with its code and description when it does not yet exist.

**As built today:** When the save finds the transaction type already in the table, the system shall replace its description with the new (trimmed) description, commit the change, set the state to done ('C') and show 'Changes committed to database'.

#### Acceptance criteria

1. When the save finds the transaction type already in the table, the system shall replace its description with the new (trimmed) description, commit the change, set the state to done ('C') and show 'Changes committed to database'. (rules TTRDM-BR-131)
2. GIVEN Type 01 exists as 'Purchase' and a change of its description to ' Retail Purchase ' is validated and awaiting confirmation WHEN the administrator confirms the save THEN type 01's description is 'Retail Purchase', the change is committed, the step is done, and 'Changes committed to database' is shown (TTRDM-C10-AC-08; TTRDM-BR-131)

### Requirement 7: TTRDM-REQ-F-118 (business rule)

**Business need (TTRDM-C10-N-04):** The system shall replace an existing type's description with the trimmed new one and report 'Changes committed to database', or add the type with its code and description when it does not yet exist.

**As built today:** When the save finds no row for the transaction type code, the system shall add a new row with the code and description and commit it.

#### Acceptance criteria

1. When the save finds no row for the transaction type code, the system shall add a new row with the code and description and commit it. (rules TTRDM-BR-132)
2. GIVEN Type 09 does not exist and a new entry with code 09 and description 'Cash Advance' is validated and awaiting confirmation WHEN the administrator confirms the save THEN type 09 exists with description 'Cash Advance' and the insert is committed (TTRDM-C10-AC-09; TTRDM-BR-132)

### Requirement 8: TTRDM-REQ-F-119 (error handling)

**Business need (TTRDM-C10-N-05):** The system shall not save, and shall tell the administrator, when the save fails: 'Could not lock record for update' and 'Changes unsuccessful' when another user holds the record, or 'Error updating: TRANSACTION_TYPE Table. SQLCODE:…' or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:…' with the database message for any other failure.

**As built today:** If the database reports the transaction type row is locked by another user (SQLCODE -911), then the system shall not save, set the state to lock error ('L'), show 'Could not lock record for update' and the message 'Changes unsuccessful'.

#### Acceptance criteria

1. If the database reports the transaction type row is locked by another user (SQLCODE -911), then the system shall not save, set the state to lock error ('L'), show 'Could not lock record for update' and the message 'Changes unsuccessful'. (rules TTRDM-BR-133)
2. GIVEN Type code: 01; Database result: -911 WHEN the Transaction Type Maintenance processes these inputs THEN Nothing is saved; 'Could not lock record for update' and 'Changes unsuccessful' are shown. (TTRDM-C10-AC-06; TTRDM-BR-133)

### Requirement 9: TTRDM-REQ-F-120 (error handling)

**Business need (TTRDM-C10-N-05):** The system shall not save, and shall tell the administrator, when the save fails: 'Could not lock record for update' and 'Changes unsuccessful' when another user holds the record, or 'Error updating: TRANSACTION_TYPE Table. SQLCODE:…' or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:…' with the database message for any other failure.

**As built today:** If the update fails with any other database error, or the insert of a new type fails, then the system shall show an error naming the TRANSACTION_TYPE table, the SQLCODE and the database message ('Error updating: TRANSACTION_TYPE Table. SQLCODE:…' or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:…').

#### Acceptance criteria

1. If the update fails with any other database error, or the insert of a new type fails, then the system shall show an error naming the TRANSACTION_TYPE table, the SQLCODE and the database message ('Error updating: TRANSACTION_TYPE Table. SQLCODE:…' or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:…'). (rules TTRDM-BR-134)
2. GIVEN A validated change to existing type 01 (or a new type 09) is awaiting confirmation and the database update (or insert) fails with an error other than a lock WHEN the administrator confirms the save THEN the error 'Error updating: TRANSACTION_TYPE Table. SQLCODE:' (or 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:') is shown with the SQLCODE and the database message (TTRDM-C10-AC-10; TTRDM-BR-134)
