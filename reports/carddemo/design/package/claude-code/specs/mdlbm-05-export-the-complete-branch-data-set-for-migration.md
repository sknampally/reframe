# Export the complete branch data set for migration (MDLBM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk high

## Introduction

Produces a branch migration export of every customer, account, card cross-reference, transaction and card on file. Records come in a fixed order, and each is stamped with the run timestamp, a continuous sequence number, branch '0001' and region 'NORTH'. Migration operators use it to hand a branch's data to the receiving side. It must never skip or filter a record or alter any value it carries.

**User story:** As a branch migration operator, I want every customer, account, cross-reference, transaction and card exported in a fixed order into one stamped and numbered export file, so that the receiving branch gets a complete, traceable copy of the data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C05-N-01**: The system shall produce for a branch migration one export holding every customer, account, card cross-reference, transaction and card on file, with no record selected out or skipped by status or any other value. (restates MDLBM-REQ-F-011)
- **MDLBM-C05-N-02**: Each export run shall replace any previous export with a fresh one and report its progress to the run log. (restates MDLBM-REQ-F-008)
- **MDLBM-C05-N-03**: The export shall hold customers first, then accounts, card cross-references, transactions and cards, each in ascending order of its own identifier: customer ID, account ID, card number, transaction ID and card number. (restates MDLBM-REQ-F-009, MDLBM-REQ-F-012)
- **MDLBM-C05-N-04**: Every export record shall carry its record type, the one run timestamp taken at the start of the run in the form 'YYYY-MM-DD HH:MM:SS.00', its sequence number, branch '0001' and region 'NORTH'. (restates MDLBM-REQ-F-010, MDLBM-REQ-F-013)
- **MDLBM-C05-N-05**: Export records shall be numbered by one sequence that starts at 1 and continues across all record types without restarting. (restates MDLBM-REQ-F-014)
- **MDLBM-C05-N-06**: Each customer shall be exported as a type 'C' record with customer ID, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government ID, date of birth, EFT account, primary cardholder indicator and FICO score. (restates MDLBM-REQ-F-015)
- **MDLBM-C05-N-07**: Each account shall be exported as a type 'A' record with account ID, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group ID. (restates MDLBM-REQ-F-016)
- **MDLBM-C05-N-08**: Each card cross-reference shall be exported as a type 'X' record with the card number, customer ID and account ID it links. (restates MDLBM-REQ-F-017)
- **MDLBM-C05-N-09**: Each transaction shall be exported as a type 'T' record with transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number, and origination and processing timestamps. (restates MDLBM-REQ-F-018)
- **MDLBM-C05-N-10**: Each card shall be exported as a type 'D' record with card number, account ID, CVV code, embossed name, expiry date and active status. (restates MDLBM-REQ-F-019)
- **MDLBM-C05-N-11**: The export shall carry each account's and card's active status exactly as held, unchanged. (restates MDLBM-REQ-F-020)

## Requirements

### Requirement 1: MDLBM-REQ-F-008 (design note)

**Business need (MDLBM-C05-N-02):** Each export run shall replace any previous export with a fresh one and report its progress to the run log.

**As built today:** The system shall first delete and redefine the export file (AWS.M2.CARDDEMO.EXPORT.DATA) as an empty 500-byte indexed file, then run the export reading the customer, account, card cross-reference, transaction and card masters and writing the export file, all shared, with messages to the job output.

#### Acceptance criteria

1. The system shall first delete and redefine the export file (AWS.M2.CARDDEMO.EXPORT.DATA) as an empty 500-byte indexed file, then run the export reading the customer, account, card cross-reference, transaction and card masters and writing the export file, all shared, with messages to the job output. (rules MDLBM-BR-008)
2. GIVEN Export file from last run: exists with 500 records WHEN the Card Data Export job processes these inputs THEN Step 1 deletes it and defines a new empty file before the export program runs. (MDLBM-C05-AC-01; MDLBM-BR-008)
3. GIVEN Job step: STEP02 WHEN the Card Data Export job processes these inputs THEN CBEXPORT reads CUSTFILE, ACCTFILE, XREFFILE, TRANSACT and CARDFILE and writes EXPFILE; its messages go to SYSOUT. (MDLBM-C05-AC-02; MDLBM-BR-008)

### Requirement 2: MDLBM-REQ-F-009 (business rule)

**Business need (MDLBM-C05-N-03):** The export shall hold customers first, then accounts, card cross-references, transactions and cards, each in ascending order of its own identifier: customer ID, account ID, card number, transaction ID and card number.

**As built today:** The system shall take the run date and time once, open all files, export customers, accounts, card cross-references, transactions and cards in that order, and finally close the files and report the counts.

#### Acceptance criteria

1. The system shall take the run date and time once, open all files, export customers, accounts, card cross-references, transactions and cards in that order, and finally close the files and report the counts. (rules MDLBM-BR-009)
2. GIVEN Customers on file: 50; Accounts on file: 50 WHEN the Branch Migration Export processes these inputs THEN All 50 customer records are written before the first account record. (MDLBM-C05-AC-03; MDLBM-BR-009)

### Requirement 3: MDLBM-REQ-F-010 (design note)

**Business need (MDLBM-C05-N-04):** Every export record shall carry its record type, the one run timestamp taken at the start of the run in the form 'YYYY-MM-DD HH:MM:SS.00', its sequence number, branch '0001' and region 'NORTH'.

**As built today:** The system shall build a single run timestamp in the form YYYY-MM-DD HH:MM:SS followed by '.00' from the current date and time, for use on all export records.

#### Acceptance criteria

1. The system shall build a single run timestamp in the form YYYY-MM-DD HH:MM:SS followed by '.00' from the current date and time, for use on all export records. (rules MDLBM-BR-010)
2. GIVEN an export run starts on 2026-12-06 at 14:30:05 and the export writes records over the following minutes WHEN the export records are inspected THEN every record carries the run timestamp '2026-12-06 14:30:05.00', including those written after the clock has moved on (MDLBM-C05-AC-15; MDLBM-BR-010)

### Requirement 4: MDLBM-REQ-F-011 (business rule)

**Business need (MDLBM-C05-N-01):** The system shall produce for a branch migration one export holding every customer, account, card cross-reference, transaction and card on file, with no record selected out or skipped by status or any other value.

**As built today:** The system shall write one export record for every customer, account, card cross-reference, transaction and card record on file, without selecting or skipping any record by status or any other value.

#### Acceptance criteria

1. The system shall write one export record for every customer, account, card cross-reference, transaction and card record on file, without selecting or skipping any record by status or any other value. (rules MDLBM-BR-011)
2. GIVEN Account active status: 'N'; Card active status: 'N' WHEN the branch migration export processes these inputs THEN The account is written as an export record of type 'A' and the card as an export record of type 'D'; neither is skipped. (MDLBM-C05-AC-04; MDLBM-BR-011)
3. GIVEN Accounts on file: 3 (two 'Y', one 'N') WHEN the branch migration export processes these inputs THEN 3 type 'A' records are exported and the run reports 'CBEXPORT: Accounts Exported: ' with a count of 3. (MDLBM-C05-AC-05; MDLBM-BR-011)

### Requirement 5: MDLBM-REQ-F-012 (design note)

**Business need (MDLBM-C05-N-03):** The export shall hold customers first, then accounts, card cross-references, transactions and cards, each in ascending order of its own identifier: customer ID, account ID, card number, transaction ID and card number.

**As built today:** The system shall read each source file in ascending key order: customers by customer ID, accounts by account ID, cross-references by card number, transactions by transaction ID and cards by card number.

#### Acceptance criteria

1. The system shall read each source file in ascending key order: customers by customer ID, accounts by account ID, cross-references by card number, transactions by transaction ID and cards by card number. (rules MDLBM-BR-012)
2. GIVEN Account IDs on file: 00000000020, 00000000011 WHEN the Branch Migration Export processes these inputs THEN Account 00000000011 is exported before account 00000000020. (MDLBM-C05-AC-06; MDLBM-BR-012)

### Requirement 6: MDLBM-REQ-F-013 (business rule)

**Business need (MDLBM-C05-N-04):** Every export record shall carry its record type, the one run timestamp taken at the start of the run in the form 'YYYY-MM-DD HH:MM:SS.00', its sequence number, branch '0001' and region 'NORTH'.

**As built today:** The system shall start every 500-byte export record with a record type code, the run timestamp (the same 'YYYY-MM-DD HH:MM:SS.00' value for every record in the run), the next sequence number, branch '0001' and region 'NORTH'.

#### Acceptance criteria

1. The system shall start every 500-byte export record with a record type code, the run timestamp (the same 'YYYY-MM-DD HH:MM:SS.00' value for every record in the run), the next sequence number, branch '0001' and region 'NORTH'. (rules MDLBM-BR-013)
2. GIVEN Record: any account, card or transaction record in the same run WHEN the Branch Migration Export processes these inputs THEN It carries the same timestamp, branch '0001' and region 'NORTH', whatever the customer's actual location. (MDLBM-C05-AC-07; MDLBM-BR-013)

### Requirement 7: MDLBM-REQ-F-014 (business rule)

**Business need (MDLBM-C05-N-05):** Export records shall be numbered by one sequence that starts at 1 and continues across all record types without restarting.

**As built today:** The system shall number export records with one sequence counter that starts at 1 and continues across all record types without restarting.

#### Acceptance criteria

1. The system shall number export records with one sequence counter that starts at 1 and continues across all record types without restarting. (rules MDLBM-BR-014)
2. GIVEN Customers: 50; Accounts: 50; Cross-references: 50; Transactions: 300; Cards: 50 WHEN the Branch Migration Export processes these inputs THEN Customers get numbers 1-50, accounts 51-100, cross-references 101-150, transactions 151-450 and cards 451-500. (MDLBM-C05-AC-08; MDLBM-BR-014)

### Requirement 8: MDLBM-REQ-F-015 (design note)

**Business need (MDLBM-C05-N-06):** Each customer shall be exported as a type 'C' record with customer ID, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government ID, date of birth, EFT account, primary cardholder indicator and FICO score.

**As built today:** While customer records remain in the customer master, the system shall write one export record of type 'C' per customer with customer ID, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government ID, date of birth, EFT account, primary cardholder indicator and FICO score.

#### Acceptance criteria

1. While customer records remain in the customer master, the system shall write one export record of type 'C' per customer with customer ID, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government ID, date of birth, EFT account, primary cardholder indicator and FICO score. (rules MDLBM-BR-015)
2. GIVEN Customer ID: 000000123; FICO score: 720 WHEN the Branch Migration Export processes these inputs THEN One export record of type 'C' is written with customer 000000123 and FICO 720. (MDLBM-C05-AC-09; MDLBM-BR-015)

### Requirement 9: MDLBM-REQ-F-016 (design note)

**Business need (MDLBM-C05-N-07):** Each account shall be exported as a type 'A' record with account ID, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group ID.

**As built today:** While account records remain in the account master, the system shall write one export record of type 'A' per account with account ID, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group ID.

#### Acceptance criteria

1. While account records remain in the account master, the system shall write one export record of type 'A' per account with account ID, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group ID. (rules MDLBM-BR-016)
2. GIVEN Account ID: 00000000011; Current balance: 1,250.75 WHEN the Branch Migration Export processes these inputs THEN One export record of type 'A' is written with account 00000000011 and balance 1,250.75. (MDLBM-C05-AC-10; MDLBM-BR-016)

### Requirement 10: MDLBM-REQ-F-017 (design note)

**Business need (MDLBM-C05-N-08):** Each card cross-reference shall be exported as a type 'X' record with the card number, customer ID and account ID it links.

**As built today:** While cross-reference records remain in the card cross-reference file, the system shall write one export record of type 'X' per cross-reference with the card number, customer ID and account ID it links.

#### Acceptance criteria

1. While cross-reference records remain in the card cross-reference file, the system shall write one export record of type 'X' per cross-reference with the card number, customer ID and account ID it links. (rules MDLBM-BR-017)
2. GIVEN Card number: 4111111111111111; Customer ID: 000000123; Account ID: 00000000011 WHEN the Branch Migration Export processes these inputs THEN One export record of type 'X' links card 4111111111111111 to customer 000000123 and account 00000000011. (MDLBM-C05-AC-11; MDLBM-BR-017)

### Requirement 11: MDLBM-REQ-F-018 (design note)

**Business need (MDLBM-C05-N-09):** Each transaction shall be exported as a type 'T' record with transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number, and origination and processing timestamps.

**As built today:** While transaction records remain in the transaction master, the system shall write one export record of type 'T' per transaction with transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number, and origination and processing timestamps.

#### Acceptance criteria

1. While transaction records remain in the transaction master, the system shall write one export record of type 'T' per transaction with transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number, and origination and processing timestamps. (rules MDLBM-BR-018)
2. GIVEN the transaction data holds one transaction, with its transaction ID, type, category, source, description, amount 125.50, merchant ID, merchant name, city and ZIP, card number 4111111111111111, and origination and processing timestamps WHEN the export runs THEN the export holds exactly one record of type 'T' for that transaction, carrying the same transaction ID, type, category, source, description, amount 125.50, merchant ID, name, city, ZIP, card number and both timestamps (MDLBM-C05-AC-16; MDLBM-BR-018)

### Requirement 12: MDLBM-REQ-F-019 (design note)

**Business need (MDLBM-C05-N-10):** Each card shall be exported as a type 'D' record with card number, account ID, CVV code, embossed name, expiry date and active status.

**As built today:** While card records remain in the card master, the system shall write one export record of type 'D' per card with card number, account ID, CVV code, embossed name, expiry date and active status.

#### Acceptance criteria

1. While card records remain in the card master, the system shall write one export record of type 'D' per card with card number, account ID, CVV code, embossed name, expiry date and active status. (rules MDLBM-BR-019)
2. GIVEN Card number: 4111111111111111; CVV: 123; Active status: Y WHEN the Branch Migration Export processes these inputs THEN One export record of type 'D' is written carrying CVV 123 and status 'Y'. (MDLBM-C05-AC-12; MDLBM-BR-019)

### Requirement 13: MDLBM-REQ-F-020 (design note)

**Business need (MDLBM-C05-N-11):** The export shall carry each account's and card's active status exactly as held, unchanged.

**As built today:** When an account or card is exported, the system shall copy its active status (ACCT-ACTIVE-STATUS, CARD-ACTIVE-STATUS) into the export record unchanged.

#### Acceptance criteria

1. When an account or card is exported, the system shall copy its active status (ACCT-ACTIVE-STATUS, CARD-ACTIVE-STATUS) into the export record unchanged. (rules MDLBM-BR-020)
2. GIVEN Account active status: 'N' WHEN the branch migration export processes these inputs THEN The type 'A' export record carries account active status 'N'. (MDLBM-C05-AC-13; MDLBM-BR-020)
3. GIVEN Card active status: 'Y' WHEN the branch migration export processes these inputs THEN The type 'D' export record carries card active status 'Y'. (MDLBM-C05-AC-14; MDLBM-BR-020)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBEXPORT. Source: `app/cpy/CVACT01Y.cpy`.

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

#### CVACT02Y

File record of CBEXPORT. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(59) | text, 59 characters | string | VARCHAR(59) |  |

#### CVACT03Y

File record of CBEXPORT. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of CBEXPORT. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |

#### CVEXPORT

File record of CBEXPORT. Source: `app/cpy/CVEXPORT.cpy`.

Record `EXPORT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| EXPORT-REC-TYPE |  | X(1) | text, 1 character | string | VARCHAR(1) |  |
| EXPORT-TIMESTAMP |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| EXPORT-TIMESTAMP-R |  |  | group |  |  | redefines EXPORT-TIMESTAMP |
| EXPORT-DATE | EXPORT-TIMESTAMP-R | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXPORT-DATE-TIME-SEP | EXPORT-TIMESTAMP-R | X(1) | text, 1 character | string | VARCHAR(1) |  |
| EXPORT-TIME | EXPORT-TIMESTAMP-R | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| EXPORT-SEQUENCE-NUM |  | 9(9) COMP | unsigned integer, 9 digits (binary) | int | INTEGER |  |
| EXPORT-BRANCH-ID |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| EXPORT-REGION-CODE |  | X(5) | text, 5 characters | string | VARCHAR(5) |  |
| EXPORT-RECORD-DATA |  | X(460) | text, 460 characters | string | VARCHAR(460) |  |
| EXPORT-CUSTOMER-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-CUST-ID | EXPORT-CUSTOMER-DATA | 9(09) COMP | unsigned integer, 9 digits (binary) | int | INTEGER |  |
| EXP-CUST-FIRST-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| EXP-CUST-MIDDLE-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| EXP-CUST-LAST-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| EXP-CUST-ADDR-LINES | EXPORT-CUSTOMER-DATA |  | group |  |  | occurs 3 |
| EXP-CUST-ADDR-LINE | EXPORT-CUSTOMER-DATA/EXP-CUST-ADDR-LINES | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-CUST-ADDR-STATE-CD | EXPORT-CUSTOMER-DATA | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| EXP-CUST-ADDR-COUNTRY-CD | EXPORT-CUSTOMER-DATA | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| EXP-CUST-ADDR-ZIP | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CUST-PHONE-NUMS | EXPORT-CUSTOMER-DATA |  | group |  |  | occurs 2 |
| EXP-CUST-PHONE-NUM | EXPORT-CUSTOMER-DATA/EXP-CUST-PHONE-NUMS | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| EXP-CUST-SSN | EXPORT-CUSTOMER-DATA | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| EXP-CUST-GOVT-ISSUED-ID | EXPORT-CUSTOMER-DATA | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| EXP-CUST-DOB-YYYY-MM-DD | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CUST-EFT-ACCOUNT-ID | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CUST-PRI-CARD-HOLDER-IND | EXPORT-CUSTOMER-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| EXP-CUST-FICO-CREDIT-SCORE | EXPORT-CUSTOMER-DATA | 9(03) COMP-3 | unsigned integer, 3 digits (packed decimal) | int | INTEGER |  |
| FILLER | EXPORT-CUSTOMER-DATA | X(134) | text, 134 characters | string | VARCHAR(134) |  |
| EXPORT-ACCOUNT-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-ACCT-ID | EXPORT-ACCOUNT-DATA | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| EXP-ACCT-ACTIVE-STATUS | EXPORT-ACCOUNT-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| EXP-ACCT-CURR-BAL | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP-3 | signed decimal, 10 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-CREDIT-LIMIT | EXPORT-ACCOUNT-DATA | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-CASH-CREDIT-LIMIT | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP-3 | signed decimal, 10 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-OPEN-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-EXPIRAION-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-REISSUE-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-CURR-CYC-CREDIT | EXPORT-ACCOUNT-DATA | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-CURR-CYC-DEBIT | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP | signed decimal, 10 integer and 2 fraction digits (binary) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-ADDR-ZIP | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-GROUP-ID | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER | EXPORT-ACCOUNT-DATA | X(352) | text, 352 characters | string | VARCHAR(352) |  |
| EXPORT-TRANSACTION-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-TRAN-ID | EXPORT-TRANSACTION-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-TRAN-TYPE-CD | EXPORT-TRANSACTION-DATA | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| EXP-TRAN-CAT-CD | EXPORT-TRANSACTION-DATA | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| EXP-TRAN-SOURCE | EXPORT-TRANSACTION-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-TRAN-DESC | EXPORT-TRANSACTION-DATA | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| EXP-TRAN-AMT | EXPORT-TRANSACTION-DATA | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |
| EXP-TRAN-MERCHANT-ID | EXPORT-TRANSACTION-DATA | 9(09) COMP | unsigned integer, 9 digits (binary) | int | INTEGER |  |
| EXP-TRAN-MERCHANT-NAME | EXPORT-TRANSACTION-DATA | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-TRAN-MERCHANT-CITY | EXPORT-TRANSACTION-DATA | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-TRAN-MERCHANT-ZIP | EXPORT-TRANSACTION-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-TRAN-CARD-NUM | EXPORT-TRANSACTION-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-TRAN-ORIG-TS | EXPORT-TRANSACTION-DATA | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| EXP-TRAN-PROC-TS | EXPORT-TRANSACTION-DATA | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER | EXPORT-TRANSACTION-DATA | X(140) | text, 140 characters | string | VARCHAR(140) |  |
| EXPORT-CARD-XREF-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-XREF-CARD-NUM | EXPORT-CARD-XREF-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-XREF-CUST-ID | EXPORT-CARD-XREF-DATA | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| EXP-XREF-ACCT-ID | EXPORT-CARD-XREF-DATA | 9(11) COMP | unsigned integer, 11 digits (binary) | long | BIGINT |  |
| FILLER | EXPORT-CARD-XREF-DATA | X(427) | text, 427 characters | string | VARCHAR(427) |  |
| EXPORT-CARD-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-CARD-NUM | EXPORT-CARD-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-CARD-ACCT-ID | EXPORT-CARD-DATA | 9(11) COMP | unsigned integer, 11 digits (binary) | long | BIGINT |  |
| EXP-CARD-CVV-CD | EXPORT-CARD-DATA | 9(03) COMP | unsigned integer, 3 digits (binary) | int | INTEGER |  |
| EXP-CARD-EMBOSSED-NAME | EXPORT-CARD-DATA | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-CARD-EXPIRAION-DATE | EXPORT-CARD-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CARD-ACTIVE-STATUS | EXPORT-CARD-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | EXPORT-CARD-DATA | X(373) | text, 373 characters | string | VARCHAR(373) |  |

#### CVTRA05Y

File record of CBEXPORT. Source: `app/cpy/CVTRA05Y.cpy`.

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


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-008 | Run the card data export | design note | THE Card Data Export job SHALL first delete and redefine the export file (AWS.M2.CARDDEMO.EXPORT.DATA) as an empty 500-byte indexed file, then run the export program (CBEXPORT) reading the customer, account, card cross-reference, transaction and card masters and writing the export file, all shared (SHR), with messages to the job output. | medium | app/jcl/CBEXPORT.jcl:24-38, app/jcl/CBEXPORT.jcl:43-68, app/cbl/CBEXPORT.cbl:35-69 |
| MDLBM-BR-009 | Run the five-entity export in order | business rule | THE Branch Migration Export SHALL take the run date and time once, open all files, then export customers, accounts, card cross-references, transactions and cards in that order, and finally close the files and report the counts. | high | app/cbl/CBEXPORT.cbl:149-158, app/cbl/CBEXPORT.cbl:123, app/cbl/CBEXPORT.cbl:276-277, app/cbl/CBEXPORT.cbl:345-346 |
| MDLBM-BR-010 | Generate the export run timestamp | design note | THE Export Run Preparation SHALL build a single run timestamp in the form YYYY-MM-DD HH:MM:SS followed by '.00' from the current date and time, for use on all export records | medium | app/cbl/CBEXPORT.cbl:161,165-166,172,175-176,179-182,185-188,191-195, app/jcl/CBEXPORT.jcl:161,165-166,172,175-176,179-182,185-188,191-195, app/cbl/CBEXPORT.cbl:172-195 |
| MDLBM-BR-011 | Full unfiltered extract of all master and transaction data | business rule | THE branch migration export SHALL write one export record for every customer, account, card cross-reference, transaction and card record on file, in that order, without selecting or skipping any record by status or any other value. | medium | app/cbl/CBEXPORT.cbl:151-158, app/cbl/CBEXPORT.cbl:243-252, app/cbl/CBEXPORT.cbl:312-321, app/cbl/CBEXPORT.cbl:338-352 |
| MDLBM-BR-012 | Export ordering and continuous sequence numbering | design note | THE Branch Migration Export SHALL read each source file in ascending key order: customers by customer ID, accounts by account ID, cross-references by card number, transactions by transaction ID and cards by card number. | high | app/cbl/CBEXPORT.cbl:149-158, app/cbl/CBEXPORT.cbl:123, app/cbl/CBEXPORT.cbl:276-277, app/cbl/CBEXPORT.cbl:345-346 |
| MDLBM-BR-013 | Export each customer record | business rule | THE Branch Migration Export SHALL start every 500-byte export record with a record type code, the run timestamp (the same 'YYYY-MM-DD HH:MM:SS.00' value for every record in the run), the next sequence number, branch '0001' and region 'NORTH'. | high | app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373, app/cbl/CBEXPORT.cbl:376-428 |
| MDLBM-BR-014 | Export ordering and continuous sequence numbering | business rule | THE Branch Migration Export SHALL number export records with one sequence counter that starts at 1 and continues across all record types without restarting. | high | app/cbl/CBEXPORT.cbl:149-158, app/cbl/CBEXPORT.cbl:123, app/cbl/CBEXPORT.cbl:276-277, app/cbl/CBEXPORT.cbl:345-346 |
| MDLBM-BR-015 | Export each customer record | design note | WHILE customer records remain in the customer master, THE Branch Migration Export SHALL write one record of type 'C' per customer with customer ID, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government ID, date of birth, EFT account, primary cardholder indicator and FICO score. | high | app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373, app/cbl/CBEXPORT.cbl:376-428 |
| MDLBM-BR-016 | Export each account record | design note | WHILE account records remain in the account master, THE Branch Migration Export SHALL write one record of type 'A' per account with account ID, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group ID. | high | app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373, app/cbl/CBEXPORT.cbl:376-428 |
| MDLBM-BR-017 | Export each card cross-reference record | design note | WHILE cross-reference records remain in the card cross-reference file, THE Branch Migration Export SHALL write one record of type 'X' per cross-reference with the card number, customer ID and account ID it links. | high | app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373, app/cbl/CBEXPORT.cbl:376-428 |
| MDLBM-BR-018 | Export each transaction record | design note | WHILE transaction records remain in the transaction master, THE Branch Migration Export SHALL write one record of type 'T' per transaction with transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number, and origination and processing timestamps. | high | app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373, app/cbl/CBEXPORT.cbl:376-428 |
| MDLBM-BR-019 | Export each payment card record | design note | WHILE card records remain in the card master, THE Branch Migration Export SHALL write one record of type 'D' per card with card number, account ID, CVV code, embossed name, expiry date and active status. | high | app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373, app/cbl/CBEXPORT.cbl:376-428 |
| MDLBM-BR-020 | Full unfiltered extract of all master and transaction data | design note | WHEN an account or card is exported, THE branch migration export SHALL copy its active status (ACCT-ACTIVE-STATUS, CARD-ACTIVE-STATUS) into the export record unchanged. | medium | app/cbl/CBEXPORT.cbl:151-158, app/cbl/CBEXPORT.cbl:243-252, app/cbl/CBEXPORT.cbl:312-321, app/cbl/CBEXPORT.cbl:338-352 |

### Worked examples

- MDLBM-BR-008: Export file from last run = exists with 500 records → Step 1 deletes it and defines a new empty file before the export program runs.
- MDLBM-BR-008: Job step = STEP02 → CBEXPORT reads CUSTFILE, ACCTFILE, XREFFILE, TRANSACT and CARDFILE and writes EXPFILE; its messages go to SYSOUT.
- MDLBM-BR-009: Customers on file = 50; Accounts on file = 50 → All 50 customer records are written before the first account record.
- MDLBM-BR-011: Account active status = 'N'; Card active status = 'N' → The account is written as an export record of type 'A' and the card as an export record of type 'D'; neither is skipped.
- MDLBM-BR-011: Accounts on file = 3 (two 'Y', one 'N') → 3 type 'A' records are exported and the run reports 'CBEXPORT: Accounts Exported: ' with a count of 3.
- MDLBM-BR-012: Account IDs on file = 00000000020, 00000000011 → Account 00000000011 is exported before account 00000000020.
- MDLBM-BR-013: Record = any account, card or transaction record in the same run → It carries the same timestamp, branch '0001' and region 'NORTH', whatever the customer's actual location.
- MDLBM-BR-014: Customers = 50; Accounts = 50; Cross-references = 50; Transactions = 300; Cards = 50 → Customers get numbers 1-50, accounts 51-100, cross-references 101-150, transactions 151-450 and cards 451-500.
- MDLBM-BR-015: Customer ID = 000000123; FICO score = 720 → One export record of type 'C' is written with customer 000000123 and FICO 720.
- MDLBM-BR-016: Account ID = 00000000011; Current balance = 1,250.75 → One export record of type 'A' is written with account 00000000011 and balance 1,250.75.
- MDLBM-BR-017: Card number = 4111111111111111; Customer ID = 000000123; Account ID = 00000000011 → One export record of type 'X' links card 4111111111111111 to customer 000000123 and account 00000000011.
- MDLBM-BR-019: Card number = 4111111111111111; CVV = 123; Active status = Y → One export record of type 'D' is written carrying CVV 123 and status 'Y'.
- MDLBM-BR-020: Account active status = 'N' → The type 'A' export record carries account active status 'N'.
- MDLBM-BR-020: Card active status = 'Y' → The type 'D' export record carries card active status 'Y'.

## Decision tables

None.

## Design notes

- MDLBM-BR-008: A scheduled export job first clears or recreates its output, then reads the customer, account, cross-reference, transaction and card data without locking other users out. It writes one export file or object and logs its messages to the job log.
- MDLBM-BR-010: Take the current date and time once when the job starts, format it as 'YYYY-MM-DD HH:MM:SS.00', and pass that one value to every record writer.
- MDLBM-BR-012: Read each entity with an ORDER BY on its key: customer ID, account ID, card number (cross-reference), transaction ID, card number (card). Streaming or paged reads keep memory bounded.
- MDLBM-BR-015: Map each customer row to a type 'C' export record holding the listed customer fields, behind the common header (type, timestamp, sequence, branch, region).
- MDLBM-BR-016: Map each account row to a type 'A' export record holding the listed account fields, behind the common header.
- MDLBM-BR-017: Map each cross-reference row to a type 'X' export record holding card number, customer ID and account ID, behind the common header.
- MDLBM-BR-018: Map each transaction row to a type 'T' export record holding the listed transaction fields and both timestamps, behind the common header.
- MDLBM-BR-019: Map each card row to a type 'D' export record holding card number, account ID, CVV, embossed name, expiry date and active status, behind the common header.
- MDLBM-BR-020: Copy the account and card active status fields straight through, with no translation or defaulting.

## Open questions

- SME-023: Every export record carries branch '0001' and region 'NORTH'. Should these stay fixed, come from each customer or account, or be supplied as run parameters? (Data migration lead) On MDLBM-BR-010, MDLBM-BR-008, MDLBM-BR-009, MDLBM-BR-015, MDLBM-BR-016, MDLBM-BR-017, MDLBM-BR-018, MDLBM-BR-019.
- SME-024: Does the export's record sequence number start at 1 on every run? (Data migration team) On MDLBM-BR-010, MDLBM-BR-008, MDLBM-BR-009, MDLBM-BR-015, MDLBM-BR-016, MDLBM-BR-017, MDLBM-BR-018, MDLBM-BR-019.
- SME-025: The export carries customer SSNs and card CVV codes in clear text. Must these be exported, and if so, should they be masked or otherwise protected? (Security team) On MDLBM-BR-010, MDLBM-BR-008, MDLBM-BR-009, MDLBM-BR-015, MDLBM-BR-016, MDLBM-BR-017, MDLBM-BR-018, MDLBM-BR-019.
- SME-026: The export writes to an existing export file. Should each run replace its old contents or add to them? (Batch operations team) On MDLBM-BR-010, MDLBM-BR-008, MDLBM-BR-009, MDLBM-BR-015, MDLBM-BR-016, MDLBM-BR-017, MDLBM-BR-018, MDLBM-BR-019.
- SME-027: If the export stops abnormally on a read or write failure, what should happen to the partly written export file, and how should the export be restarted? (Batch operations team) On MDLBM-BR-010, MDLBM-BR-008, MDLBM-BR-009, MDLBM-BR-015, MDLBM-BR-016, MDLBM-BR-017, MDLBM-BR-018, MDLBM-BR-019.
- SME-028: Online users and other batch jobs may change the data while the export runs. Must the export give a consistent snapshot of all five entities at one point in time? (Architecture team) On MDLBM-BR-010, MDLBM-BR-008, MDLBM-BR-009, MDLBM-BR-015, MDLBM-BR-016, MDLBM-BR-017, MDLBM-BR-018, MDLBM-BR-019.
- DEF-009: Is this intended? The export file is defined with a key of 4 bytes at offset 28, but the sequence number sits at offset 27 (after the 1-byte type and 26-byte timestamp), so the file key is the low three bytes of the sequence number plus the first byte of the branch; keys repeat after 16,777,215 records and the write would then fail. (Subject-matter expert) On MDLBM-BR-009, MDLBM-BR-014.
- DEF-091: Confirm this is deliberate: The timestamp always ends in '.00': the hundredths of a second read from the clock are dropped, so every record shows whole seconds only. (Subject-matter expert) On MDLBM-BR-015, MDLBM-BR-016, MDLBM-BR-017, MDLBM-BR-018, MDLBM-BR-019.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (16 in all).
