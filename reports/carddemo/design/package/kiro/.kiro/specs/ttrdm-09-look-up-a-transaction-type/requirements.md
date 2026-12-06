# Requirements: Look up a transaction type (TTRDM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

An administrator enters a transaction type code and sees its stored description, or is told that no such type exists and offered the chance to add it. It must show exactly what is stored for that code. A failed lookup must never pass for a found record.

**User story:** As a transaction type maintainer, I want to enter a transaction type code and see its stored description, so that I can decide whether to change, delete or add it.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C09-N-01**: The system shall look up the entered transaction type code and, when found, show its code and stored description with only the description editable and delete and cancel offered, keeping those values as the originals to compare changes against. (restates TTRDM-REQ-F-108, TTRDM-REQ-F-111)
- **TTRDM-C09-N-02**: The system shall tell the administrator 'No record found for this key in database' when the code does not exist, prompting 'Press F05 to add. F12 to cancel' and offering add and cancel. (restates TTRDM-REQ-F-109)
- **TTRDM-C09-N-03**: The system shall report a failed lookup with 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' and the error details, and treat the type as not found. (restates TTRDM-REQ-F-110)

## Requirements

### Requirement 1: TTRDM-REQ-F-108 (business rule)

**Business need (TTRDM-C09-N-01):** The system shall look up the entered transaction type code and, when found, show its code and stored description with only the description editable and delete and cancel offered, keeping those values as the originals to compare changes against.

**As built today:** When a user enters a transaction type code that passes the code checks and no details are shown yet, the system shall look the code up in the transaction type table and, if found, show its code and description in state 'S', with only the description editable and F4 (delete) and F12 (cancel) offered.

#### Acceptance criteria

1. When a user enters a transaction type code that passes the code checks and no details are shown yet, the system shall look the code up in the transaction type table and, if found, show its code and description in state 'S', with only the description editable and F4 (delete) and F12 (cancel) offered. (rules TTRDM-BR-121)
2. GIVEN Type 01 exists with description 'Purchase' and no details are shown yet WHEN the administrator enters type code 01 and submits THEN code 01 and description 'Purchase' are shown, only the description can be edited, and only Delete and Cancel are offered (TTRDM-C09-AC-04; TTRDM-BR-121)

### Requirement 2: TTRDM-REQ-F-109 (business rule)

**Business need (TTRDM-C09-N-02):** The system shall tell the administrator 'No record found for this key in database' when the code does not exist, prompting 'Press F05 to add. F12 to cancel' and offering add and cancel.

**As built today:** When the lookup finds no row for the entered code, the system shall show 'No record found for this key in database' (unless another message is already pending), set state 'X', show the prompt 'Press F05 to add. F12 to cancel', and offer F5 and F12.

#### Acceptance criteria

1. When the lookup finds no row for the entered code, the system shall show 'No record found for this key in database' (unless another message is already pending), set state 'X', show the prompt 'Press F05 to add. F12 to cancel', and offer F5 and F12. (rules TTRDM-BR-122)
2. GIVEN Transaction type code entered: 07; Table row for '07': none WHEN the Transaction Type Maintenance screen processes these inputs THEN Message 'No record found for this key in database', state 'X', prompt 'Press F05 to add. F12 to cancel'. (TTRDM-C09-AC-01; TTRDM-BR-122) *Legacy interaction: F05, F12, F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-110 (error handling)

**Business need (TTRDM-C09-N-03):** The system shall report a failed lookup with 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' and the error details, and treat the type as not found.

**As built today:** If the transaction type lookup fails with a database error, then the system shall show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code and database message, and treat the type as not found (state 'X').

#### Acceptance criteria

1. If the transaction type lookup fails with a database error, then the system shall show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code and database message, and treat the type as not found (state 'X'). (rules TTRDM-BR-123)
2. GIVEN Reading the transaction type table fails with a database error WHEN the administrator enters type code 01 and submits THEN 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' is shown followed by the error code and database message, and the screen treats the type as not found (TTRDM-C09-AC-05; TTRDM-BR-123)

### Requirement 4: TTRDM-REQ-F-111 (design note)

**Business need (TTRDM-C09-N-01):** The system shall look up the entered transaction type code and, when found, show its code and stored description with only the description editable and delete and cancel offered, keeping those values as the originals to compare changes against.

**As built today:** The system shall clear any previously held original details and information message before each lookup, and keep the fetched code and description (up to the description's stored length) as the original values only when a row is found.

#### Acceptance criteria

1. The system shall clear any previously held original details and information message before each lookup, and keep the fetched code and description (up to the description's stored length) as the original values only when a row is found. (rules TTRDM-BR-124)
2. GIVEN Previously shown type: 01 Purchase; New code entered: 03; Table row: 03 Credit WHEN the Transaction Type Lookup processes these inputs THEN Original values become '03' / 'Credit'. (TTRDM-C09-AC-02; TTRDM-BR-124) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Previously shown type: 01 Purchase; New code entered: 07 (not in table) WHEN the Transaction Type Lookup processes these inputs THEN Original values are left empty; nothing from '01' is kept. (TTRDM-C09-AC-03; TTRDM-BR-124) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
