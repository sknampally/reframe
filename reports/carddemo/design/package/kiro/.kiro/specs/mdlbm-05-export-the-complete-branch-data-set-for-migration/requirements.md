# Requirements: Export the complete branch data set for migration (MDLBM-C05)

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
