# Feature specification: Maintain transaction category balances during posting

**Feature:** DTPIP-C04 · Daily Transaction Processing and Interest Posting · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (DTPIP-C04)

As a finance controller, I want each posted transaction's amount accumulated into the balance for its account, transaction type and category, so that interest can later be calculated per category.

Each posted transaction's amount is added to a running balance kept per account, transaction type and transaction category; the balance is created the first time that combination is seen. Monthly interest is calculated from these balances, so they must never miss or double-count a posted amount, and the run stops if a balance cannot be read or saved.

**Acceptance scenarios:**

1. **Given** card's account (from cross-reference): 00000000001; transaction type: 01; transaction category: 0001, **when** the nightly posting batch processes these inputs, **then** The batch looks for the category balance record keyed account 00000000001, type '01', category 0001. (DTPIP-C04-AC-01)
2. **Given** account: 00000000001; transaction type: 02; transaction category: 0005; existing category balance record: none; transaction amount: 40.00, **when** the nightly posting batch processes these inputs, **then** A new category balance record for 00000000001 / '02' / 0005 is written with balance 40.00. (DTPIP-C04-AC-02)
3. **Given** account: 00000000001; transaction type: 01; transaction category: 0001; existing category balance: 500.00; transaction amount: 75.25, **when** the nightly posting batch processes these inputs, **then** The record is rewritten with balance 575.25. (DTPIP-C04-AC-03)
4. **Given** existing category balance: 500.00; transaction amount: -20.00, **when** the nightly posting batch processes these inputs, **then** The record is rewritten with balance 480.00. (DTPIP-C04-AC-04)
5. **Given** category balance file status on lookup: '92', **when** the nightly posting batch processes these inputs, **then** 'ERROR READING TRANSACTION BALANCE FILE' is displayed and the job abends with code 999. (DTPIP-C04-AC-05)
6. **Given** category balance file status on lookup: '23', **when** the nightly posting batch processes these inputs, **then** No abend; a new category balance record is created. (DTPIP-C04-AC-06)
7. **Given** existing category balance record: none; file status on write: '22', **when** the nightly posting batch processes these inputs, **then** 'ERROR WRITING TRANSACTION BALANCE FILE' is displayed and the job abends with code 999. (DTPIP-C04-AC-07)
8. **Given** a valid transaction whose account, type and category already have a category balance record, and the rewrite of that record fails, **when** the posting run adds the transaction amount to the existing balance and rewrites the record, **then** 'ERROR REWRITING TRANSACTION BALANCE FILE' is displayed with the file status and the job abends with code 999 (DTPIP-C04-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C04-N-01**: The system shall keep, for each account, transaction type and transaction category, a balance that includes the signed amount of every posted transaction of that type and category. (restates DTPIP-REQ-F-017, DTPIP-REQ-F-019)
- **DTPIP-C04-N-02**: The system shall start a new category balance equal to the transaction amount the first time an account posts a transaction of that type and category, logging 'TCATBAL record not found for key : <key>.. Creating.'. (restates DTPIP-REQ-F-018)
- **DTPIP-C04-N-03**: The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated. (restates DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022)

## Requirements

### Functional requirements

- **DTPIP-REQ-F-017** (business rule): The system shall keep, for each account, transaction type and transaction category, a balance that includes the signed amount of every posted transaction of that type and category. *As built today:* When a transaction passes validation and is posted, the system shall look up the transaction category balance record for the transaction's account (taken from the card cross-reference), transaction type and transaction category. Rules: DTPIP-BR-023.
- **DTPIP-REQ-F-018** (business rule): The system shall start a new category balance equal to the transaction amount the first time an account posts a transaction of that type and category, logging 'TCATBAL record not found for key : <key>.. Creating.'. *As built today:* When no category balance record exists for the transaction's account, type and category, the system shall create a new record whose balance equals the transaction amount and log 'TCATBAL record not found for key : <key>.. Creating.'. Rules: DTPIP-BR-024.
- **DTPIP-REQ-F-019** (business rule): The system shall keep, for each account, transaction type and transaction category, a balance that includes the signed amount of every posted transaction of that type and category. *As built today:* When a category balance record already exists for the transaction's account, type and category, the system shall add the transaction amount (positive or negative) to that balance and rewrite the record. Rules: DTPIP-BR-025.
- **DTPIP-REQ-F-020** (error handling): The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated. *As built today:* If the category balance lookup ends with any file status other than found ('00') or not found ('23'), then the system shall display 'ERROR READING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999. Rules: DTPIP-BR-026.
- **DTPIP-REQ-F-021** (error handling): The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated. *As built today:* If writing a new category balance record fails, then the system shall display 'ERROR WRITING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999. Rules: DTPIP-BR-027.
- **DTPIP-REQ-F-022** (error handling): The system shall stop the run (abend code 999) rather than post with an unreliable category balance, showing 'ERROR READING TRANSACTION BALANCE FILE', 'ERROR WRITING TRANSACTION BALANCE FILE' or 'ERROR REWRITING TRANSACTION BALANCE FILE' with the cause when a balance cannot be read, created or updated. *As built today:* If rewriting an existing category balance record fails, then the system shall display 'ERROR REWRITING TRANSACTION BALANCE FILE' with the file status and abend the job with code 999. Rules: DTPIP-BR-028.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-023 | Locate category balance for posting | business rule | WHEN a transaction passes validation and is posted, THE nightly posting batch SHALL look up the transaction category balance record for the transaction's account (taken from the card cross-reference), transaction type and transaction category. | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |
| DTPIP-BR-024 | Create or update category balance | business rule | WHEN no category balance record exists for the transaction's account, type and category, THE nightly posting batch SHALL create a new record whose balance equals the transaction amount, and log 'TCATBAL record not found for key : <key>.. Creating.' | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |
| DTPIP-BR-025 | Create or update category balance | business rule | WHEN a category balance record already exists for the transaction's account, type and category, THE nightly posting batch SHALL add the transaction amount (positive or negative) to that balance and rewrite the record. | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |
| DTPIP-BR-026 | Locate category balance for posting | error handling | WHEN the category balance lookup ends with any file status other than found ('00') or not found ('23'), THE nightly posting batch SHALL display 'ERROR READING TRANSACTION BALANCE FILE' with the file status and abend the job (abend code 999). | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |
| DTPIP-BR-027 | Create new category balance record | error handling | WHEN writing a new category balance record fails, THE nightly posting batch SHALL display 'ERROR WRITING TRANSACTION BALANCE FILE' with the file status and abend the job (abend code 999). | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |
| DTPIP-BR-028 | Accumulate amount into existing category balance | error handling | WHEN rewriting an existing category balance record fails, THE nightly posting batch SHALL display 'ERROR REWRITING TRANSACTION BALANCE FILE' with the file status and abend the job (abend code 999). | high | app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:467-501, app/cbl/CBTRN02C.cbl:503-524, app/cbl/CBTRN02C.cbl:526-542 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA01Y (file record)
- CVTRA05Y (file record)
- CVTRA06Y (file record)

### Needs clarification

- SME-047: During posting, failure reason 109 is set after the category balance has already been updated. Should the new system undo that balance update, reject the transaction, or both? (Business analyst, card operations) On DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028.
- SME-048: Posting updates category balances, accounts and transactions one after another, and a failure stops the run without undoing earlier updates. What must count as one unit of work, and how should a partly posted run be restarted? (Batch operations / architecture) On DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028.
- SME-049: The card-expiry check compares the account's expiration date with the first 10 characters of the transaction's timestamp. Is this meant as a calendar-date comparison, and what date format do both values use? (Data architecture) On DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028.

### Decision table gaps

None.
