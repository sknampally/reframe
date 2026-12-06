# Requirements: Read master data read-only and stop on file errors (ASGD-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Account Statement Generation and Delivery · runs as scheduled job · risk high

## Introduction

Ensures the statement run only reads transaction, card, customer and account data and never changes it, and stops the whole run with a clear error when required data cannot be read. It serves the statement operations team. It must never alter a record, and never skip a card silently or produce a statement with a missing customer or account.

**User story:** As a statement operations team, I want the statement run to read master files without changing them and to stop when required data cannot be read, so that no incomplete statements are produced and no records are altered.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASGD-C04-N-01**: The system shall only read transaction, card, customer and account data during a statement run, so that a run never changes any of these records. (restates ASGD-REQ-N-002, ASGD-REQ-F-022)
- **ASGD-C04-N-02**: The system shall find each card's customer by its 9-character customer ID and its account by its 11-digit account ID. (restates ASGD-REQ-F-023)
- **ASGD-C04-N-03**: The system shall report the outcome of every read of statement data to the statement run (for example '00' success, '10' end of data, '23' record not found), which decides what to do, and shall touch no data when asked for anything other than transactions, cards, customers or accounts. (restates ASGD-REQ-F-024, ASGD-REQ-F-025)
- **ASGD-C04-N-04**: The system shall stop the statement run, producing no further statements, when a card's customer or account cannot be read, showing 'ERROR READING CUSTFILE' or 'ERROR READING ACCTFILE' and 'RETURN CODE: ' with the status, rather than skipping the card. (restates ASGD-REQ-F-026, ASGD-REQ-F-027)
- **ASGD-C04-N-05**: The system shall stop the statement run when the transactions cannot be opened or their first record read (any status other than '00' or '04'), showing 'ERROR OPENING TRNXFILE' or 'ERROR READING TRNXFILE' with the return code. (restates ASGD-REQ-F-028)

## Requirements

### Requirement 1: ASGD-REQ-N-002 (business rule)

**Business need (ASGD-C04-N-01):** The system shall only read transaction, card, customer and account data during a statement run, so that a run never changes any of these records.

**As built today:** The system shall open the transaction, cross-reference, customer and account files for input only, so that a statement run never changes any of these records.

#### Acceptance criteria

1. The system shall open the transaction, cross-reference, customer and account files for input only, so that a statement run never changes any of these records. (rules ASGD-BR-023)
2. GIVEN file name: 'ACCTFILE'; operation: 'O' (open) WHEN the statement file-access routine processes these inputs THEN The account file is opened for reading only; no account record can be updated during the statement run. (ASGD-C04-AC-01; ASGD-BR-023)

### Requirement 2: ASGD-REQ-F-022 (design note)

**Business need (ASGD-C04-N-01):** The system shall only read transaction, card, customer and account data during a statement run, so that a run never changes any of these records.

**As built today:** When the statement program asks to open, read or close the transaction file or the card cross-reference file, the system shall open the file for reading only, read records one after another in key order, and close it.

#### Acceptance criteria

1. When the statement program asks to open, read or close the transaction file or the card cross-reference file, the system shall open the file for reading only, read records one after another in key order, and close it. (rules ASGD-BR-024)
2. GIVEN file name: 'XREFFILE'; operation: 'R' (read next) WHEN the statement file-access routine processes these inputs THEN The next cross-reference record in card-number order is copied into the caller's 1,000-byte data area and the file status is returned. (ASGD-C04-AC-02; ASGD-BR-024)

### Requirement 3: ASGD-REQ-F-023 (design note)

**Business need (ASGD-C04-N-02):** The system shall find each card's customer by its 9-character customer ID and its account by its 11-digit account ID.

**As built today:** When the statement program asks to read the customer file or the account file by key, the system shall use the first key-length characters of the key passed as the 9-character customer ID or 11-digit account ID and copy the record found into the caller's 1,000-byte data area.

#### Acceptance criteria

1. When the statement program asks to read the customer file or the account file by key, the system shall use the first key-length characters of the key passed as the 9-character customer ID or 11-digit account ID and copy the record found into the caller's 1,000-byte data area. (rules ASGD-BR-025)
2. GIVEN file name: 'CUSTFILE'; operation: 'K' (read by key); key: 000000001; key length: 9 WHEN the statement file-access routine processes these inputs THEN Customer 000000001 is read and its record is returned to the statement program with status '00'. (ASGD-C04-AC-03; ASGD-BR-025)
3. GIVEN file name: 'ACCTFILE'; operation: 'K' (read by key); key: 00000000001; key length: 11 WHEN the statement file-access routine processes these inputs THEN Account 00000000001 is read and its record is returned to the statement program. (ASGD-C04-AC-04; ASGD-BR-025)

### Requirement 4: ASGD-REQ-F-024 (error handling)

**Business need (ASGD-C04-N-03):** The system shall report the outcome of every read of statement data to the statement run (for example '00' success, '10' end of data, '23' record not found), which decides what to do, and shall touch no data when asked for anything other than transactions, cards, customers or accounts.

**As built today:** When the statement program asks to open, read or close the transaction, card cross-reference, customer or account file, the system shall return that file's two-character status code (for example '00' success, '10' end of file, '23' record not found) to the statement program, which decides what to do with it.

#### Acceptance criteria

1. When the statement program asks to open, read or close the transaction, card cross-reference, customer or account file, the system shall return that file's two-character status code (for example '00' success, '10' end of file, '23' record not found) to the statement program, which decides what to do with it. (rules ASGD-BR-026, ASGD-BR-027)
2. GIVEN file name: 'TRNXFILE'; operation: 'R' (read next); situation: no more transactions WHEN the statement file-access routine processes these inputs THEN The status '10' is returned to the statement program. (ASGD-C04-AC-05; ASGD-BR-027)

### Requirement 5: ASGD-REQ-F-025 (legacy interaction)

**Business need (ASGD-C04-N-03):** The system shall report the outcome of every read of statement data to the statement run (for example '00' success, '10' end of data, '23' record not found), which decides what to do, and shall touch no data when asked for anything other than transactions, cards, customers or accounts.

**As built today:** If the file name given is not TRNXFILE, XREFFILE, CUSTFILE or ACCTFILE, then the system shall return without touching any file and leave the return code as the caller set it.

#### Acceptance criteria

1. If the file name given is not TRNXFILE, XREFFILE, CUSTFILE or ACCTFILE, then the system shall return without touching any file and leave the return code as the caller set it. (rules ASGD-BR-028)
2. GIVEN A data request names 'OTHERFIL' and the caller has set the return code to '99' WHEN The request is made THEN No transaction, card, customer or account data is opened or read and the return code is still '99' (ASGD-C04-AC-07; ASGD-BR-028)

### Requirement 6: ASGD-REQ-F-026 (error handling)

**Business need (ASGD-C04-N-04):** The system shall stop the statement run, producing no further statements, when a card's customer or account cannot be read, showing 'ERROR READING CUSTFILE' or 'ERROR READING ACCTFILE' and 'RETURN CODE: ' with the status, rather than skipping the card.

**As built today:** If reading the customer named on a card cross-reference does not return status '00', then the system shall display 'ERROR READING CUSTFILE' and 'RETURN CODE: ' with the status, and abend, producing no further statements rather than skipping the card.

#### Acceptance criteria

1. If reading the customer named on a card cross-reference does not return status '00', then the system shall display 'ERROR READING CUSTFILE' and 'RETURN CODE: ' with the status, and abend, producing no further statements rather than skipping the card. (rules ASGD-BR-029, ASGD-BR-030)
2. GIVEN Card 4111111111111111 names customer 000000099 and reading that customer returns status '23' WHEN The statement for that card is being produced THEN 'ERROR READING CUSTFILE' and 'RETURN CODE: 23' are shown, the run ends abnormally and no statement is produced for that card or any later card (ASGD-C04-AC-11; ASGD-BR-029, ASGD-BR-030)

### Requirement 7: ASGD-REQ-F-027 (error handling)

**Business need (ASGD-C04-N-04):** The system shall stop the statement run, producing no further statements, when a card's customer or account cannot be read, showing 'ERROR READING CUSTFILE' or 'ERROR READING ACCTFILE' and 'RETURN CODE: ' with the status, rather than skipping the card.

**As built today:** If reading the account named on a card cross-reference does not return status '00', then the system shall display 'ERROR READING ACCTFILE' and 'RETURN CODE: ' with the status, and abend, producing no further statements rather than skipping the card.

#### Acceptance criteria

1. If reading the account named on a card cross-reference does not return status '00', then the system shall display 'ERROR READING ACCTFILE' and 'RETURN CODE: ' with the status, and abend, producing no further statements rather than skipping the card. (rules ASGD-BR-031, ASGD-BR-030)
2. GIVEN file name: ACCTFILE; returned status: '00' WHEN the statement program processes these inputs THEN The account record is used and the statement continues. (ASGD-C04-AC-06; ASGD-BR-030)
3. GIVEN Card 4111111111111111 names account 00000000099 and reading that account returns status '23' WHEN The statement for that card is being produced THEN 'ERROR READING ACCTFILE' and 'RETURN CODE: 23' are shown, the run ends abnormally and no statement is produced for that card or any later card (ASGD-C04-AC-12; ASGD-BR-031, ASGD-BR-030)

### Requirement 8: ASGD-REQ-F-028 (error handling)

**Business need (ASGD-C04-N-05):** The system shall stop the statement run when the transactions cannot be opened or their first record read (any status other than '00' or '04'), showing 'ERROR OPENING TRNXFILE' or 'ERROR READING TRNXFILE' with the return code.

**As built today:** If opening the transaction file or reading its first record returns a status other than '00' or '04', then the system shall display 'ERROR OPENING TRNXFILE' or 'ERROR READING TRNXFILE' with the return code and abend.

#### Acceptance criteria

1. If opening the transaction file or reading its first record returns a status other than '00' or '04', then the system shall display 'ERROR OPENING TRNXFILE' or 'ERROR READING TRNXFILE' with the return code and abend. (rules ASGD-BR-032)
2. GIVEN Opening the transactions returns status '35' WHEN The statement run starts THEN 'ERROR OPENING TRNXFILE' is shown with return code 35 and the run ends abnormally without producing statements (ASGD-C04-AC-08; ASGD-BR-032)
3. GIVEN Opening the transactions succeeds and reading the first record returns status '04' WHEN The statement run loads the transactions THEN No error is shown and the run continues (ASGD-C04-AC-09; ASGD-BR-032)
4. GIVEN Opening the transactions succeeds and reading the first record returns status '30' WHEN The statement run loads the transactions THEN 'ERROR READING TRNXFILE' is shown with return code 30 and the run ends abnormally (ASGD-C04-AC-10; ASGD-BR-032)
