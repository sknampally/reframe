# Requirements: Import the branch export into entity files by record type (MDLBM-C09)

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
