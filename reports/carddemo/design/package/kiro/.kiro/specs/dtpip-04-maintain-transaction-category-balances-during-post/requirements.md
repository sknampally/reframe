# Requirements: Maintain transaction category balances during posting (DTPIP-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Daily Transaction Processing and Interest Posting · runs as scheduled job · risk high

## Introduction

Each posted transaction's amount is added to a running balance kept per account, transaction type and transaction category; the balance is created the first time that combination is seen. Monthly interest is calculated from these balances, so they must never miss or double-count a posted amount, and the run stops if a balance cannot be read or saved.

**User story:** As a finance controller, I want each posted transaction's amount accumulated into the balance for its account, transaction type and category, so that interest can later be calculated per category.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C04-N-01**: The system shall keep, for each account, transaction type and transaction category, a balance that includes the signed amount of every posted transaction of that type and category. (restates DTPIP-REQ-F-017, DTPIP-REQ-F-019)
- **DTPIP-C04-N-02**: The system shall start a new category balance equal to the transaction amount the first time an account posts a transaction of that type and category, logging 'TCATBAL record not found for key : <key>.. Creating.'. (restates DTPIP-REQ-F-018)
- **DTPIP-C04-N-03**: The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated. (restates DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022)

## Requirements

### Requirement 1: DTPIP-REQ-F-017 (business rule)

**Business need (DTPIP-C04-N-01):** The system shall keep, for each account, transaction type and transaction category, a balance that includes the signed amount of every posted transaction of that type and category.

**As built today:** When a transaction passes validation and is posted, the system shall look up the transaction category balance record for the transaction's account (taken from the card cross-reference), transaction type and transaction category.

#### Acceptance criteria

1. When a transaction passes validation and is posted, the system shall look up the transaction category balance record for the transaction's account (taken from the card cross-reference), transaction type and transaction category. (rules DTPIP-BR-023)
2. GIVEN card's account (from cross-reference): 00000000001; transaction type: 01; transaction category: 0001 WHEN the nightly posting batch processes these inputs THEN The batch looks for the category balance record keyed account 00000000001, type '01', category 0001. (DTPIP-C04-AC-01; DTPIP-BR-023)

### Requirement 2: DTPIP-REQ-F-018 (business rule)

**Business need (DTPIP-C04-N-02):** The system shall start a new category balance equal to the transaction amount the first time an account posts a transaction of that type and category, logging 'TCATBAL record not found for key : <key>.. Creating.'.

**As built today:** When no category balance record exists for the transaction's account, type and category, the system shall create a new record whose balance equals the transaction amount and log 'TCATBAL record not found for key : <key>.. Creating.'.

#### Acceptance criteria

1. When no category balance record exists for the transaction's account, type and category, the system shall create a new record whose balance equals the transaction amount and log 'TCATBAL record not found for key : <key>.. Creating.'. (rules DTPIP-BR-024)
2. GIVEN account: 00000000001; transaction type: 02; transaction category: 0005; existing category balance record: none; transaction amount: 40.00 WHEN the nightly posting batch processes these inputs THEN A new category balance record for 00000000001 / '02' / 0005 is written with balance 40.00. (DTPIP-C04-AC-02; DTPIP-BR-024)

### Requirement 3: DTPIP-REQ-F-019 (business rule)

**Business need (DTPIP-C04-N-01):** The system shall keep, for each account, transaction type and transaction category, a balance that includes the signed amount of every posted transaction of that type and category.

**As built today:** When a category balance record already exists for the transaction's account, type and category, the system shall add the transaction amount (positive or negative) to that balance and rewrite the record.

#### Acceptance criteria

1. When a category balance record already exists for the transaction's account, type and category, the system shall add the transaction amount (positive or negative) to that balance and rewrite the record. (rules DTPIP-BR-025)
2. GIVEN account: 00000000001; transaction type: 01; transaction category: 0001; existing category balance: 500.00; transaction amount: 75.25 WHEN the nightly posting batch processes these inputs THEN The record is rewritten with balance 575.25. (DTPIP-C04-AC-03; DTPIP-BR-025)
3. GIVEN existing category balance: 500.00; transaction amount: -20.00 WHEN the nightly posting batch processes these inputs THEN The record is rewritten with balance 480.00. (DTPIP-C04-AC-04; DTPIP-BR-025)

### Requirement 4: DTPIP-REQ-F-020 (error handling)

**Business need (DTPIP-C04-N-03):** The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated.

**As built today:** If the category balance lookup ends with any file status other than found ('00') or not found ('23'), then the system shall display 'ERROR READING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999.

#### Acceptance criteria

1. If the category balance lookup ends with any file status other than found ('00') or not found ('23'), then the system shall display 'ERROR READING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999. (rules DTPIP-BR-026)
2. GIVEN category balance file status on lookup: '92' WHEN the nightly posting batch processes these inputs THEN 'ERROR READING TRANSACTION BALANCE FILE' is displayed and the job abends with code 999. (DTPIP-C04-AC-05; DTPIP-BR-026)
3. GIVEN category balance file status on lookup: '23' WHEN the nightly posting batch processes these inputs THEN No abend; a new category balance record is created. (DTPIP-C04-AC-06; DTPIP-BR-026)

### Requirement 5: DTPIP-REQ-F-021 (error handling)

**Business need (DTPIP-C04-N-03):** The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated.

**As built today:** If writing a new category balance record fails, then the system shall display 'ERROR WRITING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999.

#### Acceptance criteria

1. If writing a new category balance record fails, then the system shall display 'ERROR WRITING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999. (rules DTPIP-BR-027)
2. GIVEN existing category balance record: none; file status on write: '22' WHEN the nightly posting batch processes these inputs THEN 'ERROR WRITING TRANSACTION BALANCE FILE' is displayed and the job abends with code 999. (DTPIP-C04-AC-07; DTPIP-BR-027)

### Requirement 6: DTPIP-REQ-F-022 (error handling)

**Business need (DTPIP-C04-N-03):** The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated.

**As built today:** If rewriting an existing category balance record fails, then the system shall display 'ERROR REWRITING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999.

#### Acceptance criteria

1. If rewriting an existing category balance record fails, then the system shall display 'ERROR REWRITING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999. (rules DTPIP-BR-028)
2. GIVEN a valid transaction whose account, type and category already have a category balance record, and the rewrite of that record fails WHEN the posting run adds the transaction amount to the existing balance and rewrites the record THEN 'ERROR REWRITING TRANSACTION BALANCE FILE' is displayed with the file status and the job abends with code 999 (DTPIP-C04-AC-08; DTPIP-BR-028)
