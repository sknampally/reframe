# Feature specification: View transaction details

**Feature:** OTEI-C04 · Online Transaction Entry and Inquiry · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (OTEI-C04)

As a card operations user, I want to look up a transaction by its ID and see all its details, so that I can answer questions about a card transaction.

Shows every detail of one card transaction (card, type, category, source, amount, description, dates and merchant), looked up by its 16-digit ID or opened from the transaction list. Staff use it to answer questions about a transaction. It must never show details from another transaction, and it must say clearly when an ID is empty, not on file or cannot be looked up.

**Acceptance scenarios:**

1. **Given** Transaction ID (TRNIDINI): (blank); Key pressed: ENTER, **when** the Transaction Lookup Validation processes these inputs, **then** The screen is shown again with the message 'Tran ID can NOT be empty...' and no transaction is looked up (OTEI-C04-AC-01)
2. **Given** Transaction ID (TRNIDINI): 0000000000000123; Key pressed: ENTER, **when** the Transaction Lookup Validation processes these inputs, **then** No error; the transaction is looked up and its details are shown (OTEI-C04-AC-02)
3. **Given** Tran ID: 0000000000000099; Record exists: no, **when** the Transaction View processes these inputs, **then** Message 'Transaction ID NOT found...' is shown and all detail fields are blank (OTEI-C04-AC-03)
4. **Given** Tran ID: 0000000000000001; File status: file closed / disabled, **when** the Transaction View processes these inputs, **then** Message 'Unable to lookup Transaction...' is shown and 'RESP:… REAS:…' is written to the log (OTEI-C04-AC-04)
5. **Given** the user selected transaction 0000000000000005 on the Transactions screen, **when** the Transaction details screen opens for the first time, **then** the Tran ID field holds 0000000000000005 and that transaction's details are shown without the user pressing anything (OTEI-C04-AC-05)
6. **Given** the Transaction details screen with 0000000000000007 typed in the Tran ID field, and that transaction on file, **when** the user submits the lookup (Enter), **then** the details of transaction 0000000000000007 are shown (OTEI-C04-AC-06)
7. **Given** the screen shows transaction 0000000000000007 and the user types 0000000000000008, **when** the user submits the lookup, **then** the earlier details are cleared and the transaction with the 16-character ID 0000000000000008 is looked up and shown (OTEI-C04-AC-07)
8. **Given** transaction 0000000000000007 is on file, **when** it is looked up, **then** the screen shows its transaction ID, card number, type code, category code, source, amount, description, origination and processing timestamps, and merchant ID, name, city and ZIP (OTEI-C04-AC-08)
9. **Given** a transaction with amount -50.25, **when** it is shown on the Transaction details screen, **then** the amount reads -00000050.25 (OTEI-C04-AC-09)
10. **Given** the Transaction details screen showing transaction 0000000000000007 and a message, **when** the user chooses Clear (PF4 on the old screen), **then** the Tran ID, all detail fields and the message are blank and focus is on the Tran ID field (OTEI-C04-AC-10)
11. **Given** the Transaction details screen was opened from the Transactions screen, and in a second case with no calling screen recorded, **when** the user chooses Back (PF3 on the old screen), **then** the first case returns to the Transactions screen and the second to the main menu; the screen they reach opens fresh, recording Transaction details as where the user came from (OTEI-C04-AC-11)
12. **Given** the Transaction details screen is shown, **when** the user chooses Transaction list (PF5 on the old screen), **then** the Transactions screen is shown (OTEI-C04-AC-12)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C04-N-01**: The system shall show a transaction's details when the user enters its transaction ID, or straight away when the user arrives with a transaction selected on the list. (restates OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-033)
- **OTEI-C04-N-02**: The system shall show the transaction's ID, card number, type code, category code, source, amount (signed, eight whole-number digits with leading zeros and two decimals), description, origination and processing timestamps, and merchant ID, name, city and ZIP. (restates OTEI-REQ-F-034, OTEI-REQ-F-035)
- **OTEI-C04-N-03**: The system shall show no details, and say why, when the ID is empty ('Tran ID can NOT be empty...'), not on file ('Transaction ID NOT found...') or cannot be looked up ('Unable to lookup Transaction...'), and shall log the cause of a failed lookup. (restates OTEI-REQ-F-032, OTEI-REQ-F-036, OTEI-REQ-F-037)
- **OTEI-C04-N-04**: The system shall let the user clear the screen for a new lookup, go back to the screen they came from (or the main menu), or go to the transaction list. (restates OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040)
- **OTEI-C04-N-05**: The system shall answer any action the details screen does not support with 'Invalid key pressed. Please see below...'. (restates OTEI-REQ-F-041)

## Requirements

### Functional requirements

- **OTEI-REQ-F-030** (legacy interaction): The system shall show a transaction's details when the user enters its transaction ID, or straight away when the user arrives with a transaction selected on the list. *As built today:* While caller data is present and the view is being entered for the first time, when a transaction was preselected on a prior screen, the system shall load the preselected transaction ID into the entry field, look up and show that transaction, and then display the view screen. Rules: OTEI-BR-030.
- **OTEI-REQ-F-031** (legacy interaction): The system shall show a transaction's details when the user enters its transaction ID, or straight away when the user arrives with a transaction selected on the list. *As built today:* When the user presses Enter on the Transaction View screen, the system shall look up and display the transaction whose ID was entered. Rules: OTEI-BR-031.
- **OTEI-REQ-F-032** (business rule): The system shall show no details, and say why, when the ID is empty ('Tran ID can NOT be empty...'), not on file ('Transaction ID NOT found...') or cannot be looked up ('Unable to lookup Transaction...'), and shall log the cause of a failed lookup. *As built today:* If the transaction ID entry is spaces or low-values, then the system shall flag an error, redisplay the screen with the message 'Tran ID can NOT be empty...', and skip the lookup. Rules: OTEI-BR-032.
- **OTEI-REQ-F-033** (business rule): The system shall show a transaction's details when the user enters its transaction ID, or straight away when the user arrives with a transaction selected on the list. *As built today:* When a transaction ID is entered and Enter is pressed, or the screen is opened with a transaction already selected on the Transaction List, the system shall clear the detail fields and read the transaction file (TRANSACT) by that 16-character ID. Rules: OTEI-BR-033.
- **OTEI-REQ-F-034** (formatting): The system shall show the transaction's ID, card number, type code, category code, source, amount (signed, eight whole-number digits with leading zeros and two decimals), description, origination and processing timestamps, and merchant ID, name, city and ZIP. *As built today:* When the transaction is found, the system shall show its transaction ID, card number, type code, category code, source, amount, description, origination and processing timestamps, and merchant ID, name, city and ZIP. Rules: OTEI-BR-034.
- **OTEI-REQ-F-035** (formatting): The system shall show the transaction's ID, card number, type code, category code, source, amount (signed, eight whole-number digits with leading zeros and two decimals), description, origination and processing timestamps, and merchant ID, name, city and ZIP. *As built today:* The system shall show the transaction amount on the Transaction View with a leading sign ('+' or '-'), eight whole-number digits with leading zeros, a decimal point and two decimals. Rules: OTEI-BR-035.
- **OTEI-REQ-F-036** (business rule): The system shall show no details, and say why, when the ID is empty ('Tran ID can NOT be empty...'), not on file ('Transaction ID NOT found...') or cannot be looked up ('Unable to lookup Transaction...'), and shall log the cause of a failed lookup. *As built today:* If no transaction exists for the entered ID, then the system shall redisplay the screen with the message 'Transaction ID NOT found...', leave the detail fields blank and place the cursor on the Tran ID field. Rules: OTEI-BR-036.
- **OTEI-REQ-F-037** (error handling): The system shall show no details, and say why, when the ID is empty ('Tran ID can NOT be empty...'), not on file ('Transaction ID NOT found...') or cannot be looked up ('Unable to lookup Transaction...'), and shall log the cause of a failed lookup. *As built today:* If the transaction file read fails for any reason other than not found, then the system shall write the response and reason codes to the system log and redisplay the screen with the message 'Unable to lookup Transaction...' and blank detail fields. Rules: OTEI-BR-037.
- **OTEI-REQ-F-038** (legacy interaction): The system shall let the user clear the screen for a new lookup, go back to the screen they came from (or the main menu), or go to the transaction list. *As built today:* When the user presses PF4 on the Transaction View screen, the system shall clear the Tran ID, all detail fields and the message and redisplay the screen with the cursor on the Tran ID field. Rules: OTEI-BR-038.
- **OTEI-REQ-F-039** (legacy interaction): The system shall let the user clear the screen for a new lookup, go back to the screen they came from (or the main menu), or go to the transaction list. *As built today:* When the user presses PF3 on the Transaction View screen, the system shall return to the program that called it, or to the main menu (COMEN01C) if no caller is recorded, recording itself as the calling program and resetting the program context to zero. Rules: OTEI-BR-039.
- **OTEI-REQ-F-040** (legacy interaction): The system shall let the user clear the screen for a new lookup, go back to the screen they came from (or the main menu), or go to the transaction list. *As built today:* When the user presses PF5 on the Transaction View screen, the system shall go to the Transaction List (COTRN00C). Rules: OTEI-BR-040.
- **OTEI-REQ-F-041** (legacy interaction): The system shall answer any action the details screen does not support with 'Invalid key pressed. Please see below...'. *As built today:* If the user presses any key other than Enter, PF3, PF4 or PF5 on the Transaction View screen, then the system shall redisplay the screen with the message 'Invalid key pressed. Please see below...'. Rules: OTEI-BR-041.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-030 | Show preselected transaction on first display | legacy interaction | WHILE caller data is present and the view is being entered for the first time (not a re-entry, `CDEMO-PGM-REENTER`), WHEN a transaction was preselected on a prior screen (`CDEMO-CT01-TRN-SELECTED` is not spaces or low-values), THE Transaction View SHALL load the preselected transaction ID into the entry field, look up and show that transaction, and then display the view screen | medium | app/cbl/COTRN01C.cbl:86,88,91-92,94,97-99,101-109, app/cbl/COTRN01C.cbl:94-109 |
| OTEI-BR-031 | Route operator key on re-entry | legacy interaction | WHEN the user presses Enter on the Transaction View screen, THE Transaction View SHALL look up and display the transaction whose ID was entered. | medium | app/cbl/COTRN01C.cbl:110-114, app/cbl/COTRN01C.cbl:123-124, app/cbl/COTRN01C.cbl:301-326 |
| OTEI-BR-032 | Require transaction ID entry | business rule | IF the transaction ID entry (`TRNIDINI`) is spaces or low-values, THEN THE Transaction Lookup Validation SHALL flag an error, redisplay the screen with the message 'Tran ID can NOT be empty...', and skip the lookup | medium | app/cbl/COTRN01C.cbl:144,146-154,156, app/cbl/COTRN01C.cbl:144-174 |
| OTEI-BR-033 | Retrieve transaction record by ID | business rule | WHEN a transaction ID is entered and Enter is pressed, or the screen is opened with a transaction already selected on the Transaction List, THE Transaction View SHALL clear the detail fields and read the transaction file (TRANSACT) by that 16-character ID. | high | app/cbl/COTRN01C.cbl:99-109, app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296, app/cpy/CVTRA05Y.cpy:5 |
| OTEI-BR-034 | Display retrieved transaction details | formatting | WHEN the transaction is found, THE Transaction View SHALL show its transaction ID, card number, type code, category code, source, amount, description, origination and processing timestamps, and merchant ID, name, city and ZIP. | high | app/cbl/COTRN01C.cbl:99-109, app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296, app/cpy/CVTRA05Y.cpy:5 |
| OTEI-BR-035 | Transaction amount display format and capacity | formatting | THE Transaction View SHALL show the transaction amount with a leading sign ('+' or '-'), eight whole-number digits with leading zeros, a decimal point and two decimals. | medium | app/cbl/COTRN01C.cbl:49, app/cbl/COTRN01C.cbl:177, app/cbl/COTRN01C.cbl:183, app/cpy/CVTRA05Y.cpy:10 |
| OTEI-BR-036 | Report transaction not found | business rule | WHEN no transaction exists for the entered ID, THE Transaction View SHALL redisplay the screen with the message 'Transaction ID NOT found...', leave the detail fields blank and place the cursor on the Tran ID field. | high | app/cbl/COTRN01C.cbl:99-109, app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296, app/cpy/CVTRA05Y.cpy:5 |
| OTEI-BR-037 | Retrieve transaction record by ID | error handling | WHEN the transaction file read fails for any reason other than not found, THE Transaction View SHALL write the response and reason codes to the system log and redisplay the screen with the message 'Unable to lookup Transaction...' and blank detail fields. | high | app/cbl/COTRN01C.cbl:99-109, app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296, app/cpy/CVTRA05Y.cpy:5 |
| OTEI-BR-038 | Route operator key on re-entry | legacy interaction | WHEN the user presses PF4 on the Transaction View screen, THE Transaction View SHALL clear the Tran ID, all detail fields and the message and redisplay the screen with the cursor on the Tran ID field. | medium | app/cbl/COTRN01C.cbl:110-114, app/cbl/COTRN01C.cbl:123-124, app/cbl/COTRN01C.cbl:301-326 |
| OTEI-BR-039 | Transaction View screen navigation keys | legacy interaction | WHEN the user presses PF3 on the Transaction View screen, THE Transaction View SHALL return to the program that called it, or to the main menu (COMEN01C) if no caller is recorded, recording itself as the calling program and resetting the program context to zero. | medium | app/cbl/COTRN01C.cbl:94-96, app/cbl/COTRN01C.cbl:115-127, app/cbl/COTRN01C.cbl:197-208 |
| OTEI-BR-040 | Transaction View screen navigation keys | legacy interaction | WHEN the user presses PF5 on the Transaction View screen, THE Transaction View SHALL go to the Transaction List (COTRN00C). | medium | app/cbl/COTRN01C.cbl:94-96, app/cbl/COTRN01C.cbl:115-127, app/cbl/COTRN01C.cbl:197-208 |
| OTEI-BR-041 | Reject unsupported key | legacy interaction | WHEN the user presses any key other than Enter, PF3, PF4 or PF5 on the Transaction View screen, THE Transaction View SHALL redisplay the screen with the message 'Invalid key pressed. Please see below...'. | medium | app/cbl/COTRN01C.cbl:112-131, app/cpy/CSMSG01Y.cpy:20-21 |

### Key entities

- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-174: What should the transaction detail screen do when it is opened directly, without coming from another screen? (Business analyst) On OTEI-BR-032, OTEI-BR-030, OTEI-BR-038, OTEI-BR-041, OTEI-BR-036, OTEI-BR-037, OTEI-BR-034.
- SME-175: On the transaction detail screen, what should pressing PF3 and PF5 each do? (Business analyst) On OTEI-BR-032, OTEI-BR-030, OTEI-BR-038, OTEI-BR-041, OTEI-BR-036, OTEI-BR-037, OTEI-BR-034.
- SME-176: When the transaction detail screen opens without a transaction already chosen, should it just show an empty screen waiting for a transaction ID? (Business analyst) On OTEI-BR-032, OTEI-BR-030, OTEI-BR-038, OTEI-BR-041, OTEI-BR-036, OTEI-BR-037, OTEI-BR-034.
- DEF-047: Is this intended? The view-only lookup reads the transaction with UPDATE, taking an exclusive record lock it never uses (no REWRITE or UNLOCK); the lock is held until the task ends, so concurrent updaters of the same transaction can be blocked. (Subject-matter expert) On OTEI-BR-036, OTEI-BR-037, OTEI-BR-034.
- DEF-158: Is this intended? The stored amount has nine whole-number digits (S9(09)V99) but the display holds only eight, so an amount of 100,000,000.00 or more loses its leading digit on screen (e.g. 123,456,789.00 shows '+23456789.00'). (Subject-matter expert) On OTEI-BR-035.

### Decision table gaps

None.
