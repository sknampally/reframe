# Import the branch export into entity files by record type (MDLBM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk high

## Introduction

Splits a branch migration export back into customer, account, card cross-reference, transaction and card data for the receiving branch. Each record is routed by its record type, and unknown types go to an error report. Migration operators run it after an export. It must never change an exported value or silently drop a record.

**User story:** As a branch migration operator, I want each export record routed by its record type into the matching customer, account, cross-reference, transaction or card file, so that the receiving branch gets its data split back into its entity stores.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C09-N-01**: The system shall split a branch migration export into separate customer, account, card cross-reference, transaction and card data sets for the receiving branch, plus an error report. (restates MDLBM-REQ-F-026)
- **MDLBM-C09-N-02**: The import shall process every export record in export sequence order, counting each record read, and route it by record type: 'C' customer, 'A' account, 'X' card cross-reference, 'T' transaction, 'D' card. (restates MDLBM-REQ-F-027)
- **MDLBM-C09-N-03**: Each imported customer shall carry exactly the exported customer ID, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government ID, date of birth, EFT account, primary card-holder indicator and FICO score, with all other customer fields left empty. (restates MDLBM-REQ-F-028)
- **MDLBM-C09-N-04**: Each imported account shall carry exactly the exported account ID, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group ID, with all other account fields left empty. (restates MDLBM-REQ-F-029)
- **MDLBM-C09-N-05**: Each imported card cross-reference shall link the exported card number to its exported customer ID and account ID, unchanged. (restates MDLBM-REQ-F-030)
- **MDLBM-C09-N-06**: Each imported transaction shall carry exactly the exported transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number, and original and processed timestamps. (restates MDLBM-REQ-F-031)
- **MDLBM-C09-N-07**: Each imported card shall carry exactly the exported card number, account ID, CVV code, embossed name, expiry date and active status. (restates MDLBM-REQ-F-032)
- **MDLBM-C09-N-08**: The import shall count, for each record type, every record written successfully. (restates MDLBM-REQ-F-033)
- **MDLBM-C09-N-09**: The import shall accept every value as exported, with no business check such as balance against credit limit or a valid status code. (restates MDLBM-REQ-F-034)
- **MDLBM-C09-N-10**: A record whose type is not 'C', 'A', 'X', 'T' or 'D' shall be written to the error report with the current timestamp, the record type, its sequence number and 'Unknown record type encountered', and counted both as an unknown record type and as an error written. (restates MDLBM-REQ-F-035)

## Requirements

### Requirement 1: MDLBM-REQ-F-026 (design note)

**Business need (MDLBM-C09-N-01):** The system shall split a branch migration export into separate customer, account, card cross-reference, transaction and card data sets for the receiving branch, plus an error report.

**As built today:** The system shall read AWS.M2.CARDDEMO.EXPORT.DATA and create new catalogued files AWS.M2.CARDDEMO.CUSTDATA.IMPORT (500-byte records), AWS.M2.CARDDEMO.ACCTDATA.IMPORT (300), AWS.M2.CARDDEMO.CARDXREF.IMPORT (50), AWS.M2.CARDDEMO.TRANSACT.IMPORT (350) and AWS.M2.CARDDEMO.IMPORT.ERRORS (132).

#### Acceptance criteria

1. The system shall read AWS.M2.CARDDEMO.EXPORT.DATA and create new catalogued files AWS.M2.CARDDEMO.CUSTDATA.IMPORT (500-byte records), AWS.M2.CARDDEMO.ACCTDATA.IMPORT (300), AWS.M2.CARDDEMO.CARDXREF.IMPORT (50), AWS.M2.CARDDEMO.TRANSACT.IMPORT (350) and AWS.M2.CARDDEMO.IMPORT.ERRORS (132). (rules MDLBM-BR-029)
2. GIVEN Step result: ends normally WHEN the import job processes these inputs THEN All five new files are catalogued. (MDLBM-C09-AC-01; MDLBM-BR-029)
3. GIVEN Step result: abends WHEN the import job processes these inputs THEN The five new files are deleted. (MDLBM-C09-AC-02; MDLBM-BR-029)

### Requirement 2: MDLBM-REQ-F-027 (business rule)

**Business need (MDLBM-C09-N-02):** The import shall process every export record in export sequence order, counting each record read, and route it by record type: 'C' customer, 'A' account, 'X' card cross-reference, 'T' transaction, 'D' card.

**As built today:** The system shall read the export file in ascending export sequence number order and, for each record until end of file (status '10'), add 1 to the records-read count and route the record by its record type: 'C' customer, 'A' account, 'X' card cross-reference, 'T' transaction, 'D' card.

#### Acceptance criteria

1. The system shall read the export file in ascending export sequence number order and, for each record until end of file (status '10'), add 1 to the records-read count and route the record by its record type: 'C' customer, 'A' account, 'X' card cross-reference, 'T' transaction, 'D' card. (rules MDLBM-BR-030, MDLBM-BR-031, MDLBM-BR-032)
2. GIVEN export records: 100 WHEN the Branch Migration Import processes these inputs THEN All 100 records are processed by type and Total Records Read is 100. (MDLBM-C09-AC-03; MDLBM-BR-030)
3. GIVEN export records: 0 WHEN the Branch Migration Import processes these inputs THEN The first read reaches end of file, so no record is processed and Total Records Read is 0. (MDLBM-C09-AC-04; MDLBM-BR-030)
4. GIVEN Record type: 'A' WHEN the import processes these inputs THEN Record goes to account processing and is written to the account import file. (MDLBM-C09-AC-05; MDLBM-BR-031)
5. GIVEN Record type: 'D' WHEN the import processes these inputs THEN Record goes to card processing and is written to the card output file. (MDLBM-C09-AC-06; MDLBM-BR-031)
6. GIVEN record type: 'C'; customer file status: '00' WHEN the Branch Migration Import processes these inputs THEN The customer record is written and counted. (MDLBM-C09-AC-07; MDLBM-BR-032)

### Requirement 3: MDLBM-REQ-F-028 (business rule)

**Business need (MDLBM-C09-N-03):** Each imported customer shall carry exactly the exported customer ID, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government ID, date of birth, EFT account, primary card-holder indicator and FICO score, with all other customer fields left empty.

**As built today:** When an export record of type 'C' is read, the system shall write a customer record to the customer import file with the exported customer ID, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government ID, date of birth, EFT account, primary card-holder indicator and FICO score copied unchanged and all other fields cleared.

#### Acceptance criteria

1. When an export record of type 'C' is read, the system shall write a customer record to the customer import file with the exported customer ID, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government ID, date of birth, EFT account, primary card-holder indicator and FICO score copied unchanged and all other fields cleared. (rules MDLBM-BR-033, MDLBM-BR-034, MDLBM-BR-032)
2. GIVEN record type: 'C'; customer file status: '00' WHEN the Branch Migration Import processes these inputs THEN The customer record is written and counted. (MDLBM-C09-AC-07; MDLBM-BR-032)
3. GIVEN record type: 'C'; customer ID: 000000123; FICO score: 720 WHEN the Branch Migration Import processes these inputs THEN A customer record for customer 000000123 with FICO score 720 is written to the customer import file. (MDLBM-C09-AC-08; MDLBM-BR-033)
4. GIVEN Record type: 'C'; Customer ID: 000000001 WHEN the import processes these inputs THEN Customer 000000001 written to the customer import file; customers imported count +1. (MDLBM-C09-AC-09; MDLBM-BR-034)

### Requirement 4: MDLBM-REQ-F-029 (design note)

**Business need (MDLBM-C09-N-04):** Each imported account shall carry exactly the exported account ID, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group ID, with all other account fields left empty.

**As built today:** When an export record of type 'A' is read, the system shall write an account record to the account import file with the exported account ID, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group ID copied unchanged and all other fields cleared.

#### Acceptance criteria

1. When an export record of type 'A' is read, the system shall write an account record to the account import file with the exported account ID, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group ID copied unchanged and all other fields cleared. (rules MDLBM-BR-035, MDLBM-BR-036)
2. GIVEN record type: 'A'; account ID: 00000000011; credit limit: 5,000.00 WHEN the Branch Migration Import processes these inputs THEN An account record for 00000000011 with credit limit 5,000.00 is written to the account import file. (MDLBM-C09-AC-10; MDLBM-BR-035)
3. GIVEN Record type: 'A'; Account ID: 00000000001; Credit limit: 5000.00 WHEN the import processes these inputs THEN Account written with credit limit 5000.00; accounts imported count +1. (MDLBM-C09-AC-11; MDLBM-BR-036)

### Requirement 5: MDLBM-REQ-F-030 (design note)

**Business need (MDLBM-C09-N-05):** Each imported card cross-reference shall link the exported card number to its exported customer ID and account ID, unchanged.

**As built today:** When an export record of type 'X' is read, the system shall write a card cross-reference record to the cross-reference import file linking the exported card number to its customer ID and account ID, copied unchanged.

#### Acceptance criteria

1. When an export record of type 'X' is read, the system shall write a card cross-reference record to the cross-reference import file linking the exported card number to its customer ID and account ID, copied unchanged. (rules MDLBM-BR-037, MDLBM-BR-038)
2. GIVEN record type: 'X'; card number: 4111111111111111; account ID: 00000000011 WHEN the Branch Migration Import processes these inputs THEN A cross-reference record linking card 4111111111111111 to account 00000000011 is written to the cross-reference import file. (MDLBM-C09-AC-12; MDLBM-BR-037)
3. GIVEN Record type: 'X'; Card number: 4111111111111111; Customer ID: 000000001; Account ID: 00000000001 WHEN the import processes these inputs THEN Cross-reference written linking the card to customer 000000001 and account 00000000001; xrefs imported count +1. (MDLBM-C09-AC-13; MDLBM-BR-038)

### Requirement 6: MDLBM-REQ-F-031 (design note)

**Business need (MDLBM-C09-N-06):** Each imported transaction shall carry exactly the exported transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number, and original and processed timestamps.

**As built today:** When an export record of type 'T' is read, the system shall write a transaction record to the transaction import file with the exported transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number, and original and processed timestamps copied unchanged.

#### Acceptance criteria

1. When an export record of type 'T' is read, the system shall write a transaction record to the transaction import file with the exported transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number, and original and processed timestamps copied unchanged. (rules MDLBM-BR-039, MDLBM-BR-040)
2. GIVEN record type: 'T'; transaction ID: 0000000000000042; amount: -25.50 WHEN the Branch Migration Import processes these inputs THEN A transaction record 0000000000000042 with amount -25.50 is written to the transaction import file. (MDLBM-C09-AC-14; MDLBM-BR-039)
3. GIVEN Record type: 'T'; Amount: 125.50 WHEN the import processes these inputs THEN Transaction written with amount 125.50; transactions imported count +1. (MDLBM-C09-AC-15; MDLBM-BR-040)

### Requirement 7: MDLBM-REQ-F-032 (design note)

**Business need (MDLBM-C09-N-07):** Each imported card shall carry exactly the exported card number, account ID, CVV code, embossed name, expiry date and active status.

**As built today:** When an export record of type 'D' is read, the system shall write a card record to the card output file (CARDOUT) with the exported card number, account ID, CVV code, embossed name, expiry date and active status copied unchanged.

#### Acceptance criteria

1. When an export record of type 'D' is read, the system shall write a card record to the card output file (CARDOUT) with the exported card number, account ID, CVV code, embossed name, expiry date and active status copied unchanged. (rules MDLBM-BR-041, MDLBM-BR-042)
2. GIVEN record type: 'D'; card number: 4111111111111111; active status: 'Y' WHEN the Branch Migration Import processes these inputs THEN A card record for 4111111111111111 with status 'Y' is written to the card import file. (MDLBM-C09-AC-16; MDLBM-BR-041)
3. GIVEN Record type: 'D'; Card number: 4111111111111111; Active status: 'Y' WHEN the import processes these inputs THEN Card written to the card output file with status 'Y'; cards imported count +1. (MDLBM-C09-AC-17; MDLBM-BR-042)

### Requirement 8: MDLBM-REQ-F-033 (side effect)

**Business need (MDLBM-C09-N-08):** The import shall count, for each record type, every record written successfully.

**As built today:** When a record of a known type is written successfully, the system shall add 1 to that type's imported count.

#### Acceptance criteria

1. When a record of a known type is written successfully, the system shall add 1 to that type's imported count. (rules MDLBM-BR-043, MDLBM-BR-034, MDLBM-BR-036, MDLBM-BR-038, MDLBM-BR-040, MDLBM-BR-042)
2. GIVEN Record type: 'C'; Customer ID: 000000001 WHEN the import processes these inputs THEN Customer 000000001 written to the customer import file; customers imported count +1. (MDLBM-C09-AC-09; MDLBM-BR-034)
3. GIVEN Record type: 'A'; Account ID: 00000000001; Credit limit: 5000.00 WHEN the import processes these inputs THEN Account written with credit limit 5000.00; accounts imported count +1. (MDLBM-C09-AC-11; MDLBM-BR-036)
4. GIVEN Record type: 'X'; Card number: 4111111111111111; Customer ID: 000000001; Account ID: 00000000001 WHEN the import processes these inputs THEN Cross-reference written linking the card to customer 000000001 and account 00000000001; xrefs imported count +1. (MDLBM-C09-AC-13; MDLBM-BR-038)
5. GIVEN Record type: 'T'; Amount: 125.50 WHEN the import processes these inputs THEN Transaction written with amount 125.50; transactions imported count +1. (MDLBM-C09-AC-15; MDLBM-BR-040)
6. GIVEN Record type: 'D'; Card number: 4111111111111111; Active status: 'Y' WHEN the import processes these inputs THEN Card written to the card output file with status 'Y'; cards imported count +1. (MDLBM-C09-AC-17; MDLBM-BR-042)
7. GIVEN record type: 'T'; transactions imported so far: 49 WHEN the Branch Migration Import processes these inputs THEN Transactions imported becomes 50. (MDLBM-C09-AC-18; MDLBM-BR-043)

### Requirement 9: MDLBM-REQ-F-034 (business rule)

**Business need (MDLBM-C09-N-09):** The import shall accept every value as exported, with no business check such as balance against credit limit or a valid status code.

**As built today:** The system shall accept every customer, account, cross-reference, transaction and card value as exported, with no business check such as balance against credit limit or a valid status code.

#### Acceptance criteria

1. The system shall accept every customer, account, cross-reference, transaction and card value as exported, with no business check such as balance against credit limit or a valid status code. (rules MDLBM-BR-044)
2. GIVEN current balance: 1,250.00; credit limit: 1,000.00; active status: 'X' WHEN the Branch Migration Import processes these inputs THEN The account record is written with exactly these values; nothing is rejected. (MDLBM-C09-AC-19; MDLBM-BR-044)

### Requirement 10: MDLBM-REQ-F-035 (business rule)

**Business need (MDLBM-C09-N-10):** A record whose type is not 'C', 'A', 'X', 'T' or 'D' shall be written to the error report with the current timestamp, the record type, its sequence number and 'Unknown record type encountered', and counted both as an unknown record type and as an error written.

**As built today:** If an export record's type is not 'C', 'A', 'X', 'T' or 'D', then the system shall write an error line with the current timestamp, the record type, the sequence number and the message 'Unknown record type encountered' to the error report file, and count it as an unknown record type and an error written.

#### Acceptance criteria

1. If an export record's type is not 'C', 'A', 'X', 'T' or 'D', then the system shall write an error line with the current timestamp, the record type, the sequence number and the message 'Unknown record type encountered' to the error report file, and count it as an unknown record type and an error written. (rules MDLBM-BR-045, MDLBM-BR-046)
2. GIVEN export record type: 'A' WHEN the Export Record Router processes these inputs THEN The record is imported as an account record; no error line is written. (MDLBM-C09-AC-20; MDLBM-BR-045)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBIMPORT. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVACT02Y.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of CBIMPORT. Source: `app/cpy/CVCUS01Y.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVEXPORT.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVTRA05Y.cpy`.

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
| MDLBM-BR-029 | Split export data into normalized import files | design note | THE import job SHALL read AWS.M2.CARDDEMO.EXPORT.DATA and create new catalogued files AWS.M2.CARDDEMO.CUSTDATA.IMPORT (500-byte records), AWS.M2.CARDDEMO.ACCTDATA.IMPORT (300), AWS.M2.CARDDEMO.CARDXREF.IMPORT (50), AWS.M2.CARDDEMO.TRANSACT.IMPORT (350) and AWS.M2.CARDDEMO.IMPORT.ERRORS (132), each deleted if the step fails. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |
| MDLBM-BR-030 | Process every export record until end | design note | THE Branch Migration Import SHALL read the export file in sequence order and, for each record until end of file (status '10'), add 1 to the records-read count and process the record by its type. | medium | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:259-267 |
| MDLBM-BR-031 | Route export record by record type | business rule | THE import SHALL read the branch migration export file in ascending export sequence number order and route each record by its record type: 'C' customer, 'A' account, 'X' card cross-reference, 'T' transaction, 'D' card, adding 1 to the total records read for each. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |
| MDLBM-BR-032 | Route customer export records | business rule | WHEN an export record has record type 'C', THE Branch Migration Import SHALL process it as a customer record, and SHALL end the run abnormally if the customer import file does not return status '00' on the write. | medium | app/cbl/CBIMPORT.cbl:270-274, app/cbl/CBIMPORT.cbl:312-318 |
| MDLBM-BR-033 | Build and write customer record | design note | WHEN an export record of type 'C' is read, THE Branch Migration Import SHALL write a customer record with the exported customer ID, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government ID, date of birth, EFT account, primary card-holder indicator and FICO score copied unchanged, all other fields cleared. | high | app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:352-369, app/cbl/CBIMPORT.cbl:372-399 |
| MDLBM-BR-034 | Route export record by record type | design note | WHEN a record of type 'C' is read, THE import SHALL write a customer record with the customer ID, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government ID, date of birth, EFT account ID, primary card holder indicator and FICO score to the customer import file, and count it. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |
| MDLBM-BR-035 | Write imported account record | design note | WHEN an export record of type 'A' is read, THE Branch Migration Import SHALL write an account record with the exported account ID, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group ID copied unchanged, all other fields cleared. | high | app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:352-369, app/cbl/CBIMPORT.cbl:372-399 |
| MDLBM-BR-036 | Route export record by record type | design note | WHEN a record of type 'A' is read, THE import SHALL write an account record with the account ID, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current cycle credit and debit, ZIP and group ID to the account import file, and count it. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |
| MDLBM-BR-037 | Imported entity fields are copied unchanged, with no business validation | design note | WHEN an export record of type 'X' is read, THE Branch Migration Import SHALL write a card cross-reference record with the exported card number, customer ID and account ID copied unchanged. | high | app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:352-369, app/cbl/CBIMPORT.cbl:372-399 |
| MDLBM-BR-038 | Write card cross-reference record | design note | WHEN a record of type 'X' is read, THE import SHALL write a card cross-reference record linking the card number to its customer ID and account ID to the cross-reference import file, and count it. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |
| MDLBM-BR-039 | Write transaction record from export data | design note | WHEN an export record of type 'T' is read, THE Branch Migration Import SHALL write a transaction record with the exported transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number, and original and processed timestamps copied unchanged. | high | app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:352-369, app/cbl/CBIMPORT.cbl:372-399 |
| MDLBM-BR-040 | Route export record by record type | design note | WHEN a record of type 'T' is read, THE import SHALL write a transaction record with the transaction ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number, and origin and processed timestamps to the transaction import file, and count it. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |
| MDLBM-BR-041 | Imported entity fields are copied unchanged, with no business validation | design note | WHEN an export record of type 'D' is read, THE Branch Migration Import SHALL write a card record with the exported card number, account ID, CVV code, embossed name, expiry date and active status copied unchanged. | high | app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:352-369, app/cbl/CBIMPORT.cbl:372-399 |
| MDLBM-BR-042 | Import card record to card file | design note | WHEN a record of type 'D' is read, THE import SHALL write a card record with the card number, account ID, verification code (CVV), embossed name, expiry date and active status to the card output file (CARDOUT), and count it. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |
| MDLBM-BR-043 | Imported entity fields are copied unchanged, with no business validation | side effect | WHEN a record of a known type is written successfully, THE Branch Migration Import SHALL add 1 to that type's imported count. | high | app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:352-369, app/cbl/CBIMPORT.cbl:372-399 |
| MDLBM-BR-044 | Imported entity fields are copied unchanged, with no business validation | business rule | THE Branch Migration Import SHALL accept every customer, account, cross-reference, transaction and card value as exported, with no business check such as balance against credit limit or a valid status code. | high | app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:352-369, app/cbl/CBIMPORT.cbl:372-399 |
| MDLBM-BR-045 | Report unknown export record type | business rule | IF an export record's type is not 'C', 'A', 'X', 'T' or 'D', THEN THE Export Record Router SHALL write an error line with the current timestamp, the record type, the sequence number and the message 'Unknown record type encountered' to the error report file (`ERROR-OUTPUT`) | medium | app/cbl/CBIMPORT.cbl:283-285,425,429-432,434,437,439, app/jcl/CBIMPORT.jcl:283-285,425,429-432,434,437,439, app/cbl/CBIMPORT.cbl:425-446 |
| MDLBM-BR-046 | Route each migration export record to its target entity file by record-type code | business rule | WHEN a record has any other record type, THE import SHALL write an error record with the current timestamp, the record type, the sequence number and 'Unknown record type encountered' to the error file, and count it as an unknown record type and an error written. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |

### Worked examples

- MDLBM-BR-029: Step result = ends normally → All five new files are catalogued.
- MDLBM-BR-029: Step result = abends → The five new files are deleted.
- MDLBM-BR-030: export records = 100 → All 100 records are processed by type and Total Records Read is 100.
- MDLBM-BR-030: export records = 0 → The first read reaches end of file, so no record is processed and Total Records Read is 0.
- MDLBM-BR-031: Record type = 'A' → Record goes to account processing and is written to the account import file.
- MDLBM-BR-031: Record type = 'D' → Record goes to card processing and is written to the card output file.
- MDLBM-BR-032: record type = 'C'; customer file status = '00' → The customer record is written and counted.
- MDLBM-BR-033: record type = 'C'; customer ID = 000000123; FICO score = 720 → A customer record for customer 000000123 with FICO score 720 is written to the customer import file.
- MDLBM-BR-034: Record type = 'C'; Customer ID = 000000001 → Customer 000000001 written to the customer import file; customers imported count +1.
- MDLBM-BR-035: record type = 'A'; account ID = 00000000011; credit limit = 5,000.00 → An account record for 00000000011 with credit limit 5,000.00 is written to the account import file.
- MDLBM-BR-036: Record type = 'A'; Account ID = 00000000001; Credit limit = 5000.00 → Account written with credit limit 5000.00; accounts imported count +1.
- MDLBM-BR-037: record type = 'X'; card number = 4111111111111111; account ID = 00000000011 → A cross-reference record linking card 4111111111111111 to account 00000000011 is written to the cross-reference import file.
- MDLBM-BR-038: Record type = 'X'; Card number = 4111111111111111; Customer ID = 000000001; Account ID = 00000000001 → Cross-reference written linking the card to customer 000000001 and account 00000000001; xrefs imported count +1.
- MDLBM-BR-039: record type = 'T'; transaction ID = 0000000000000042; amount = -25.50 → A transaction record 0000000000000042 with amount -25.50 is written to the transaction import file.
- MDLBM-BR-040: Record type = 'T'; Amount = 125.50 → Transaction written with amount 125.50; transactions imported count +1.
- MDLBM-BR-041: record type = 'D'; card number = 4111111111111111; active status = 'Y' → A card record for 4111111111111111 with status 'Y' is written to the card import file.
- MDLBM-BR-042: Record type = 'D'; Card number = 4111111111111111; Active status = 'Y' → Card written to the card output file with status 'Y'; cards imported count +1.
- MDLBM-BR-043: record type = 'T'; transactions imported so far = 49 → Transactions imported becomes 50.
- MDLBM-BR-044: current balance = 1,250.00; credit limit = 1,000.00; active status = 'X' → The account record is written with exactly these values; nothing is rejected.
- MDLBM-BR-045: export record type = 'A' → The record is imported as an account record; no error line is written.

## Decision tables

#### Import routing by record type and write status

| Record type | Write status | Import behaviour | Rule |
|---|---|---|---|
| 'C' | '00' | Customer record written to customer import file; customer count +1 | MDLBM-BR-034 |
| 'C' | other than '00' | Display 'ERROR: Writing customer record, Status: '; abend the run |  |
| 'A' | '00' | Account record written to account import file; account count +1 | MDLBM-BR-036 |
| 'A' | other than '00' | Display 'ERROR: Writing account record, Status: '; abend the run |  |
| 'X' | '00' | Cross-reference record written to cross-reference import file; cross-reference count +1 | MDLBM-BR-038 |
| 'X' | other than '00' | Display 'ERROR: Writing xref record, Status: '; abend the run |  |
| 'T' | '00' | Transaction record written to transaction import file; transaction count +1 | MDLBM-BR-040 |
| 'T' | other than '00' | Display 'ERROR: Writing transaction record, Status: '; abend the run |  |
| 'D' | '00' | Card record written to card output file (CARDOUT); card count +1 | MDLBM-BR-042 |
| 'D' | other than '00' | Display 'ERROR: Writing card record, Status: '; abend the run |  |
| any other type | '00' | Error line 'Unknown record type encountered' written to error file; unknown type count and errors written +1 | MDLBM-BR-046 |
| any other type | other than '00' | **Gap:** No rule says what happens when writing the unknown-record-type error line to the error file fails. | |


## Design notes

- MDLBM-BR-029: A scheduled import job reads the export and creates fresh customer, account, cross-reference and transaction outputs plus an error report, as staging tables or files. The outputs are created per run and discarded if the run fails.
- MDLBM-BR-030: Stream the export in sequence-number order until it is exhausted, increment a records-read counter for each record, and dispatch on the record-type field.
- MDLBM-BR-033: A customer mapper copies the exported customer fields one-to-one into a new customer row and leaves every other column null or empty.
- MDLBM-BR-034: Type 'C' records go to the customer writer, and the customer counter is incremented after the write succeeds.
- MDLBM-BR-035: An account mapper copies the exported account fields one-to-one into a new account row and leaves every other column null or empty.
- MDLBM-BR-036: Type 'A' records go to the account writer, and the account counter is incremented after the write succeeds.
- MDLBM-BR-037: A cross-reference mapper copies card number, customer ID and account ID one-to-one.
- MDLBM-BR-038: Type 'X' records go to the cross-reference writer, and the cross-reference counter is incremented after the write succeeds.
- MDLBM-BR-039: A transaction mapper copies the exported transaction fields and both timestamps one-to-one, keeping amount precision.
- MDLBM-BR-040: Type 'T' records go to the transaction writer, and the transaction counter is incremented after the write succeeds.
- MDLBM-BR-041: A card mapper copies card number, account ID, CVV, embossed name, expiry date and active status one-to-one.
- MDLBM-BR-042: Type 'D' records go to the card output writer, and the card counter is incremented after the write succeeds.

## Open questions

- SME-029: The import writes card records to a card output file, but the job keeps only the customer, account, cross-reference and transaction files. Should the card file be kept, is it meant to be discarded, or is it missing from the job? Should the new import produce a permanent card import file? (Data migration team) On MDLBM-BR-045, MDLBM-BR-032, MDLBM-BR-030, MDLBM-BR-033, MDLBM-BR-035, MDLBM-BR-039, MDLBM-BR-038, MDLBM-BR-042, MDLBM-BR-029.
- SME-030: When an import run fails, should its error report be kept for investigation, or deleted along with the other import files? (Data migration team) On MDLBM-BR-045, MDLBM-BR-032, MDLBM-BR-030, MDLBM-BR-033, MDLBM-BR-035, MDLBM-BR-039, MDLBM-BR-038, MDLBM-BR-042, MDLBM-BR-029.
- DEF-032: Is this intended? The program opens a card output file (CARDOUT), but the only job that runs it defines no CARDOUT DD. Unless the run-time environment allocates the file dynamically, the open fails and the run abends before it reads any record. (Subject-matter expert) On MDLBM-BR-033, MDLBM-BR-035, MDLBM-BR-039, MDLBM-BR-044.
- DEF-084: Is this intended? Card records ('D') are written to CARDOUT, but the import job defines no CARDOUT DD, so with standard allocation the card file cannot be opened and the run abends at start-up; the program header and JCL also list only customer, account, cross-reference and transaction targets. (Subject-matter expert) On MDLBM-BR-038, MDLBM-BR-042, MDLBM-BR-046, MDLBM-BR-029.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (20 in all).
