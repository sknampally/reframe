# Post valid transactions to the transaction master (DTPIP-C03)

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

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBTRN02C. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

#### CVACT03Y

File record of CBTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA01Y

File record of CBTRN02C. Source: `app/cpy/CVTRA01Y.cpy`.

Record `TRAN-CAT-BAL-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRANCAT-ACCT-ID | TRAN-CAT-KEY | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| TRANCAT-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRANCAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-CAT-BAL |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| FILLER |  | X(22) | text, 22 characters | string | VARCHAR(22) |  |

#### CVTRA05Y

File record of CBTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |

#### CVTRA06Y

File record of CBTRN02C. Source: `app/cpy/CVTRA06Y.cpy`.

Record `DALYTRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| DALYTRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| DALYTRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| DALYTRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| DALYTRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| DALYTRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| DALYTRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| DALYTRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| DALYTRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| DALYTRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| DALYTRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| DALYTRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| DALYTRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| DALYTRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-016 | Post daily transactions and capture rejects | design note | THE Daily Transaction Posting job SHALL run the transaction posting program (CBTRN02C) over the daily transaction file (DALYTRAN), with shared access to the transaction master (TRANFILE), card cross-reference (XREFFILE), account master (ACCTFILE) and transaction category balance file (TCATBALF). | medium | app/jcl/POSTTRAN.jcl:19-42 |
| DTPIP-BR-017 | Sequence posting of valid transaction | business rule | WHEN a daily transaction passes validation, THE posting run SHALL first add its amount to the account's balance for its transaction type and category, then update the account balances, then write it to the transaction master with the original data and a processing timestamp. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |
| DTPIP-BR-018 | Build posted transaction record | business rule | WHEN a daily transaction passes validation, THE Transaction Posting SHALL first update the transaction category balance, then update the account balances, and then write the posted transaction to the transaction master (TRANSACT-FILE). | high | app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:562-579, app/cbl/CBTRN02C.cbl:692-705, app/cbl/CBTRN02C.cbl:150-174 |
| DTPIP-BR-019 | Build posted transaction record | design note | WHEN a daily transaction passes validation, THE Transaction Posting SHALL build the posted transaction from it, copying unchanged the transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and origination timestamp. | high | app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:562-579, app/cbl/CBTRN02C.cbl:692-705, app/cbl/CBTRN02C.cbl:150-174 |
| DTPIP-BR-020 | Format current processing timestamp | design note | THE Transaction Posting SHALL stamp each posted transaction with its processing time as year-month-day-hour.minute.second.hundredths followed by '0000' (format 'YYYY-MM-DD-HH.MM.SS.hh0000'), taken from the system clock at posting. | high | app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:562-579, app/cbl/CBTRN02C.cbl:692-705, app/cbl/CBTRN02C.cbl:150-174 |
| DTPIP-BR-021 | Post validated transaction in sequence | error handling | WHEN writing a posted transaction to the transaction master fails, THE posting run SHALL display 'ERROR WRITING TO TRANSACTION FILE' with the file status and abend. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |
| DTPIP-BR-022 | Write posted transaction record | error handling | WHEN writing the posted transaction to the transaction master fails (any file status other than '00', such as a duplicate transaction ID), THE Transaction Posting SHALL display 'ERROR WRITING TO TRANSACTION FILE' with the file status and abend the job with code 999. | high | app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:562-579, app/cbl/CBTRN02C.cbl:692-705, app/cbl/CBTRN02C.cbl:150-174 |

### Worked examples

- DTPIP-BR-016: job = POSTTRAN submitted → CBTRN02C runs reading AWS.M2.CARDDEMO.DALYTRAN.PS and the four VSAM files
- DTPIP-BR-017: transaction amount = 50.00; validation result = passed → The category balance and the account balance each go up by 50.00, and the transaction appears in the transaction master.
- DTPIP-BR-018: Card number = found in card cross-reference; Account = found, within limit, not expired → Category balance and account are updated and the transaction appears in the transaction master.
- DTPIP-BR-019: Daily transaction ID = 0000000000000123; Amount = 150.00; Origination timestamp = 2025-04-28-14.02.11.000000 → The posted transaction has ID 0000000000000123, amount 150.00 and origination timestamp 2025-04-28-14.02.11.000000, with all other descriptive and merchant fields copied as received.
- DTPIP-BR-021: transaction master write = fails, for example duplicate transaction ID → 'ERROR WRITING TO TRANSACTION FILE' is displayed and the job abends.
- DTPIP-BR-022: Transaction ID = already in the transaction master; File status = 22 → 'ERROR WRITING TO TRANSACTION FILE' and 'ABENDING PROGRAM' are displayed and the job abends with code 999.

## Decision tables

None.

## Design notes

- DTPIP-BR-016: A nightly scheduled posting job. It reads the day's transactions, looks up the card cross-reference by card number, and updates accounts, category balances and the transaction history while other work may still read them. Each transaction's balance updates and history record belong in one unit of work.
- DTPIP-BR-019: A straight field-for-field mapping from the incoming daily transaction to the posted transaction; only the processing timestamp is added.
- DTPIP-BR-020: Take the processing time from the server clock at the moment of posting. Store it as a timestamp, and render it as 'YYYY-MM-DD-HH.MM.SS.hh0000' (hundredths followed by '0000') wherever the legacy format must be kept.

## Open questions

- SME-047: During posting, failure reason 109 is set after the category balance has already been updated. Should the new system undo that balance update, reject the transaction, or both? (Business analyst, card operations) On DTPIP-BR-016, DTPIP-BR-017, DTPIP-BR-021, DTPIP-BR-019, DTPIP-BR-020, DTPIP-BR-022.
- SME-048: Posting updates category balances, accounts and transactions one after another, and a failure stops the run without undoing earlier updates. What must count as one unit of work, and how should a partly posted run be restarted? (Batch operations / architecture) On DTPIP-BR-016, DTPIP-BR-017, DTPIP-BR-021, DTPIP-BR-019, DTPIP-BR-020, DTPIP-BR-022.
- SME-049: The card-expiry check compares the account's expiration date with the first 10 characters of the transaction's timestamp. Is this meant as a calendar-date comparison, and what date format do both values use? (Data architecture) On DTPIP-BR-016, DTPIP-BR-017, DTPIP-BR-021, DTPIP-BR-019, DTPIP-BR-020, DTPIP-BR-022.
- DEF-074: Is this intended? If rewriting the account record fails, the run sets failure reason 109 'ACCOUNT RECORD NOT FOUND' after posting has started, but nothing checks it. The category balance stays updated, the transaction is still written to the master, and it is neither counted as a reject nor written to the rejects file. (Subject-matter expert) On DTPIP-BR-017, DTPIP-BR-021.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).
