# Feature specification: Enter and add a new transaction

**Feature:** OTEI-C06 · Online Transaction Entry and Inquiry · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (OTEI-C06)

As a card operations user, I want to enter, check and confirm a new card transaction online, so that the transaction master is kept current with real-time entries.

The add-transaction flow: the user enters a new card transaction (or copies the most recent one as a starting point), the system checks it, and it is stored only after the user confirms with 'Y'. The new transaction gets the next transaction ID. It must never store an unchecked or unconfirmed entry, or a transaction whose ID already exists.

**Acceptance scenarios:**

1. **Given** key: Enter; Card Number: (blank); Account ID: (blank); Confirm: Y, **when** the Transaction Entry function processes these inputs, **then** Nothing is added; 'Account or Card Number must be entered...' is shown. (OTEI-C06-AC-01)
2. **Given** all eleven detail fields: filled in; Type CD: AB, **when** the Transaction Entry function processes these inputs, **then** The required-field check passes, and the next check rejects the entry with 'Type CD must be Numeric...'. (OTEI-C06-AC-02)
3. **Given** all fields: valid; Confirm: (blank), **when** the Transaction Entry function processes these inputs, **then** Nothing is added; 'Confirm to add this transaction...' is shown. (OTEI-C06-AC-03)
4. **Given** all fields: valid; Confirm: X, **when** the Transaction Entry function processes these inputs, **then** Nothing is added; 'Invalid value. Valid values are (Y/N)...' is shown. (OTEI-C06-AC-04)
5. **Given** All fields: valid; Confirm: 'X', **when** the Transaction Add screen processes these inputs, **then** 'Invalid value. Valid values are (Y/N)...' is shown; nothing is written (OTEI-C06-AC-05)
6. **Given** Highest existing transaction ID: 0000000000000500; Confirm: 'Y'; Amount: -00000025.00; Card Number: 4111111111111111, **when** the Transaction Creation processes these inputs, **then** A transaction with ID 0000000000000501 is written for card 4111111111111111 with amount -25.00, and 'Transaction added successfully. ' is shown (OTEI-C06-AC-06)
7. **Given** Confirm: 'N', **when** the Transaction Creation processes these inputs, **then** No transaction is created; the message 'Confirm to add this transaction...' is shown (OTEI-C06-AC-07)
8. **Given** Confirm: Y; new transaction ID (highest + 1): 0000000000001234; transaction file: already holds 0000000000001234 (added by another user at the same moment), **when** the Transaction Entry function processes these inputs, **then** Nothing is written; the message 'Tran ID already exist...' is shown. (OTEI-C06-AC-08)
9. **Given** Account ID: (blank); Card Number: (blank); Key pressed: PF5, **when** the Transaction Entry Controller processes these inputs, **then** Nothing is copied; the message 'Account or Card Number must be entered...' is shown (OTEI-C06-AC-09)
10. **Given** key: PF4; Account ID: 00000000001; Amount: +00000050.00, **when** the Transaction Entry function processes these inputs, **then** The screen comes back with every field blank and nothing is written. (OTEI-C06-AC-10)
11. **Given** a signed-on user on the main menu, **when** the user opens Add transaction, **then** every field is empty and focus is on the Account ID field (OTEI-C06-AC-11)
12. **Given** a valid account and all transaction fields valid, with Confirm 'y', **when** the user submits the entry, **then** the transaction is added (OTEI-C06-AC-12)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C06-N-01**: The system shall open the add-transaction screen empty, ready for the account ID. (restates OTEI-REQ-F-051)
- **OTEI-C06-N-02**: The system shall check the account or card and every transaction field before it looks at the confirmation. (restates OTEI-REQ-F-052, OTEI-REQ-F-053)
- **OTEI-C06-N-03**: The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'. (restates OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056)
- **OTEI-C06-N-04**: The system shall give each confirmed transaction the next transaction ID (the highest existing ID plus one), and shall never overwrite an existing transaction, showing 'Tran ID already exist...' if the ID is already taken. (restates OTEI-REQ-F-057, OTEI-REQ-F-058)
- **OTEI-C06-N-05**: The system shall let the user copy the most recent transaction's details into the entry as a starting point, once the account or card is valid. (restates OTEI-REQ-F-059)
- **OTEI-C06-N-06**: The system shall let the user clear the whole entry without adding anything. (restates OTEI-REQ-F-060)

## Requirements

### Functional requirements

- **OTEI-REQ-F-051** (legacy interaction): The system shall open the add-transaction screen empty, ready for the account ID. *As built today:* When the add-transaction function is entered for the first time in a session, the system shall show the Transaction Entry screen empty with the cursor on the Account ID field. Rules: OTEI-BR-051.
- **OTEI-REQ-F-052** (business rule): The system shall check the account or card and every transaction field before it looks at the confirmation. *As built today:* When the operator presses Enter on the add-transaction screen, the system shall check the account or card and all transaction fields before looking at the confirmation. Rules: OTEI-BR-052.
- **OTEI-REQ-F-053** (business rule): The system shall check the account or card and every transaction field before it looks at the confirmation. *As built today:* When type code, category code, source, description, amount, original date, processing date, merchant ID, merchant name, merchant city and merchant ZIP are all filled in, the system shall go on to check that the codes are numeric and that the amount and dates have the right format. Rules: OTEI-BR-053.
- **OTEI-REQ-F-054** (business rule): The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'. *As built today:* When all checks pass and the confirmation is 'Y' or 'y', the system shall add the transaction. Rules: OTEI-BR-054.
- **OTEI-REQ-F-055** (business rule): The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'. *As built today:* When all checks pass and the confirmation is 'N', 'n' or blank, the system shall not add the transaction and shall show 'Confirm to add this transaction...' with the cursor on Confirm. Rules: OTEI-BR-055.
- **OTEI-REQ-F-056** (business rule): The system shall store a checked transaction only when the user confirms with 'Y' or 'y'; 'N', 'n' or blank shall store nothing and ask 'Confirm to add this transaction...', and any other value shall store nothing and show 'Invalid value. Valid values are (Y/N)...'. *As built today:* If every entry check passes and the Confirm field holds anything other than 'Y', 'y', 'N', 'n' or blank, then the system shall write nothing and show 'Invalid value. Valid values are (Y/N)...' with the cursor on the Confirm field. Rules: OTEI-BR-056, OTEI-BR-055.
- **OTEI-REQ-F-057** (business rule): The system shall give each confirmed transaction the next transaction ID (the highest existing ID plus one), and shall never overwrite an existing transaction, showing 'Tran ID already exist...' if the ID is already taken. *As built today:* When a validated transaction entry is confirmed, the system shall assign the new transaction ID as the highest existing ID plus one, build the transaction record from the entered data and store it. Rules: OTEI-BR-057.
- **OTEI-REQ-F-058** (error handling): The system shall give each confirmed transaction the next transaction ID (the highest existing ID plus one), and shall never overwrite an existing transaction, showing 'Tran ID already exist...' if the ID is already taken. *As built today:* If writing a confirmed new transaction finds that its transaction ID already exists in the transaction file, then the system shall not add it, shall show 'Tran ID already exist...' and shall put the cursor on Account ID. Rules: OTEI-BR-058.
- **OTEI-REQ-F-059** (business rule): The system shall let the user copy the most recent transaction's details into the entry as a starting point, once the account or card is valid. *As built today:* When the operator presses PF5 on the add-transaction screen, the system shall validate the account or card, copy the most recent transaction's details into the entry fields when no error is flagged, and then process the entry. Rules: OTEI-BR-059.
- **OTEI-REQ-F-060** (formatting): The system shall let the user clear the whole entry without adding anything. *As built today:* When the operator presses PF4 on the add-transaction screen, the system shall blank the account, card and all transaction fields and redisplay the screen with the cursor on Account ID, without adding anything. Rules: OTEI-BR-060.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-051 | Start transaction entry on first display | legacy interaction | WHEN the add-transaction function is entered for the first time in a session (not a re-entry), THE Transaction Entry screen SHALL be shown empty with the cursor on the Account ID field. | medium | app/cbl/COTRN02C.cbl:115-130, app/cbl/COTRN02C.cbl:60-80, app/cbl/COMEN01C.cbl:175-187, app/cpy/COCOM01Y.cpy:19-45 |
| OTEI-BR-052 | Process entry on Enter key | business rule | WHEN the operator presses Enter on the add-transaction screen, THE Transaction Entry function SHALL check the account or card and all transaction fields before looking at the confirmation. | medium | app/cbl/COTRN02C.cbl:131-135, app/cbl/COTRN02C.cbl:164-188 |
| OTEI-BR-053 | Proceed when all mandatory fields supplied | business rule | WHEN type code, category code, source, description, amount, original date, processing date, merchant ID, merchant name, merchant city and merchant ZIP are all filled in, THE Transaction Entry function SHALL go on to check that the codes are numeric and that the amount and dates have the right format. | medium | app/cbl/COTRN02C.cbl:251-337 |
| OTEI-BR-054 | Process entry on Enter key | business rule | WHEN all checks pass and the confirmation is 'Y' or 'y', THE Transaction Entry function SHALL add the transaction. | medium | app/cbl/COTRN02C.cbl:131-135, app/cbl/COTRN02C.cbl:164-188 |
| OTEI-BR-055 | Process entry on Enter key | business rule | WHEN all checks pass and the confirmation is 'N', 'n' or blank, THE Transaction Entry function SHALL not add the transaction and SHALL show 'Confirm to add this transaction...' with the cursor on Confirm; any other confirmation value SHALL show 'Invalid value. Valid values are (Y/N)...'. | medium | app/cbl/COTRN02C.cbl:131-135, app/cbl/COTRN02C.cbl:164-188 |
| OTEI-BR-056 | Reject invalid confirmation value | business rule | WHEN every entry check passes and the Confirm field holds anything other than 'Y', 'y', 'N', 'n' or blank, THE Transaction Add screen SHALL write nothing and show 'Invalid value. Valid values are (Y/N)...' with the cursor on the Confirm field. | medium | app/cbl/COTRN02C.cbl:182-188 |
| OTEI-BR-057 | Assign next ID and build transaction | business rule | WHEN a validated transaction entry is confirmed, THE Transaction Creation SHALL assign the new transaction ID as the highest existing ID plus one, build the transaction record from the entered data and store it | medium | app/cbl/COTRN02C.cbl:442,444-466, app/cbl/COTRN02C.cbl:442-451 |
| OTEI-BR-058 | Reject duplicate transaction ID | error handling | WHEN writing a confirmed new transaction finds that its transaction ID already exists in the transaction file, THE Transaction Entry function SHALL not add it, SHALL show 'Tran ID already exist...' and SHALL put the cursor on Account ID. | medium | app/cbl/COTRN02C.cbl:713-741, app/cbl/COTRN02C.cbl:442-451 |
| OTEI-BR-059 | Copy last transaction data onto screen | business rule | WHEN the operator presses PF5 on the add-transaction screen, THE Transaction Entry Controller SHALL validate the account or card, copy the most recent transaction's details into the entry fields when no error is flagged, then process the entry | medium | app/cbl/COTRN02C.cbl:146-147,471,473,475-478,480-493,495, app/cbl/COTRN02C.cbl:471-495 |
| OTEI-BR-060 | Clear the add-transaction screen | formatting | WHEN the operator presses PF4 on the add-transaction screen, THE Transaction Entry function SHALL blank the account, card and all transaction fields and redisplay the screen with the cursor on Account ID, without adding anything. | medium | app/cbl/COTRN02C.cbl:144-145, app/cbl/COTRN02C.cbl:754-774 |

### Key entities

- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CVACT01Y (working storage)

### Needs clarification

- SME-177: On the add-transaction screen, what should pressing PF3 do, and what should happen when the screen is opened directly, without coming from another screen? (Business analyst) On OTEI-BR-059, OTEI-BR-051, OTEI-BR-055, OTEI-BR-060.
- SME-179: What type and length must a newly generated transaction ID have? (Data architect) On OTEI-BR-057, OTEI-BR-056, OTEI-BR-058.
- SME-180: When saving a new transaction fails for a reason other than a duplicate transaction ID, what message should the user see, and what should the system do? (Business analyst) On OTEI-BR-057, OTEI-BR-056, OTEI-BR-058.
- SME-181: New transactions store the entered origination and processing dates (YYYY-MM-DD) as timestamps. What should the time part of those timestamps be? (Data architect) On OTEI-BR-057, OTEI-BR-056, OTEI-BR-058.
- SME-182: On the add-transaction screen, PF5 copies the details of the last transaction in the whole file. Should it copy the last transaction for the selected account or card instead? (Card operations SME) On OTEI-BR-059.
- SME-183: A new transaction ID is the highest existing ID plus one, or the first ID when the file is empty. Reviewers disagreed on whether this rule is critical to the system's core purpose or costly if wrong. Which is it, and should IDs keep being assigned this way? (Application architect) On OTEI-BR-057.
- DEF-137: Is this intended? The prefill branch copies a 'selected transaction' value (16 characters, a transaction ID in the list programs' layout) into the card number and runs the full add validation. No caller ever fills that value: the menu XCTLs with the base commarea only, which is padded with spaces. The branch looks like it was copied from the transaction list pattern and is dead. (Subject-matter expert) On OTEI-BR-051.

### Decision table gaps

- Confirmation of a new transaction on Enter: R47 only says checking goes on when all mandatory fields are filled; no rule gives the message or cursor position when one is missing.
- Confirmation of a new transaction on Enter: R47 says these formats are checked, but no rule states the required formats or the message shown when a check fails.
