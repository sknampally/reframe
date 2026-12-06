# Feature specification: Confirm and record a new transaction

**Feature:** OTEI-C08 · Online Transaction Entry and Inquiry · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (OTEI-C08)

As a user adding a credit card transaction online, I want to confirm the entry before it is stored and receive its new transaction ID, so that the transaction master is kept current with real-time entries I have approved.

Stores a checked transaction once the user confirms it, and gives it the next 16-digit transaction ID, which is shown to the user. Every entered detail is recorded as entered, and the amount is kept as a signed value with two decimals. Nothing may be stored without a 'Y' confirmation.

**Acceptance scenarios:**

1. **Given** All fields: valid; Confirm: 'y', **when** the Transaction Add screen processes these inputs, **then** The transaction is written to the transaction file (OTEI-C08-AC-01)
2. **Given** All fields: valid; Confirm: blank, **when** the Transaction Add screen processes these inputs, **then** 'Confirm to add this transaction...' is shown; nothing is written (OTEI-C08-AC-02)
3. **Given** All fields: valid; Confirm: 'N', **when** the Transaction Add screen processes these inputs, **then** 'Confirm to add this transaction...' is shown; nothing is written (OTEI-C08-AC-03)
4. **Given** an entry with Amount '-00000125.50' that passes every check, **when** the entry is checked, **then** the amount is shown as -00000125.50 and, once confirmed, stored as the signed value -125.50 (OTEI-C08-AC-04)
5. **Given** the highest transaction ID on file is 0000000000000041, and in a second case no transactions are on file, **when** a confirmed transaction is added, **then** it gets ID 0000000000000042 in the first case and 0000000000000001 in the second (OTEI-C08-AC-05)
6. **Given** a confirmed entry for card 4111111111111111 with type 01, category 0001, source 'POS TERM', description 'Coffee', amount +00000004.50, merchant 000000123 'Cafe' 'Austin' '78701', origination date 2026-11-30 and processing date 2026-12-01, **when** the transaction is added, **then** the stored transaction holds exactly those values, with the origination timestamp from 2026-11-30 and the processing timestamp from 2026-12-01 (OTEI-C08-AC-06)
7. **Given** a confirmed transaction that is given ID 0000000000000042, **when** it is stored successfully, **then** the entry fields are cleared and 'Transaction added successfully. Your Tran ID is 0000000000000042.' is shown as a success (green) message (OTEI-C08-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C08-N-01**: The system shall add a checked transaction only when the user confirms with 'Y' or 'y'; with 'N', 'n' or blank it shall add nothing and ask 'Confirm to add this transaction...'. (restates OTEI-REQ-F-083, OTEI-REQ-F-084)
- **OTEI-C08-N-02**: The system shall give each added transaction the next transaction ID, one more than the highest existing ID (1 when there are none), as 16 digits with leading zeros. (restates OTEI-REQ-F-086)
- **OTEI-C08-N-03**: The system shall record the entered card number, type, category, source, description, signed amount with 2 decimals, merchant ID, name, city and ZIP, and the entered origination and processing dates on the new transaction. (restates OTEI-REQ-F-085, OTEI-REQ-F-087)
- **OTEI-C08-N-04**: The system shall confirm a successful add with 'Transaction added successfully. Your Tran ID is <id>.' and clear the entry. (restates OTEI-REQ-F-088)

## Requirements

### Functional requirements

- **OTEI-REQ-F-083** (business rule): The system shall add a checked transaction only when the user confirms with 'Y' or 'y'; with 'N', 'n' or blank it shall add nothing and ask 'Confirm to add this transaction...'. *As built today:* When every entry check passes and the Confirm field is 'Y' or 'y', the system shall add the new transaction. Rules: OTEI-BR-083.
- **OTEI-REQ-F-084** (business rule): The system shall add a checked transaction only when the user confirms with 'Y' or 'y'; with 'N', 'n' or blank it shall add nothing and ask 'Confirm to add this transaction...'. *As built today:* When every entry check passes and the Confirm field is 'N', 'n' or blank, the system shall write nothing and redisplay the screen with 'Confirm to add this transaction...' and the cursor on the Confirm field. Rules: OTEI-BR-084.
- **OTEI-REQ-F-085** (design note): The system shall record the entered card number, type, category, source, description, signed amount with 2 decimals, merchant ID, name, city and ZIP, and the entered origination and processing dates on the new transaction. *As built today:* When the amount passes all checks, the system shall convert it to a signed number with 2 decimals, redisplay it in the form +99999999.99, and store that signed value as the transaction amount. Rules: OTEI-BR-085.
- **OTEI-REQ-F-086** (business rule): The system shall give each added transaction the next transaction ID, one more than the highest existing ID (1 when there are none), as 16 digits with leading zeros. *As built today:* When a confirmed transaction is added, the system shall give it the next transaction ID, one more than the highest ID on the transaction file (1 when the file is empty), shown as 16 digits with leading zeros. Rules: OTEI-BR-086.
- **OTEI-REQ-F-087** (design note): The system shall record the entered card number, type, category, source, description, signed amount with 2 decimals, merchant ID, name, city and ZIP, and the entered origination and processing dates on the new transaction. *As built today:* When a confirmed transaction is added, the system shall record the entered card number, type, category, source, description, amount, merchant ID, name, city and zip, and the entered original and processing dates (YYYY-MM-DD) as the record's timestamps. Rules: OTEI-BR-087.
- **OTEI-REQ-F-088** (formatting): The system shall confirm a successful add with 'Transaction added successfully. Your Tran ID is <id>.' and clear the entry. *As built today:* When the new transaction is stored successfully, the system shall clear the entry fields and show in green 'Transaction added successfully. Your Tran ID is <id>.' Rules: OTEI-BR-088.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-083 | Add transaction when confirmed | business rule | WHEN every entry check passes and the Confirm field is 'Y' or 'y', THE Transaction Add screen SHALL add the new transaction. | high | app/cbl/COTRN02C.cbl:164-181, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-084 | Prompt for confirmation | business rule | WHEN every entry check passes and the Confirm field is 'N', 'n' or blank, THE Transaction Add screen SHALL write nothing and redisplay the screen with 'Confirm to add this transaction...' and the cursor on the Confirm field. | high | app/cbl/COTRN02C.cbl:164-181, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-085 | Normalise entered amount | design note | WHEN the amount passes all checks, THE Transaction Add screen SHALL convert it to a signed number with 2 decimals, redisplay it in the form +99999999.99, and store that signed value as the transaction amount (TRAN-AMT). | high | app/cbl/COTRN02C.cbl:339-351, app/cbl/COTRN02C.cbl:383-386, app/cbl/COTRN02C.cbl:456-458, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-086 | Transaction record creation and outcome | business rule | WHEN a confirmed transaction is added, THE Transaction Add screen SHALL give it the next transaction ID, one more than the highest ID on the transaction file (1 when the file is empty), shown as 16 digits with leading zeros. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:673-693, app/cbl/COTRN02C.cbl:711-734, app/cbl/COTRN02C.cbl:57 |
| OTEI-BR-087 | Transaction record creation and outcome | design note | WHEN a confirmed transaction is added, THE Transaction Add screen SHALL record the entered card number, type, category, source, description, amount, merchant ID, name, city and zip, and the entered original and processing dates (YYYY-MM-DD) as the record's timestamps. | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:673-693, app/cbl/COTRN02C.cbl:711-734, app/cbl/COTRN02C.cbl:57 |
| OTEI-BR-088 | Confirm successful transaction addition | formatting | WHEN the new transaction is stored successfully, THE Transaction Add screen SHALL clear the entry fields and show in green 'Transaction added successfully. Your Tran ID is <id>.' | high | app/cbl/COTRN02C.cbl:442-466, app/cbl/COTRN02C.cbl:673-693, app/cbl/COTRN02C.cbl:711-734, app/cbl/COTRN02C.cbl:57 |

### Key entities

- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CVACT01Y (working storage)

### Needs clarification

- SME-178: When adding a transaction: (a) the origination and processing dates are accepted even when the date check flags them with message code 2513 ('outside the supported range') — what does that code mean, and should such dates still be accepted? (b) Should the processing date have to be on or after the origination date? (Card operations SME) On OTEI-BR-085.
- SME-179: What type and length must a newly generated transaction ID have? (Data architect) On OTEI-BR-088, OTEI-BR-083, OTEI-BR-084.
- SME-180: When saving a new transaction fails for a reason other than a duplicate transaction ID, what message should the user see, and what should the system do? (Business analyst) On OTEI-BR-088, OTEI-BR-083, OTEI-BR-084.
- SME-181: New transactions store the entered origination and processing dates (YYYY-MM-DD) as timestamps. What should the time part of those timestamps be? (Data architect) On OTEI-BR-088, OTEI-BR-083, OTEI-BR-084.
- DEF-079: Is this intended? The new ID is read as the last key plus one with no lock, so two operators adding at the same moment can compute the same ID; the second write then fails with 'Tran ID already exist...' rather than getting a fresh ID. (Subject-matter expert) On OTEI-BR-088.

### Decision table gaps

- Confirmation and outcome of adding a transaction: No rule says what happens when the Confirm field holds any other value.
- Confirmation and outcome of adding a transaction: No rule says what the user sees or what is written when storing the confirmed transaction fails.
