# Feature specification: Look up a transaction type

**Feature:** TTRDM-C09 · Transaction Type Reference Data Maintenance · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C09)

As a transaction type maintainer, I want to enter a transaction type code and see its stored description, so that I can decide whether to change, delete or add it.

An administrator enters a transaction type code and sees its stored description, or is told that no such type exists and offered the chance to add it. It must show exactly what is stored for that code. A failed lookup must never pass for a found record.

**Acceptance scenarios:**

1. **Given** Transaction type code entered: 07; Table row for '07': none, **when** the Transaction Type Maintenance screen processes these inputs, **then** Message 'No record found for this key in database', state 'X', prompt 'Press F05 to add. F12 to cancel'. (TTRDM-C09-AC-01)
2. **Given** Previously shown type: 01 Purchase; New code entered: 03; Table row: 03 Credit, **when** the Transaction Type Lookup processes these inputs, **then** Original values become '03' / 'Credit'. (TTRDM-C09-AC-02)
3. **Given** Previously shown type: 01 Purchase; New code entered: 07 (not in table), **when** the Transaction Type Lookup processes these inputs, **then** Original values are left empty; nothing from '01' is kept. (TTRDM-C09-AC-03)
4. **Given** Type 01 exists with description 'Purchase' and no details are shown yet, **when** the administrator enters type code 01 and submits, **then** code 01 and description 'Purchase' are shown, only the description can be edited, and only Delete and Cancel are offered (TTRDM-C09-AC-04)
5. **Given** Reading the transaction type table fails with a database error, **when** the administrator enters type code 01 and submits, **then** 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' is shown followed by the error code and database message, and the screen treats the type as not found (TTRDM-C09-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C09-N-01**: The system shall look up the entered transaction type code and, when found, show its code and stored description with only the description editable and delete and cancel offered, keeping those values as the originals to compare changes against. (restates TTRDM-REQ-F-108, TTRDM-REQ-F-111)
- **TTRDM-C09-N-02**: The system shall tell the administrator 'No record found for this key in database' when the code does not exist, prompting 'Press F05 to add. F12 to cancel' and offering add and cancel. (restates TTRDM-REQ-F-109)
- **TTRDM-C09-N-03**: The system shall report a failed lookup with 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' and the error details, and treat the type as not found. (restates TTRDM-REQ-F-110)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-108** (business rule): The system shall look up the entered transaction type code and, when found, show its code and stored description with only the description editable and delete and cancel offered, keeping those values as the originals to compare changes against. *As built today:* When a user enters a transaction type code that passes the code checks and no details are shown yet, the system shall look the code up in the transaction type table and, if found, show its code and description in state 'S', with only the description editable and F4 (delete) and F12 (cancel) offered. Rules: TTRDM-BR-121.
- **TTRDM-REQ-F-109** (business rule): The system shall tell the administrator 'No record found for this key in database' when the code does not exist, prompting 'Press F05 to add. F12 to cancel' and offering add and cancel. *As built today:* When the lookup finds no row for the entered code, the system shall show 'No record found for this key in database' (unless another message is already pending), set state 'X', show the prompt 'Press F05 to add. F12 to cancel', and offer F5 and F12. Rules: TTRDM-BR-122.
- **TTRDM-REQ-F-110** (error handling): The system shall report a failed lookup with 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' and the error details, and treat the type as not found. *As built today:* If the transaction type lookup fails with a database error, then the system shall show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code and database message, and treat the type as not found (state 'X'). Rules: TTRDM-BR-123.
- **TTRDM-REQ-F-111** (design note): The system shall look up the entered transaction type code and, when found, show its code and stored description with only the description editable and delete and cancel offered, keeping those values as the originals to compare changes against. *As built today:* The system shall clear any previously held original details and information message before each lookup, and keep the fetched code and description (up to the description's stored length) as the original values only when a row is found. Rules: TTRDM-BR-124.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-121 | Look up transaction type on search | business rule | WHEN a user enters a transaction type code that passes the code checks and no details are shown yet, THE Transaction Type Maintenance screen SHALL look the code up in the transaction type table and, if found, show its code and description in state 'S', with only the description editable and F4 (delete) and F12 (cancel) offered. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |
| TTRDM-BR-122 | Report transaction type not found | business rule | WHEN the lookup finds no row for the entered code, THE Transaction Type Maintenance screen SHALL show 'No record found for this key in database' (unless another message is already pending), set state 'X', show the prompt 'Press F05 to add. F12 to cancel', and offer F5 and F12. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |
| TTRDM-BR-123 | Report transaction type not found | error handling | WHEN the transaction type lookup fails with a database error, THE Transaction Type Maintenance screen SHALL show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code and database message, and treat the type as not found (state 'X'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |
| TTRDM-BR-124 | Look up transaction type by entered code | design note | THE Transaction Type Lookup SHALL clear any previously held original details and information message before each lookup, and keep the fetched code and description (up to the description's stored length) as the original values only when a row is found. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |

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

- SME-197: When looking up a transaction type fails for a reason other than "found" or "not found" (for example, a system error), what should the operator see and be able to do? (Business analyst) On TTRDM-BR-122, TTRDM-BR-123, TTRDM-BR-124.
- DEF-071: Is this intended? The found flag is never cleared before a lookup: on F12 from a pending save or delete it is forced on before the re-read, so a type deleted meanwhile or a failed read still shows state 'S'; on Enter a database error leaves state 'X' and offers 'Press F05 to add. F12 to cancel' as if the type were simply missing. (Subject-matter expert) On TTRDM-BR-122, TTRDM-BR-123, TTRDM-BR-124.

### Decision table gaps

None.
