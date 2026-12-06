# Requirements: Post valid transactions to the transaction master (DTPIP-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Daily Transaction Processing and Interest Posting · runs as scheduled job · risk high

## Introduction

Each transaction that passes the nightly checks is posted. Its category balance and account balances are updated first, and then it is recorded in the transaction history exactly as received, stamped with the time it was posted. It must never record a transaction without its balance updates, never alter the transaction's own details, and must stop the run rather than lose a posted transaction.

**User story:** As a card operations manager, I want each valid daily transaction posted in a fixed order and recorded in the transaction master with a processing timestamp, so that balances and transaction history stay consistent.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C03-N-01**: The system shall post each day's valid transactions against the card cross-reference, accounts, category balances and transaction history, updating the category balance, then the account balances, then recording the transaction. (restates DTPIP-REQ-F-012, DTPIP-REQ-F-013)
- **DTPIP-C03-N-02**: The system shall record each posted transaction with all its details as received: transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and origination time. (restates DTPIP-REQ-F-014)
- **DTPIP-C03-N-03**: The system shall stamp each posted transaction with the time it was posted, in the format 'YYYY-MM-DD-HH.MM.SS.hh0000'. (restates DTPIP-REQ-F-015)
- **DTPIP-C03-N-04**: The system shall stop the run with 'ERROR WRITING TO TRANSACTION FILE' and the cause (abend code 999) if a posted transaction cannot be recorded, for example because its transaction ID already exists. (restates DTPIP-REQ-F-016)

## Requirements

### Requirement 1: DTPIP-REQ-F-012 (design note)

**Business need (DTPIP-C03-N-01):** The system shall post each day's valid transactions against the card cross-reference, accounts, category balances and transaction history, updating the category balance, then the account balances, then recording the transaction.

**As built today:** The system shall run the transaction posting over the daily transaction file with shared access to the transaction master, card cross-reference, account master and transaction category balance file.

#### Acceptance criteria

1. The system shall run the transaction posting over the daily transaction file with shared access to the transaction master, card cross-reference, account master and transaction category balance file. (rules DTPIP-BR-016)
2. GIVEN job: POSTTRAN submitted WHEN the Daily Transaction Posting job processes these inputs THEN CBTRN02C runs reading AWS.M2.CARDDEMO.DALYTRAN.PS and the four VSAM files (DTPIP-C03-AC-01; DTPIP-BR-016)

### Requirement 2: DTPIP-REQ-F-013 (business rule)

**Business need (DTPIP-C03-N-01):** The system shall post each day's valid transactions against the card cross-reference, accounts, category balances and transaction history, updating the category balance, then the account balances, then recording the transaction.

**As built today:** When a daily transaction passes validation, the system shall first add its amount to the account's balance for its transaction type and category, then update the account balances, then write it to the transaction master.

#### Acceptance criteria

1. When a daily transaction passes validation, the system shall first add its amount to the account's balance for its transaction type and category, then update the account balances, then write it to the transaction master. (rules DTPIP-BR-017, DTPIP-BR-018)
2. GIVEN transaction amount: 50.00; validation result: passed WHEN the posting run processes these inputs THEN The category balance and the account balance each go up by 50.00, and the transaction appears in the transaction master. (DTPIP-C03-AC-02; DTPIP-BR-017)
3. GIVEN Card number: found in card cross-reference; Account: found, within limit, not expired WHEN the Transaction Posting processes these inputs THEN Category balance and account are updated and the transaction appears in the transaction master. (DTPIP-C03-AC-03; DTPIP-BR-018)

### Requirement 3: DTPIP-REQ-F-014 (business rule)

**Business need (DTPIP-C03-N-02):** The system shall record each posted transaction with all its details as received: transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and origination time.

**As built today:** When a daily transaction passes validation, the system shall build the posted transaction from it, copying unchanged the transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and origination timestamp.

#### Acceptance criteria

1. When a daily transaction passes validation, the system shall build the posted transaction from it, copying unchanged the transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and origination timestamp. (rules DTPIP-BR-019, DTPIP-BR-017)
2. GIVEN Daily transaction ID: 0000000000000123; Amount: 150.00; Origination timestamp: 2025-04-28-14.02.11.000000 WHEN the Transaction Posting processes these inputs THEN The posted transaction has ID 0000000000000123, amount 150.00 and origination timestamp 2025-04-28-14.02.11.000000, with all other descriptive and merchant fields copied as received. (DTPIP-C03-AC-04; DTPIP-BR-019)

### Requirement 4: DTPIP-REQ-F-015 (business rule)

**Business need (DTPIP-C03-N-03):** The system shall stamp each posted transaction with the time it was posted, in the format 'YYYY-MM-DD-HH.MM.SS.hh0000'.

**As built today:** The system shall stamp each posted transaction with its processing time from the system clock at posting, in the format 'YYYY-MM-DD-HH.MM.SS.hh0000'.

#### Acceptance criteria

1. The system shall stamp each posted transaction with its processing time from the system clock at posting, in the format 'YYYY-MM-DD-HH.MM.SS.hh0000'. (rules DTPIP-BR-020, DTPIP-BR-017)
2. GIVEN a daily transaction that passed validation and a system clock reading of 2026-12-06 14:30:15.27 at posting WHEN the transaction is written to the transaction master THEN its processing timestamp is '2026-12-06-14.30.15.270000' and its origination timestamp is unchanged from the daily transaction (DTPIP-C03-AC-07; DTPIP-BR-020, DTPIP-BR-017)

### Requirement 5: DTPIP-REQ-F-016 (error handling)

**Business need (DTPIP-C03-N-04):** The system shall stop the run with 'ERROR WRITING TO TRANSACTION FILE' and the cause (abend code 999) if a posted transaction cannot be recorded, for example because its transaction ID already exists.

**As built today:** If writing the posted transaction to the transaction master fails (any file status other than '00', such as a duplicate transaction ID), then the system shall display 'ERROR WRITING TO TRANSACTION FILE' with the file status and abend the job with code 999.

#### Acceptance criteria

1. If writing the posted transaction to the transaction master fails (any file status other than '00', such as a duplicate transaction ID), then the system shall display 'ERROR WRITING TO TRANSACTION FILE' with the file status and abend the job with code 999. (rules DTPIP-BR-021, DTPIP-BR-022)
2. GIVEN transaction master write: fails, for example duplicate transaction ID WHEN the posting run processes these inputs THEN 'ERROR WRITING TO TRANSACTION FILE' is displayed and the job abends. (DTPIP-C03-AC-05; DTPIP-BR-021)
3. GIVEN Transaction ID: already in the transaction master; File status: 22 WHEN the Transaction Posting processes these inputs THEN 'ERROR WRITING TO TRANSACTION FILE' and 'ABENDING PROGRAM' are displayed and the job abends with code 999. (DTPIP-C03-AC-06; DTPIP-BR-022)
