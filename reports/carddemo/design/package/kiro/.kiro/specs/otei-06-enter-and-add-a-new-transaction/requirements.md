# Requirements: Enter and add a new transaction (OTEI-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Online Transaction Entry and Inquiry · runs as online · risk high

## Introduction

The add-transaction flow: the user enters a new card transaction (or copies the most recent one as a starting point), the system checks it, and it is stored only after the user confirms with 'Y'. The new transaction gets the next transaction ID. It must never store an unchecked or unconfirmed entry, or a transaction whose ID already exists.

**User story:** As a card operations user, I want to enter, check and confirm a new card transaction online, so that the transaction master is kept current with real-time entries.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C06-N-01**: The system shall open the add-transaction screen empty, ready for the account ID. (restates OTEI-REQ-F-051)
- **OTEI-C06-N-02**: The system shall check the account or card and every transaction field before it looks at the confirmation. (restates OTEI-REQ-F-052, OTEI-REQ-F-053)
- **OTEI-C06-N-03**: The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'. (restates OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056)
- **OTEI-C06-N-04**: The system shall give each confirmed transaction the next transaction ID (the highest existing ID plus one), and shall never overwrite an existing transaction, showing 'Tran ID already exist...' if the ID is already taken. (restates OTEI-REQ-F-057, OTEI-REQ-F-058)
- **OTEI-C06-N-05**: The system shall let the user copy the most recent transaction's details into the entry as a starting point, once the account or card is valid. (restates OTEI-REQ-F-059)
- **OTEI-C06-N-06**: The system shall let the user clear the whole entry without adding anything. (restates OTEI-REQ-F-060)

## Requirements

### Requirement 1: OTEI-REQ-F-051 (legacy interaction)

**Business need (OTEI-C06-N-01):** The system shall open the add-transaction screen empty, ready for the account ID.

**As built today:** When the add-transaction function is entered for the first time in a session, the system shall show the Transaction Entry screen empty with the cursor on the Account ID field.

#### Acceptance criteria

1. When the add-transaction function is entered for the first time in a session, the system shall show the Transaction Entry screen empty with the cursor on the Account ID field. (rules OTEI-BR-051)
2. GIVEN a signed-on user on the main menu WHEN the user opens Add transaction THEN every field is empty and focus is on the Account ID field (OTEI-C06-AC-11; OTEI-BR-051)

### Requirement 2: OTEI-REQ-F-052 (business rule)

**Business need (OTEI-C06-N-02):** The system shall check the account or card and every transaction field before it looks at the confirmation.

**As built today:** When the operator presses Enter on the add-transaction screen, the system shall check the account or card and all transaction fields before looking at the confirmation.

#### Acceptance criteria

1. When the operator presses Enter on the add-transaction screen, the system shall check the account or card and all transaction fields before looking at the confirmation. (rules OTEI-BR-052)
2. GIVEN key: Enter; Card Number: (blank); Account ID: (blank); Confirm: Y WHEN the Transaction Entry function processes these inputs THEN Nothing is added; 'Account or Card Number must be entered...' is shown. (OTEI-C06-AC-01; OTEI-BR-052) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: OTEI-REQ-F-053 (business rule)

**Business need (OTEI-C06-N-02):** The system shall check the account or card and every transaction field before it looks at the confirmation.

**As built today:** When type code, category code, source, description, amount, original date, processing date, merchant ID, merchant name, merchant city and merchant ZIP are all filled in, the system shall go on to check that the codes are numeric and that the amount and dates have the right format.

#### Acceptance criteria

1. When type code, category code, source, description, amount, original date, processing date, merchant ID, merchant name, merchant city and merchant ZIP are all filled in, the system shall go on to check that the codes are numeric and that the amount and dates have the right format. (rules OTEI-BR-053)
2. GIVEN all eleven detail fields: filled in; Type CD: AB WHEN the Transaction Entry function processes these inputs THEN The required-field check passes, and the next check rejects the entry with 'Type CD must be Numeric...'. (OTEI-C06-AC-02; OTEI-BR-053)

### Requirement 4: OTEI-REQ-F-054 (business rule)

**Business need (OTEI-C06-N-03):** The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'.

**As built today:** When all checks pass and the confirmation is 'Y' or 'y', the system shall add the transaction.

#### Acceptance criteria

1. When all checks pass and the confirmation is 'Y' or 'y', the system shall add the transaction. (rules OTEI-BR-054)
2. GIVEN a valid account and all transaction fields valid, with Confirm 'y' WHEN the user submits the entry THEN the transaction is added (OTEI-C06-AC-12; OTEI-BR-054)

### Requirement 5: OTEI-REQ-F-055 (business rule)

**Business need (OTEI-C06-N-03):** The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'.

**As built today:** When all checks pass and the confirmation is 'N', 'n' or blank, the system shall not add the transaction and shall show 'Confirm to add this transaction...' with the cursor on Confirm.

#### Acceptance criteria

1. When all checks pass and the confirmation is 'N', 'n' or blank, the system shall not add the transaction and shall show 'Confirm to add this transaction...' with the cursor on Confirm. (rules OTEI-BR-055)
2. GIVEN all fields: valid; Confirm: (blank) WHEN the Transaction Entry function processes these inputs THEN Nothing is added; 'Confirm to add this transaction...' is shown. (OTEI-C06-AC-03; OTEI-BR-055) *Legacy interaction: cursor, (Y/N). The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: OTEI-REQ-F-056 (business rule)

**Business need (OTEI-C06-N-03):** The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'.

**As built today:** If every entry check passes and the Confirm field holds anything other than 'Y', 'y', 'N', 'n' or blank, then the system shall write nothing and show 'Invalid value. Valid values are (Y/N)...' with the cursor on the Confirm field.

#### Acceptance criteria

1. If every entry check passes and the Confirm field holds anything other than 'Y', 'y', 'N', 'n' or blank, then the system shall write nothing and show 'Invalid value. Valid values are (Y/N)...' with the cursor on the Confirm field. (rules OTEI-BR-056, OTEI-BR-055)
2. GIVEN all fields: valid; Confirm: X WHEN the Transaction Entry function processes these inputs THEN Nothing is added; 'Invalid value. Valid values are (Y/N)...' is shown. (OTEI-C06-AC-04; OTEI-BR-055) *Legacy interaction: cursor, (Y/N). The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN All fields: valid; Confirm: 'X' WHEN the Transaction Add screen processes these inputs THEN 'Invalid value. Valid values are (Y/N)...' is shown; nothing is written (OTEI-C06-AC-05; OTEI-BR-056) *Legacy interaction: (Y/N), cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: OTEI-REQ-F-057 (business rule)

**Business need (OTEI-C06-N-04):** The system shall give each confirmed transaction the next transaction ID (the highest existing ID plus one), and shall never overwrite an existing transaction, showing 'Tran ID already exist...' if the ID is already taken.

**As built today:** When a validated transaction entry is confirmed, the system shall assign the new transaction ID as the highest existing ID plus one, build the transaction record from the entered data and store it.

#### Acceptance criteria

1. When a validated transaction entry is confirmed, the system shall assign the new transaction ID as the highest existing ID plus one, build the transaction record from the entered data and store it. (rules OTEI-BR-057)
2. GIVEN Highest existing transaction ID: 0000000000000500; Confirm: 'Y'; Amount: -00000025.00; Card Number: 4111111111111111 WHEN the Transaction Creation processes these inputs THEN A transaction with ID 0000000000000501 is written for card 4111111111111111 with amount -25.00, and 'Transaction added successfully. ' is shown (OTEI-C06-AC-06; OTEI-BR-057)
3. GIVEN Confirm: 'N' WHEN the Transaction Creation processes these inputs THEN No transaction is created; the message 'Confirm to add this transaction...' is shown (OTEI-C06-AC-07; OTEI-BR-057)

### Requirement 8: OTEI-REQ-F-058 (error handling)

**Business need (OTEI-C06-N-04):** The system shall give each confirmed transaction the next transaction ID (the highest existing ID plus one), and shall never overwrite an existing transaction, showing 'Tran ID already exist...' if the ID is already taken.

**As built today:** If writing a confirmed new transaction finds that its transaction ID already exists in the transaction file, then the system shall not add it, shall show 'Tran ID already exist...' and shall put the cursor on Account ID.

#### Acceptance criteria

1. If writing a confirmed new transaction finds that its transaction ID already exists in the transaction file, then the system shall not add it, shall show 'Tran ID already exist...' and shall put the cursor on Account ID. (rules OTEI-BR-058)
2. GIVEN Confirm: Y; new transaction ID (highest + 1): 0000000000001234; transaction file: already holds 0000000000001234 (added by another user at the same moment) WHEN the Transaction Entry function processes these inputs THEN Nothing is written; the message 'Tran ID already exist...' is shown. (OTEI-C06-AC-08; OTEI-BR-058) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: OTEI-REQ-F-059 (business rule)

**Business need (OTEI-C06-N-05):** The system shall let the user copy the most recent transaction's details into the entry as a starting point, once the account or card is valid.

**As built today:** When the operator presses PF5 on the add-transaction screen, the system shall validate the account or card, copy the most recent transaction's details into the entry fields when no error is flagged, and then process the entry.

#### Acceptance criteria

1. When the operator presses PF5 on the add-transaction screen, the system shall validate the account or card, copy the most recent transaction's details into the entry fields when no error is flagged, and then process the entry. (rules OTEI-BR-059)
2. GIVEN Account ID: (blank); Card Number: (blank); Key pressed: PF5 WHEN the Transaction Entry Controller processes these inputs THEN Nothing is copied; the message 'Account or Card Number must be entered...' is shown (OTEI-C06-AC-09; OTEI-BR-059) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: OTEI-REQ-F-060 (formatting)

**Business need (OTEI-C06-N-06):** The system shall let the user clear the whole entry without adding anything.

**As built today:** When the operator presses PF4 on the add-transaction screen, the system shall blank the account, card and all transaction fields and redisplay the screen with the cursor on Account ID, without adding anything.

#### Acceptance criteria

1. When the operator presses PF4 on the add-transaction screen, the system shall blank the account, card and all transaction fields and redisplay the screen with the cursor on Account ID, without adding anything. (rules OTEI-BR-060)
2. GIVEN key: PF4; Account ID: 00000000001; Amount: +00000050.00 WHEN the Transaction Entry function processes these inputs THEN The screen comes back with every field blank and nothing is written. (OTEI-C06-AC-10; OTEI-BR-060) *Legacy interaction: PF4, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
