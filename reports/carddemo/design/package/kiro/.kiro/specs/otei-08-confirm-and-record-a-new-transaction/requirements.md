# Requirements: Confirm and record a new transaction (OTEI-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Online Transaction Entry and Inquiry · runs as online · risk high

## Introduction

Stores a checked transaction once the user confirms it, and gives it the next 16-digit transaction ID, which is shown to the user. Every entered detail is recorded as entered, and the amount is kept as a signed value with two decimals. Nothing may be stored without a 'Y' confirmation.

**User story:** As a user adding a credit card transaction online, I want to confirm the entry before it is stored and receive its new transaction ID, so that the transaction master is kept current with real-time entries I have approved.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C08-N-01**: The system shall add a checked transaction only when the user confirms with 'Y' or 'y'; with 'N', 'n' or blank it shall add nothing and ask 'Confirm to add this transaction...'. (restates OTEI-REQ-F-083, OTEI-REQ-F-084)
- **OTEI-C08-N-02**: The system shall give each added transaction the next transaction ID, one more than the highest existing ID (1 when there are none), as 16 digits with leading zeros. (restates OTEI-REQ-F-086)
- **OTEI-C08-N-03**: The system shall record the entered card number, type, category, source, description, signed amount with 2 decimals, merchant ID, name, city and ZIP, and the entered origination and processing dates on the new transaction. (restates OTEI-REQ-F-085, OTEI-REQ-F-087)
- **OTEI-C08-N-04**: The system shall confirm a successful add with 'Transaction added successfully. Your Tran ID is <id>.' and clear the entry. (restates OTEI-REQ-F-088)

## Requirements

### Requirement 1: OTEI-REQ-F-083 (business rule)

**Business need (OTEI-C08-N-01):** The system shall add a checked transaction only when the user confirms with 'Y' or 'y'; with 'N', 'n' or blank it shall add nothing and ask 'Confirm to add this transaction...'.

**As built today:** When every entry check passes and the Confirm field is 'Y' or 'y', the system shall add the new transaction.

#### Acceptance criteria

1. When every entry check passes and the Confirm field is 'Y' or 'y', the system shall add the new transaction. (rules OTEI-BR-083)
2. GIVEN All fields: valid; Confirm: 'y' WHEN the Transaction Add screen processes these inputs THEN The transaction is written to the transaction file (OTEI-C08-AC-01; OTEI-BR-083)

### Requirement 2: OTEI-REQ-F-084 (business rule)

**Business need (OTEI-C08-N-01):** The system shall add a checked transaction only when the user confirms with 'Y' or 'y'; with 'N', 'n' or blank it shall add nothing and ask 'Confirm to add this transaction...'.

**As built today:** When every entry check passes and the Confirm field is 'N', 'n' or blank, the system shall write nothing and redisplay the screen with 'Confirm to add this transaction...' and the cursor on the Confirm field.

#### Acceptance criteria

1. When every entry check passes and the Confirm field is 'N', 'n' or blank, the system shall write nothing and redisplay the screen with 'Confirm to add this transaction...' and the cursor on the Confirm field. (rules OTEI-BR-084)
2. GIVEN All fields: valid; Confirm: blank WHEN the Transaction Add screen processes these inputs THEN 'Confirm to add this transaction...' is shown; nothing is written (OTEI-C08-AC-02; OTEI-BR-084) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN All fields: valid; Confirm: 'N' WHEN the Transaction Add screen processes these inputs THEN 'Confirm to add this transaction...' is shown; nothing is written (OTEI-C08-AC-03; OTEI-BR-084) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: OTEI-REQ-F-085 (design note)

**Business need (OTEI-C08-N-03):** The system shall record the entered card number, type, category, source, description, signed amount with 2 decimals, merchant ID, name, city and ZIP, and the entered origination and processing dates on the new transaction.

**As built today:** When the amount passes all checks, the system shall convert it to a signed number with 2 decimals, redisplay it in the form +99999999.99, and store that signed value as the transaction amount.

#### Acceptance criteria

1. When the amount passes all checks, the system shall convert it to a signed number with 2 decimals, redisplay it in the form +99999999.99, and store that signed value as the transaction amount. (rules OTEI-BR-085)
2. GIVEN an entry with Amount '-00000125.50' that passes every check WHEN the entry is checked THEN the amount is shown as -00000125.50 and, once confirmed, stored as the signed value -125.50 (OTEI-C08-AC-04; OTEI-BR-085)

### Requirement 4: OTEI-REQ-F-086 (business rule)

**Business need (OTEI-C08-N-02):** The system shall give each added transaction the next transaction ID, one more than the highest existing ID (1 when there are none), as 16 digits with leading zeros.

**As built today:** When a confirmed transaction is added, the system shall give it the next transaction ID, one more than the highest ID on the transaction file (1 when the file is empty), shown as 16 digits with leading zeros.

#### Acceptance criteria

1. When a confirmed transaction is added, the system shall give it the next transaction ID, one more than the highest ID on the transaction file (1 when the file is empty), shown as 16 digits with leading zeros. (rules OTEI-BR-086)
2. GIVEN the highest transaction ID on file is 0000000000000041, and in a second case no transactions are on file WHEN a confirmed transaction is added THEN it gets ID 0000000000000042 in the first case and 0000000000000001 in the second (OTEI-C08-AC-05; OTEI-BR-086)

### Requirement 5: OTEI-REQ-F-087 (design note)

**Business need (OTEI-C08-N-03):** The system shall record the entered card number, type, category, source, description, signed amount with 2 decimals, merchant ID, name, city and ZIP, and the entered origination and processing dates on the new transaction.

**As built today:** When a confirmed transaction is added, the system shall record the entered card number, type, category, source, description, amount, merchant ID, name, city and zip, and the entered original and processing dates (YYYY-MM-DD) as the record's timestamps.

#### Acceptance criteria

1. When a confirmed transaction is added, the system shall record the entered card number, type, category, source, description, amount, merchant ID, name, city and zip, and the entered original and processing dates (YYYY-MM-DD) as the record's timestamps. (rules OTEI-BR-087)
2. GIVEN a confirmed entry for card 4111111111111111 with type 01, category 0001, source 'POS TERM', description 'Coffee', amount +00000004.50, merchant 000000123 'Cafe' 'Austin' '78701', origination date 2026-11-30 and processing date 2026-12-01 WHEN the transaction is added THEN the stored transaction holds exactly those values, with the origination timestamp from 2026-11-30 and the processing timestamp from 2026-12-01 (OTEI-C08-AC-06; OTEI-BR-087)

### Requirement 6: OTEI-REQ-F-088 (formatting)

**Business need (OTEI-C08-N-04):** The system shall confirm a successful add with 'Transaction added successfully. Your Tran ID is <id>.' and clear the entry.

**As built today:** When the new transaction is stored successfully, the system shall clear the entry fields and show in green 'Transaction added successfully. Your Tran ID is <id>.'

#### Acceptance criteria

1. When the new transaction is stored successfully, the system shall clear the entry fields and show in green 'Transaction added successfully. Your Tran ID is <id>.' (rules OTEI-BR-088)
2. GIVEN a confirmed transaction that is given ID 0000000000000042 WHEN it is stored successfully THEN the entry fields are cleared and 'Transaction added successfully. Your Tran ID is 0000000000000042.' is shown as a success (green) message (OTEI-C08-AC-07; OTEI-BR-088)
