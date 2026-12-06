# Read master data read-only and stop on file errors (ASGD-C04)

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

## Screens and components

No screens: it runs as scheduled job.

## Data models

- COSTM01 (working storage of CBSTM03A): see data-contracts.md.
- CUSTREC (working storage of CBSTM03A): see data-contracts.md.
- CVACT01Y (working storage of CBSTM03A): see data-contracts.md.
- CVACT03Y (working storage of CBSTM03A): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASGD-BR-023 | Statement generation reads master data read-only: transactions and card cross-reference in key order, customers and acc… | business rule | THE statement file-access routine SHALL open the transaction, cross-reference, customer and account files for input only, so a statement run never changes any of these records. | medium | app/cbl/CBSTM03B.CBL:31-53, app/cbl/CBSTM03B.CBL:70-78, app/cbl/CBSTM03B.CBL:100-112, app/cbl/CBSTM03B.CBL:116-229 |
| ASGD-BR-024 | Statement generation reads master data read-only: transactions and card cross-reference in key order, customers and acc… | design note | WHEN the statement program asks to open, read or close the transaction file (TRNXFILE) or the card cross-reference file (XREFFILE), THE statement file-access routine SHALL open the file for reading only, read records one after another in key order, and close it. | medium | app/cbl/CBSTM03B.CBL:31-53, app/cbl/CBSTM03B.CBL:70-78, app/cbl/CBSTM03B.CBL:100-112, app/cbl/CBSTM03B.CBL:116-229 |
| ASGD-BR-025 | Statement generation reads master data read-only: transactions and card cross-reference in key order, customers and acc… | design note | WHEN the statement program asks to read the customer file (CUSTFILE) or the account file (ACCTFILE) by key, THE statement file-access routine SHALL use the first key-length characters of the key passed as the 9-character customer ID or 11-digit account ID and copy the record found into the caller's 1,000-byte data area. | medium | app/cbl/CBSTM03B.CBL:31-53, app/cbl/CBSTM03B.CBL:70-78, app/cbl/CBSTM03B.CBL:100-112, app/cbl/CBSTM03B.CBL:116-229 |
| ASGD-BR-026 | Every file request returns that file's status code as the result; an unknown file name returns nothing | legacy interaction | WHEN the statement program asks the file-access routine to open, read or close the transaction, card cross-reference, customer or account file, THE file-access routine SHALL return that file's two-character status code to the caller (for example '00' success, '10' end of file, '23' record not found). | medium | app/cbl/CBSTM03B.CBL:118-131, app/cbl/CBSTM03B.CBL:151-152, app/cbl/CBSTM03B.CBL:200-201, app/cbl/CBSTM03B.CBL:225-226 |
| ASGD-BR-027 | Statement generation reads master data read-only: transactions and card cross-reference in key order, customers and acc… | error handling | THE statement file-access routine SHALL return the file status of each open, read or close to the statement program, which decides what to do with it. | medium | app/cbl/CBSTM03B.CBL:31-53, app/cbl/CBSTM03B.CBL:70-78, app/cbl/CBSTM03B.CBL:100-112, app/cbl/CBSTM03B.CBL:116-229 |
| ASGD-BR-028 | Every file request returns that file's status code as the result; an unknown file name returns nothing | legacy interaction | WHEN the file name given is not TRNXFILE, XREFFILE, CUSTFILE or ACCTFILE, THE file-access routine SHALL return without touching any file and leave the return code as the caller set it. | medium | app/cbl/CBSTM03B.CBL:118-131, app/cbl/CBSTM03B.CBL:151-152, app/cbl/CBSTM03B.CBL:200-201, app/cbl/CBSTM03B.CBL:225-226 |
| ASGD-BR-029 | The customer and account for each card must exist, or the run aborts | error handling | WHEN the customer named on a card cross-reference cannot be read from the customer file, THE statement batch SHALL display 'ERROR READING CUSTFILE' and the return code, then abend, producing no further statements. | medium | app/cbl/CBSTM03A.CBL:368-414, app/cbl/CBSTM03A.CBL:921-923, app/cbl/CBSTM03B.CBL:181-226 |
| ASGD-BR-030 | Every file request returns that file's status code as the result; an unknown file name returns nothing | error handling | WHEN reading the customer or account for a card does not return status '00', THE statement program SHALL display 'ERROR READING CUSTFILE' (or 'ERROR READING ACCTFILE') and 'RETURN CODE: ' with the status, and stop the run abnormally rather than skip the card. | medium | app/cbl/CBSTM03B.CBL:118-131, app/cbl/CBSTM03B.CBL:151-152, app/cbl/CBSTM03B.CBL:200-201, app/cbl/CBSTM03B.CBL:225-226 |
| ASGD-BR-031 | The customer and account for each card must exist, or the run aborts | error handling | WHEN the account named on a card cross-reference cannot be read from the account file, THE statement batch SHALL display 'ERROR READING ACCTFILE' and the return code, then abend, producing no further statements. | medium | app/cbl/CBSTM03A.CBL:368-414, app/cbl/CBSTM03A.CBL:921-923, app/cbl/CBSTM03B.CBL:181-226 |
| ASGD-BR-032 | File return-code acceptance and end-of-file handling | error handling | WHEN opening the transaction file or reading its first record returns a status other than '00' or '04', THE statement batch SHALL display 'ERROR OPENING TRNXFILE' or 'ERROR READING TRNXFILE' with the return code and abend. | medium | app/cbl/CBSTM03A.CBL:730-761, app/cbl/CBSTM03B.CBL:133-152 |

### Worked examples

- ASGD-BR-023: file name = 'ACCTFILE'; operation = 'O' (open) → The account file is opened for reading only; no account record can be updated during the statement run.
- ASGD-BR-024: file name = 'XREFFILE'; operation = 'R' (read next) → The next cross-reference record in card-number order is copied into the caller's 1,000-byte data area and the file status is returned.
- ASGD-BR-025: file name = 'CUSTFILE'; operation = 'K' (read by key); key = 000000001; key length = 9 → Customer 000000001 is read and its record is returned to the statement program with status '00'.
- ASGD-BR-025: file name = 'ACCTFILE'; operation = 'K' (read by key); key = 00000000001; key length = 11 → Account 00000000001 is read and its record is returned to the statement program.
- ASGD-BR-026: file name = CUSTFILE; operation = K (read by key); customer ID = 000000999 (not on file) → The routine returns status '23'.
- ASGD-BR-026: file name = XREFFILE; operation = R (read next); position = after the last cross-reference record → The routine returns status '10', which the statement program treats as end of file.
- ASGD-BR-027: file name = 'TRNXFILE'; operation = 'R' (read next); situation = no more transactions → The status '10' is returned to the statement program.
- ASGD-BR-028: file name = STMTFILE; return code set by caller = '00' → No file is opened or read; the caller gets '00' back unchanged.
- ASGD-BR-030: file name = ACCTFILE; returned status = '00' → The account record is used and the statement continues.

## Decision tables

#### File request outcome by file and status

| File | Operation | Status returned | Statement run action | Rule |
|---|---|---|---|---|
| CUSTFILE | read by key | not '00' | Display 'ERROR READING CUSTFILE' and the return code; abend, no further statements | ASGD-BR-029 |
| ACCTFILE | read by key | not '00' | Display 'ERROR READING ACCTFILE' and the return code; abend, no further statements | ASGD-BR-031 |
| CUSTFILE or ACCTFILE | read by key | not '00' | Stop the run abnormally rather than skip the card | ASGD-BR-030 |
| TRNXFILE | open or first read | other than '00' or '04' | Display 'ERROR OPENING TRNXFILE' or 'ERROR READING TRNXFILE' with the return code; abend | ASGD-BR-032 |
| Not TRNXFILE, XREFFILE, CUSTFILE or ACCTFILE | any | none | Return without touching any file; return code left as caller set it | ASGD-BR-028 |
| XREFFILE | open or read | other than '00' or '10' | **Gap:** No rule says what the statement run does when the cross-reference file cannot be opened or read. | |
| TRNXFILE | later read (after the first) | other than '00', '04' or '10' | **Gap:** No rule says what happens when a later transaction read fails. | |
| Any of the four files | close | not '00' | **Gap:** No rule says what happens when closing a file fails. | |
| CUSTFILE or ACCTFILE | open | not '00' | **Gap:** No rule says what happens when the customer or account file cannot be opened. | |


## Design notes

- ASGD-BR-024: Read transactions and card cross-references through read-only, ordered queries (by key), e.g. a read-only connection or repository with no write methods.
- ASGD-BR-025: Look up customers by customer ID and accounts by account ID with read-only keyed lookups returning a typed record, not a fixed 1,000-byte data area.

## Open questions

- SME-043: When the statement file-access routine gets an unknown file name, or an operation the file does not support, should it return an explicit error instead of leaving the caller's return code unchanged? (Batch operations) On ASGD-BR-030.
- DEF-161: Is this intended? An empty transaction file abends the job on the first read ('10' is not accepted there) instead of producing statements with no transactions, while later reads treat '10' as normal end of file. (Subject-matter expert) On ASGD-BR-032.
- DEF-162: Is this intended? An operation the routine does not handle for a file (for example read-by-key on TRNXFILE, or the defined but unimplemented write 'W' and rewrite 'Z' codes) does nothing but still returns that file's previous status, often '00'. An unknown file name likewise leaves the caller's '00'. Either way the caller is told the request succeeded. (Subject-matter expert) On ASGD-BR-030.
- DEF-172: Confirm this is deliberate: The routine's interface defines write ('W') and rewrite ('Z') operations, but no file section handles them, and an unknown operation or file name returns without setting a status. A caller using those codes would get back whatever status it passed in. (Subject-matter expert) On ASGD-BR-027.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (12 in all).
