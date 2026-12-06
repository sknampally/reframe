# Feature specification: Post valid transactions to the transaction master

**Feature:** DTPIP-C03 · Daily Transaction Processing and Interest Posting · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (DTPIP-C03)

As a card operations manager, I want each valid daily transaction posted in a fixed order and recorded in the transaction master with a processing timestamp, so that balances and transaction history stay consistent.

Each transaction that passes the nightly checks is posted. Its category balance and account balances are updated first, and then it is recorded in the transaction history exactly as received, stamped with the time it was posted. It must never record a transaction without its balance updates, never alter the transaction's own details, and must stop the run rather than lose a posted transaction.

**Acceptance scenarios:**

1. **Given** job: POSTTRAN submitted, **when** the Daily Transaction Posting job processes these inputs, **then** CBTRN02C runs reading AWS.M2.CARDDEMO.DALYTRAN.PS and the four VSAM files (DTPIP-C03-AC-01)
2. **Given** transaction amount: 50.00; validation result: passed, **when** the posting run processes these inputs, **then** The category balance and the account balance each go up by 50.00, and the transaction appears in the transaction master. (DTPIP-C03-AC-02)
3. **Given** Card number: found in card cross-reference; Account: found, within limit, not expired, **when** the Transaction Posting processes these inputs, **then** Category balance and account are updated and the transaction appears in the transaction master. (DTPIP-C03-AC-03)
4. **Given** Daily transaction ID: 0000000000000123; Amount: 150.00; Origination timestamp: 2025-04-28-14.02.11.000000, **when** the Transaction Posting processes these inputs, **then** The posted transaction has ID 0000000000000123, amount 150.00 and origination timestamp 2025-04-28-14.02.11.000000, with all other descriptive and merchant fields copied as received. (DTPIP-C03-AC-04)
5. **Given** transaction master write: fails, for example duplicate transaction ID, **when** the posting run processes these inputs, **then** 'ERROR WRITING TO TRANSACTION FILE' is displayed and the job abends. (DTPIP-C03-AC-05)
6. **Given** Transaction ID: already in the transaction master; File status: 22, **when** the Transaction Posting processes these inputs, **then** 'ERROR WRITING TO TRANSACTION FILE' and 'ABENDING PROGRAM' are displayed and the job abends with code 999. (DTPIP-C03-AC-06)
7. **Given** a daily transaction that passed validation and a system clock reading of 2026-12-06 14:30:15.27 at posting, **when** the transaction is written to the transaction master, **then** its processing timestamp is '2026-12-06-14.30.15.270000' and its origination timestamp is unchanged from the daily transaction (DTPIP-C03-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C03-N-01**: The system shall post each day's valid transactions against the card cross-reference, accounts, category balances and transaction history, updating the category balance, then the account balances, then recording the transaction. (restates DTPIP-REQ-F-012, DTPIP-REQ-F-013)
- **DTPIP-C03-N-02**: The system shall record each posted transaction with all its details as received: transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and origination time. (restates DTPIP-REQ-F-014)
- **DTPIP-C03-N-03**: The system shall stamp each posted transaction with the time it was posted, in the format 'YYYY-MM-DD-HH.MM.SS.hh0000'. (restates DTPIP-REQ-F-015)
- **DTPIP-C03-N-04**: The system shall stop the run with 'ERROR WRITING TO TRANSACTION FILE' and the cause (abend code 999) if a posted transaction cannot be recorded, for example because its transaction ID already exists. (restates DTPIP-REQ-F-016)

## Requirements

### Functional requirements

- **DTPIP-REQ-F-012** (design note): The system shall post each day's valid transactions against the card cross-reference, accounts, category balances and transaction history, updating the category balance, then the account balances, then recording the transaction. *As built today:* The system shall run the transaction posting over the daily transaction file with shared access to the transaction master, card cross-reference, account master and transaction category balance file. Rules: DTPIP-BR-016.
- **DTPIP-REQ-F-013** (business rule): The system shall post each day's valid transactions against the card cross-reference, accounts, category balances and transaction history, updating the category balance, then the account balances, then recording the transaction. *As built today:* When a daily transaction passes validation, the system shall first add its amount to the account's balance for its transaction type and category, then update the account balances, then write it to the transaction master. Rules: DTPIP-BR-017, DTPIP-BR-018.
- **DTPIP-REQ-F-014** (business rule): The system shall record each posted transaction with all its details as received: transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and origination time. *As built today:* When a daily transaction passes validation, the system shall build the posted transaction from it, copying unchanged the transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and origination timestamp. Rules: DTPIP-BR-019, DTPIP-BR-017.
- **DTPIP-REQ-F-015** (business rule): The system shall stamp each posted transaction with the time it was posted, in the format 'YYYY-MM-DD-HH.MM.SS.hh0000'. *As built today:* The system shall stamp each posted transaction with its processing time from the system clock at posting, in the format 'YYYY-MM-DD-HH.MM.SS.hh0000'. Rules: DTPIP-BR-020, DTPIP-BR-017.
- **DTPIP-REQ-F-016** (error handling): The system shall stop the run with 'ERROR WRITING TO TRANSACTION FILE' and the cause (abend code 999) if a posted transaction cannot be recorded, for example because its transaction ID already exists. *As built today:* If writing the posted transaction to the transaction master fails (any file status other than '00', such as a duplicate transaction ID), then the system shall display 'ERROR WRITING TO TRANSACTION FILE' with the file status and abend the job with code 999. Rules: DTPIP-BR-021, DTPIP-BR-022.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-016 | Post daily transactions and capture rejects | design note | THE Daily Transaction Posting job SHALL run the transaction posting program (CBTRN02C) over the daily transaction file (DALYTRAN), with shared access to the transaction master (TRANFILE), card cross-reference (XREFFILE), account master (ACCTFILE) and transaction category balance file (TCATBALF). | medium | app/jcl/POSTTRAN.jcl:19-42 |
| DTPIP-BR-017 | Sequence posting of valid transaction | business rule | WHEN a daily transaction passes validation, THE posting run SHALL first add its amount to the account's balance for its transaction type and category, then update the account balances, then write it to the transaction master with the original data and a processing timestamp. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |
| DTPIP-BR-018 | Build posted transaction record | business rule | WHEN a daily transaction passes validation, THE Transaction Posting SHALL first update the transaction category balance, then update the account balances, and then write the posted transaction to the transaction master (TRANSACT-FILE). | high | app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:562-579, app/cbl/CBTRN02C.cbl:692-705, app/cbl/CBTRN02C.cbl:150-174 |
| DTPIP-BR-019 | Build posted transaction record | design note | WHEN a daily transaction passes validation, THE Transaction Posting SHALL build the posted transaction from it, copying unchanged the transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and origination timestamp. | high | app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:562-579, app/cbl/CBTRN02C.cbl:692-705, app/cbl/CBTRN02C.cbl:150-174 |
| DTPIP-BR-020 | Format current processing timestamp | design note | THE Transaction Posting SHALL stamp each posted transaction with its processing time as year-month-day-hour.minute.second.hundredths followed by '0000' (format 'YYYY-MM-DD-HH.MM.SS.hh0000'), taken from the system clock at posting. | high | app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:562-579, app/cbl/CBTRN02C.cbl:692-705, app/cbl/CBTRN02C.cbl:150-174 |
| DTPIP-BR-021 | Post validated transaction in sequence | error handling | WHEN writing a posted transaction to the transaction master fails, THE posting run SHALL display 'ERROR WRITING TO TRANSACTION FILE' with the file status and abend. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |
| DTPIP-BR-022 | Write posted transaction record | error handling | WHEN writing the posted transaction to the transaction master fails (any file status other than '00', such as a duplicate transaction ID), THE Transaction Posting SHALL display 'ERROR WRITING TO TRANSACTION FILE' with the file status and abend the job with code 999. | high | app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:562-579, app/cbl/CBTRN02C.cbl:692-705, app/cbl/CBTRN02C.cbl:150-174 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA01Y (file record)
- CVTRA05Y (file record)
- CVTRA06Y (file record)

### Needs clarification

- SME-047: During posting, failure reason 109 is set after the category balance has already been updated. Should the new system undo that balance update, reject the transaction, or both? (Business analyst, card operations) On DTPIP-BR-016, DTPIP-BR-017, DTPIP-BR-021, DTPIP-BR-019, DTPIP-BR-020, DTPIP-BR-022.
- SME-048: Posting updates category balances, accounts and transactions one after another, and a failure stops the run without undoing earlier updates. What must count as one unit of work, and how should a partly posted run be restarted? (Batch operations / architecture) On DTPIP-BR-016, DTPIP-BR-017, DTPIP-BR-021, DTPIP-BR-019, DTPIP-BR-020, DTPIP-BR-022.
- SME-049: The card-expiry check compares the account's expiration date with the first 10 characters of the transaction's timestamp. Is this meant as a calendar-date comparison, and what date format do both values use? (Data architecture) On DTPIP-BR-016, DTPIP-BR-017, DTPIP-BR-021, DTPIP-BR-019, DTPIP-BR-020, DTPIP-BR-022.
- DEF-074: Is this intended? If rewriting the account record fails, the run sets failure reason 109 'ACCOUNT RECORD NOT FOUND' after posting has started, but nothing checks it. The category balance stays updated, the transaction is still written to the master, and it is neither counted as a reject nor written to the rejects file. (Subject-matter expert) On DTPIP-BR-017, DTPIP-BR-021.

### Decision table gaps

None.
