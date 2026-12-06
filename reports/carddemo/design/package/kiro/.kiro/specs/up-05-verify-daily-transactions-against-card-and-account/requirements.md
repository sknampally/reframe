# Requirements: Verify daily transactions against card and account (UP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as service · risk medium

## Introduction

Checks every daily transaction before it is posted: its card must be known in the card cross-reference and the card's account must exist. It is for operations staff, who get a report of each transaction that cannot be verified. It must never let a transaction with an unknown card or account pass unreported, and must stop with a clear error if its inputs cannot be read.

**User story:** As an operations user, I want each daily transaction's card checked against the card cross-reference and its account checked against the account master, so that transactions with unknown cards or accounts are reported.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C05-N-01**: The system shall check every daily transaction, one at a time until all are processed, and show each transaction's details before checking it, marking the run with 'START OF EXECUTION OF PROGRAM CBTRN01C' and 'END OF EXECUTION OF PROGRAM CBTRN01C'. (restates UP-REQ-F-019, UP-REQ-F-021, UP-REQ-F-027)
- **UP-C05-N-02**: The system shall confirm that each daily transaction's card is known and find the account and customer it belongs to, reporting 'SUCCESSFUL READ OF XREF' with the card number, account ID and customer ID. (restates UP-REQ-F-022, UP-REQ-F-023)
- **UP-C05-N-03**: The system shall report a daily transaction whose card is unknown with 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card number> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', and go on to the next transaction. (restates UP-REQ-F-024)
- **UP-C05-N-04**: The system shall confirm that the account of each verified card exists, reporting 'SUCCESSFUL READ OF ACCOUNT FILE', or 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND' when it does not, and go on to the next transaction. (restates UP-REQ-F-025, UP-REQ-F-026)
- **UP-C05-N-05**: The system shall stop verification with a failure (code 999) before or during processing when any of its inputs cannot be opened, read or closed, reporting which one failed, the failing status and 'ABENDING PROGRAM'. (restates UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031)
- **UP-C05-N-06**: The system shall need only the daily transactions, the card cross-reference and the accounts for verification; customer, card and posted-transaction data are not used. (restates UP-REQ-F-020)

## Requirements

### Requirement 1: UP-REQ-F-019 (design note)

**Business need (UP-C05-N-01):** The system shall check every daily transaction, one at a time until all are processed, and show each transaction's details before checking it, marking the run with 'START OF EXECUTION OF PROGRAM CBTRN01C' and 'END OF EXECUTION OF PROGRAM CBTRN01C'.

**As built today:** The system shall display 'START OF EXECUTION OF PROGRAM CBTRN01C', open its six files, then read the daily transaction file one record at a time until end of file (file status '10').

#### Acceptance criteria

1. The system shall display 'START OF EXECUTION OF PROGRAM CBTRN01C', open its six files, then read the daily transaction file one record at a time until end of file (file status '10'). (rules UP-BR-021)
2. GIVEN Daily transaction file: 3 records WHEN the daily transaction verification batch processes these inputs THEN The three records are read and checked in order; the fourth read returns status '10' and reading stops (UP-C05-AC-01; UP-BR-021)

### Requirement 2: UP-REQ-F-020 (historical artifact)

**Business need (UP-C05-N-06):** The system shall need only the daily transactions, the card cross-reference and the accounts for verification; customer, card and posted-transaction data are not used.

**As built today:** The system shall open the customer, card and transaction files for input but never read or write them.

#### Acceptance criteria

1. The system shall open the customer, card and transaction files for input but never read or write them. (rules UP-BR-022)
2. GIVEN Daily transaction file: any records WHEN the daily transaction verification batch processes these inputs THEN The customer, card and transaction files are opened and closed, but no record is read from or written to them (UP-C05-AC-02; UP-BR-022)

### Requirement 3: UP-REQ-F-021 (formatting)

**Business need (UP-C05-N-01):** The system shall check every daily transaction, one at a time until all are processed, and show each transaction's details before checking it, marking the run with 'START OF EXECUTION OF PROGRAM CBTRN01C' and 'END OF EXECUTION OF PROGRAM CBTRN01C'.

**As built today:** When a daily transaction record has been read, the system shall display the full daily transaction record before checking it.

#### Acceptance criteria

1. When a daily transaction record has been read, the system shall display the full daily transaction record before checking it. (rules UP-BR-023)
2. GIVEN Daily transaction ID: 0000000000000123; Amount: 25.00 WHEN the daily transaction verification batch processes these inputs THEN The whole 350-character record, starting with 0000000000000123, is written to the job log (UP-C05-AC-03; UP-BR-023)

### Requirement 4: UP-REQ-F-022 (design note)

**Business need (UP-C05-N-02):** The system shall confirm that each daily transaction's card is known and find the account and customer it belongs to, reporting 'SUCCESSFUL READ OF XREF' with the card number, account ID and customer ID.

**As built today:** The system shall, for each daily transaction record it reads, look up the record's card number in the card cross-reference file to find the account the card belongs to.

#### Acceptance criteria

1. The system shall, for each daily transaction record it reads, look up the record's card number in the card cross-reference file to find the account the card belongs to. (rules UP-BR-024)
2. GIVEN Daily transaction ID: 0000000000000123; Card number: 4111111111111111; Cross-reference entry for 4111111111111111: account 00000012345 WHEN the daily transaction verification batch processes these inputs THEN The card is found and the batch goes on to check account 00000012345 (UP-C05-AC-04; UP-BR-024)

### Requirement 5: UP-REQ-F-023 (formatting)

**Business need (UP-C05-N-02):** The system shall confirm that each daily transaction's card is known and find the account and customer it belongs to, reporting 'SUCCESSFUL READ OF XREF' with the card number, account ID and customer ID.

**As built today:** When a daily transaction's card number is found in the card cross-reference, the system shall display 'SUCCESSFUL READ OF XREF' and then the card number, account ID and customer ID from the cross-reference, labelled 'CARD NUMBER: ', 'ACCOUNT ID : ' and 'CUSTOMER ID: '.

#### Acceptance criteria

1. When a daily transaction's card number is found in the card cross-reference, the system shall display 'SUCCESSFUL READ OF XREF' and then the card number, account ID and customer ID from the cross-reference, labelled 'CARD NUMBER: ', 'ACCOUNT ID : ' and 'CUSTOMER ID: '. (rules UP-BR-025)
2. GIVEN a daily transaction for card 4000000000000001, and a cross-reference entry linking that card to account 00000000011 and customer 000000001 WHEN the transaction is verified THEN 'SUCCESSFUL READ OF XREF' is shown, followed by 'CARD NUMBER: 4000000000000001', 'ACCOUNT ID : 00000000011' and 'CUSTOMER ID: 000000001' (UP-C05-AC-08; UP-BR-025)

### Requirement 6: UP-REQ-F-024 (business rule)

**Business need (UP-C05-N-03):** The system shall report a daily transaction whose card is unknown with 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card number> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', and go on to the next transaction.

**As built today:** If a daily transaction's card number has no entry in the card cross-reference file, then the system shall display 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card number> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', skip the account check and continue with the next record.

#### Acceptance criteria

1. If a daily transaction's card number has no entry in the card cross-reference file, then the system shall display 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card number> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', skip the account check and continue with the next record. (rules UP-BR-026)
2. GIVEN a daily transaction with ID 0000000000000001 for card 4000000000009999, which has no cross-reference entry, followed by another daily transaction WHEN the transactions are verified THEN 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER 4000000000009999 COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-0000000000000001' are shown, no account check is made for it, and the next transaction is verified (UP-C05-AC-09; UP-BR-026)

### Requirement 7: UP-REQ-F-025 (design note)

**Business need (UP-C05-N-04):** The system shall confirm that the account of each verified card exists, reporting 'SUCCESSFUL READ OF ACCOUNT FILE', or 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND' when it does not, and go on to the next transaction.

**As built today:** When a daily transaction's card is found in the card cross-reference, the system shall look up the account number from the cross-reference in the account master file and display 'SUCCESSFUL READ OF ACCOUNT FILE' when the account exists.

#### Acceptance criteria

1. When a daily transaction's card is found in the card cross-reference, the system shall look up the account number from the cross-reference in the account master file and display 'SUCCESSFUL READ OF ACCOUNT FILE' when the account exists. (rules UP-BR-027)
2. GIVEN Card number: 4111111111111111; Cross-reference account: 00000012345; Account master record 00000012345: exists WHEN the daily transaction verification batch processes these inputs THEN 'SUCCESSFUL READ OF ACCOUNT FILE' is displayed and the next record is read (UP-C05-AC-05; UP-BR-027)

### Requirement 8: UP-REQ-F-026 (business rule)

**Business need (UP-C05-N-04):** The system shall confirm that the account of each verified card exists, reporting 'SUCCESSFUL READ OF ACCOUNT FILE', or 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND' when it does not, and go on to the next transaction.

**As built today:** If the account linked to a verified card is not in the account master file, then the system shall display 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND', and continue with the next record.

#### Acceptance criteria

1. If the account linked to a verified card is not in the account master file, then the system shall display 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <11-digit account number> NOT FOUND', and continue with the next record. (rules UP-BR-028)
2. GIVEN a daily transaction whose card is in the cross-reference, linked to account 00000000099, which is not on the account master, followed by another daily transaction WHEN the transactions are verified THEN 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT 00000000099 NOT FOUND' are shown and the next transaction is verified (UP-C05-AC-10; UP-BR-028)

### Requirement 9: UP-REQ-F-027 (design note)

**Business need (UP-C05-N-01):** The system shall check every daily transaction, one at a time until all are processed, and show each transaction's details before checking it, marking the run with 'START OF EXECUTION OF PROGRAM CBTRN01C' and 'END OF EXECUTION OF PROGRAM CBTRN01C'.

**As built today:** When the end of the daily transaction file is reached, the system shall check the last record's card and account once more, so the last record's lookup messages appear twice, then close all six files, display 'END OF EXECUTION OF PROGRAM CBTRN01C' and end normally.

#### Acceptance criteria

1. When the end of the daily transaction file is reached, the system shall check the last record's card and account once more, so the last record's lookup messages appear twice, then close all six files, display 'END OF EXECUTION OF PROGRAM CBTRN01C' and end normally. (rules UP-BR-029, UP-BR-030)
2. GIVEN Daily transaction file read status: '10' WHEN the daily transaction verification batch processes these inputs THEN All files are closed, 'END OF EXECUTION OF PROGRAM CBTRN01C' is displayed and the job step ends normally (UP-C05-AC-06; UP-BR-029)

### Requirement 10: UP-REQ-F-028 (error handling)

**Business need (UP-C05-N-05):** The system shall stop verification with a failure (code 999) before or during processing when any of its inputs cannot be opened, read or closed, reporting which one failed, the failing status and 'ABENDING PROGRAM'.

**As built today:** If any of the daily transaction, customer, cross-reference, card, account or transaction files fails to open (status not '00'), then the system shall display that file's 'ERROR OPENING ...' message, the file status and 'ABENDING PROGRAM', then abend with code 999 before processing any transaction.

#### Acceptance criteria

1. If any of the daily transaction, customer, cross-reference, card, account or transaction files fails to open (status not '00'), then the system shall display that file's 'ERROR OPENING ...' message, the file status and 'ABENDING PROGRAM', then abend with code 999 before processing any transaction. (rules UP-BR-031)
2. GIVEN Cross-reference file open status: '93' WHEN the daily transaction verification batch processes these inputs THEN 'ERROR OPENING CROSS REF FILE' is displayed with the status and the job abends with code 999 (UP-C05-AC-07; UP-BR-031)

### Requirement 11: UP-REQ-F-029 (error handling)

**Business need (UP-C05-N-05):** The system shall stop verification with a failure (code 999) before or during processing when any of its inputs cannot be opened, read or closed, reporting which one failed, the failing status and 'ABENDING PROGRAM'.

**As built today:** If reading the daily transaction file returns a status other than '00' or '10', then the system shall display 'ERROR READING DAILY TRANSACTION FILE', the file status as 'FILE STATUS IS: NNNN' followed by the status, and 'ABENDING PROGRAM', then abend with code 999.

#### Acceptance criteria

1. If reading the daily transaction file returns a status other than '00' or '10', then the system shall display 'ERROR READING DAILY TRANSACTION FILE', the file status as 'FILE STATUS IS: NNNN' followed by the status, and 'ABENDING PROGRAM', then abend with code 999. (rules UP-BR-032)
2. GIVEN reading the daily transactions returns status '30' WHEN verification runs THEN 'ERROR READING DAILY TRANSACTION FILE', 'FILE STATUS IS: NNNN0030' and 'ABENDING PROGRAM' are shown and the run ends abnormally with code 999 (UP-C05-AC-11; UP-BR-032)

### Requirement 12: UP-REQ-F-030 (error handling)

**Business need (UP-C05-N-05):** The system shall stop verification with a failure (code 999) before or during processing when any of its inputs cannot be opened, read or closed, reporting which one failed, the failing status and 'ABENDING PROGRAM'.

**As built today:** If any of the six files fails to close at end of run (status not '00'), then the system shall display an 'ERROR CLOSING ...' message, the file status and 'ABENDING PROGRAM', then abend with code 999.

#### Acceptance criteria

1. If any of the six files fails to close at end of run (status not '00'), then the system shall display an 'ERROR CLOSING ...' message, the file status and 'ABENDING PROGRAM', then abend with code 999. (rules UP-BR-033)
2. GIVEN all daily transactions are verified and closing the account file returns a status other than '00' WHEN verification ends THEN 'ERROR CLOSING ACCOUNT FILE', the file status and 'ABENDING PROGRAM' are shown and the run ends abnormally with code 999 (UP-C05-AC-12; UP-BR-033)

### Requirement 13: UP-REQ-F-031 (error handling)

**Business need (UP-C05-N-05):** The system shall stop verification with a failure (code 999) before or during processing when any of its inputs cannot be opened, read or closed, reporting which one failed, the failing status and 'ABENDING PROGRAM'.

**As built today:** When a failing file status is shown after 'FILE STATUS IS: NNNN', the system shall show the first status character and the numeric value of the second character as three digits if the status is not numeric or starts with '9', and otherwise the two-digit status padded with zeros.

#### Acceptance criteria

1. When a failing file status is shown after 'FILE STATUS IS: NNNN', the system shall show the first status character and the numeric value of the second character as three digits if the status is not numeric or starts with '9', and otherwise the two-digit status padded with zeros. (rules UP-BR-034)
2. GIVEN an input fails with the numeric status '35' WHEN the failing status is shown THEN the line reads 'FILE STATUS IS: NNNN0035' (UP-C05-AC-13; UP-BR-034)
3. GIVEN an input fails with a status whose first character is '9' WHEN the failing status is shown THEN the line reads 'FILE STATUS IS: NNNN' followed by '9' and the numeric value of the status's second character as three digits (UP-C05-AC-14; UP-BR-034)
