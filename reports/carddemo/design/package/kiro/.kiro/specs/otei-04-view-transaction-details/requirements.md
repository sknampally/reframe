# Requirements: View transaction details (OTEI-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Online Transaction Entry and Inquiry · runs as online · risk high

## Introduction

Shows every detail of one card transaction (card, type, category, source, amount, description, dates and merchant), looked up by its 16-digit ID or opened from the transaction list. Staff use it to answer questions about a transaction. It must never show details from another transaction, and it must say clearly when an ID is empty, not on file or cannot be looked up.

**User story:** As a card operations user, I want to look up a transaction by its ID and see all its details, so that I can answer questions about a card transaction.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C04-N-01**: The system shall show a transaction's details when the user enters its transaction ID, or straight away when the user arrives with a transaction selected on the list. (restates OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-033)
- **OTEI-C04-N-02**: The system shall show the transaction's ID, card number, type code, category code, source, amount (signed, eight whole-number digits with leading zeros and two decimals), description, origination and processing timestamps, and merchant ID, name, city and ZIP. (restates OTEI-REQ-F-034, OTEI-REQ-F-035)
- **OTEI-C04-N-03**: The system shall show no details, and say why, when the ID is empty ('Tran ID can NOT be empty...'), not on file ('Transaction ID NOT found...') or cannot be looked up ('Unable to lookup Transaction...'), and shall log the cause of a failed lookup. (restates OTEI-REQ-F-032, OTEI-REQ-F-036, OTEI-REQ-F-037)
- **OTEI-C04-N-04**: The system shall let the user clear the screen for a new lookup, go back to the screen they came from (or the main menu), or go to the transaction list. (restates OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040)
- **OTEI-C04-N-05**: The system shall answer any action the details screen does not support with 'Invalid key pressed. Please see below...'. (restates OTEI-REQ-F-041)

## Requirements

### Requirement 1: OTEI-REQ-F-030 (legacy interaction)

**Business need (OTEI-C04-N-01):** The system shall show a transaction's details when the user enters its transaction ID, or straight away when the user arrives with a transaction selected on the list.

**As built today:** While caller data is present and the view is being entered for the first time, when a transaction was preselected on a prior screen, the system shall load the preselected transaction ID into the entry field, look up and show that transaction, and then display the view screen.

#### Acceptance criteria

1. While caller data is present and the view is being entered for the first time, when a transaction was preselected on a prior screen, the system shall load the preselected transaction ID into the entry field, look up and show that transaction, and then display the view screen. (rules OTEI-BR-030)
2. GIVEN the user selected transaction 0000000000000005 on the Transactions screen WHEN the Transaction details screen opens for the first time THEN the Tran ID field holds 0000000000000005 and that transaction's details are shown without the user pressing anything (OTEI-C04-AC-05; OTEI-BR-030)

### Requirement 2: OTEI-REQ-F-031 (legacy interaction)

**Business need (OTEI-C04-N-01):** The system shall show a transaction's details when the user enters its transaction ID, or straight away when the user arrives with a transaction selected on the list.

**As built today:** When the user presses Enter on the Transaction View screen, the system shall look up and display the transaction whose ID was entered.

#### Acceptance criteria

1. When the user presses Enter on the Transaction View screen, the system shall look up and display the transaction whose ID was entered. (rules OTEI-BR-031)
2. GIVEN the Transaction details screen with 0000000000000007 typed in the Tran ID field, and that transaction on file WHEN the user submits the lookup (Enter) THEN the details of transaction 0000000000000007 are shown (OTEI-C04-AC-06; OTEI-BR-031)

### Requirement 3: OTEI-REQ-F-032 (business rule)

**Business need (OTEI-C04-N-03):** The system shall show no details, and say why, when the ID is empty ('Tran ID can NOT be empty...'), not on file ('Transaction ID NOT found...') or cannot be looked up ('Unable to lookup Transaction...'), and shall log the cause of a failed lookup.

**As built today:** If the transaction ID entry is spaces or low-values, then the system shall flag an error, redisplay the screen with the message 'Tran ID can NOT be empty...', and skip the lookup.

#### Acceptance criteria

1. If the transaction ID entry is spaces or low-values, then the system shall flag an error, redisplay the screen with the message 'Tran ID can NOT be empty...', and skip the lookup. (rules OTEI-BR-032)
2. GIVEN Transaction ID (TRNIDINI): (blank); Key pressed: ENTER WHEN the Transaction Lookup Validation processes these inputs THEN The screen is shown again with the message 'Tran ID can NOT be empty...' and no transaction is looked up (OTEI-C04-AC-01; OTEI-BR-032)
3. GIVEN Transaction ID (TRNIDINI): 0000000000000123; Key pressed: ENTER WHEN the Transaction Lookup Validation processes these inputs THEN No error; the transaction is looked up and its details are shown (OTEI-C04-AC-02; OTEI-BR-032)

### Requirement 4: OTEI-REQ-F-033 (business rule)

**Business need (OTEI-C04-N-01):** The system shall show a transaction's details when the user enters its transaction ID, or straight away when the user arrives with a transaction selected on the list.

**As built today:** When a transaction ID is entered and Enter is pressed, or the screen is opened with a transaction already selected on the Transaction List, the system shall clear the detail fields and read the transaction file (TRANSACT) by that 16-character ID.

#### Acceptance criteria

1. When a transaction ID is entered and Enter is pressed, or the screen is opened with a transaction already selected on the Transaction List, the system shall clear the detail fields and read the transaction file (TRANSACT) by that 16-character ID. (rules OTEI-BR-033)
2. GIVEN the screen shows transaction 0000000000000007 and the user types 0000000000000008 WHEN the user submits the lookup THEN the earlier details are cleared and the transaction with the 16-character ID 0000000000000008 is looked up and shown (OTEI-C04-AC-07; OTEI-BR-033)

### Requirement 5: OTEI-REQ-F-034 (formatting)

**Business need (OTEI-C04-N-02):** The system shall show the transaction's ID, card number, type code, category code, source, amount (signed, eight whole-number digits with leading zeros and two decimals), description, origination and processing timestamps, and merchant ID, name, city and ZIP.

**As built today:** When the transaction is found, the system shall show its transaction ID, card number, type code, category code, source, amount, description, origination and processing timestamps, and merchant ID, name, city and ZIP.

#### Acceptance criteria

1. When the transaction is found, the system shall show its transaction ID, card number, type code, category code, source, amount, description, origination and processing timestamps, and merchant ID, name, city and ZIP. (rules OTEI-BR-034)
2. GIVEN transaction 0000000000000007 is on file WHEN it is looked up THEN the screen shows its transaction ID, card number, type code, category code, source, amount, description, origination and processing timestamps, and merchant ID, name, city and ZIP (OTEI-C04-AC-08; OTEI-BR-034)

### Requirement 6: OTEI-REQ-F-035 (formatting)

**Business need (OTEI-C04-N-02):** The system shall show the transaction's ID, card number, type code, category code, source, amount (signed, eight whole-number digits with leading zeros and two decimals), description, origination and processing timestamps, and merchant ID, name, city and ZIP.

**As built today:** The system shall show the transaction amount on the Transaction View with a leading sign ('+' or '-'), eight whole-number digits with leading zeros, a decimal point and two decimals.

#### Acceptance criteria

1. The system shall show the transaction amount on the Transaction View with a leading sign ('+' or '-'), eight whole-number digits with leading zeros, a decimal point and two decimals. (rules OTEI-BR-035)
2. GIVEN a transaction with amount -50.25 WHEN it is shown on the Transaction details screen THEN the amount reads -00000050.25 (OTEI-C04-AC-09; OTEI-BR-035)

### Requirement 7: OTEI-REQ-F-036 (business rule)

**Business need (OTEI-C04-N-03):** The system shall show no details, and say why, when the ID is empty ('Tran ID can NOT be empty...'), not on file ('Transaction ID NOT found...') or cannot be looked up ('Unable to lookup Transaction...'), and shall log the cause of a failed lookup.

**As built today:** If no transaction exists for the entered ID, then the system shall redisplay the screen with the message 'Transaction ID NOT found...', leave the detail fields blank and place the cursor on the Tran ID field.

#### Acceptance criteria

1. If no transaction exists for the entered ID, then the system shall redisplay the screen with the message 'Transaction ID NOT found...', leave the detail fields blank and place the cursor on the Tran ID field. (rules OTEI-BR-036)
2. GIVEN Tran ID: 0000000000000099; Record exists: no WHEN the Transaction View processes these inputs THEN Message 'Transaction ID NOT found...' is shown and all detail fields are blank (OTEI-C04-AC-03; OTEI-BR-036) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: OTEI-REQ-F-037 (error handling)

**Business need (OTEI-C04-N-03):** The system shall show no details, and say why, when the ID is empty ('Tran ID can NOT be empty...'), not on file ('Transaction ID NOT found...') or cannot be looked up ('Unable to lookup Transaction...'), and shall log the cause of a failed lookup.

**As built today:** If the transaction file read fails for any reason other than not found, then the system shall write the response and reason codes to the system log and redisplay the screen with the message 'Unable to lookup Transaction...' and blank detail fields.

#### Acceptance criteria

1. If the transaction file read fails for any reason other than not found, then the system shall write the response and reason codes to the system log and redisplay the screen with the message 'Unable to lookup Transaction...' and blank detail fields. (rules OTEI-BR-037)
2. GIVEN Tran ID: 0000000000000001; File status: file closed / disabled WHEN the Transaction View processes these inputs THEN Message 'Unable to lookup Transaction...' is shown and 'RESP:… REAS:…' is written to the log (OTEI-C04-AC-04; OTEI-BR-037)

### Requirement 9: OTEI-REQ-F-038 (legacy interaction)

**Business need (OTEI-C04-N-04):** The system shall let the user clear the screen for a new lookup, go back to the screen they came from (or the main menu), or go to the transaction list.

**As built today:** When the user presses PF4 on the Transaction View screen, the system shall clear the Tran ID, all detail fields and the message and redisplay the screen with the cursor on the Tran ID field.

#### Acceptance criteria

1. When the user presses PF4 on the Transaction View screen, the system shall clear the Tran ID, all detail fields and the message and redisplay the screen with the cursor on the Tran ID field. (rules OTEI-BR-038)
2. GIVEN the Transaction details screen showing transaction 0000000000000007 and a message WHEN the user chooses Clear (PF4 on the old screen) THEN the Tran ID, all detail fields and the message are blank and focus is on the Tran ID field (OTEI-C04-AC-10; OTEI-BR-038)

### Requirement 10: OTEI-REQ-F-039 (legacy interaction)

**Business need (OTEI-C04-N-04):** The system shall let the user clear the screen for a new lookup, go back to the screen they came from (or the main menu), or go to the transaction list.

**As built today:** When the user presses PF3 on the Transaction View screen, the system shall return to the program that called it, or to the main menu (COMEN01C) if no caller is recorded, recording itself as the calling program and resetting the program context to zero.

#### Acceptance criteria

1. When the user presses PF3 on the Transaction View screen, the system shall return to the program that called it, or to the main menu (COMEN01C) if no caller is recorded, recording itself as the calling program and resetting the program context to zero. (rules OTEI-BR-039)
2. GIVEN the Transaction details screen was opened from the Transactions screen, and in a second case with no calling screen recorded WHEN the user chooses Back (PF3 on the old screen) THEN the first case returns to the Transactions screen and the second to the main menu; the screen they reach opens fresh, recording Transaction details as where the user came from (OTEI-C04-AC-11; OTEI-BR-039)

### Requirement 11: OTEI-REQ-F-040 (legacy interaction)

**Business need (OTEI-C04-N-04):** The system shall let the user clear the screen for a new lookup, go back to the screen they came from (or the main menu), or go to the transaction list.

**As built today:** When the user presses PF5 on the Transaction View screen, the system shall go to the Transaction List (COTRN00C).

#### Acceptance criteria

1. When the user presses PF5 on the Transaction View screen, the system shall go to the Transaction List (COTRN00C). (rules OTEI-BR-040)
2. GIVEN the Transaction details screen is shown WHEN the user chooses Transaction list (PF5 on the old screen) THEN the Transactions screen is shown (OTEI-C04-AC-12; OTEI-BR-040)

### Requirement 12: OTEI-REQ-F-041 (legacy interaction)

**Business need (OTEI-C04-N-05):** The system shall answer any action the details screen does not support with 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses any key other than Enter, PF3, PF4 or PF5 on the Transaction View screen, then the system shall redisplay the screen with the message 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.
