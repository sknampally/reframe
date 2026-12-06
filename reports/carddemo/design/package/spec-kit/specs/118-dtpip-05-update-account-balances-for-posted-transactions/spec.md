# Feature specification: Update account balances for posted transactions

**Feature:** DTPIP-C05 · Daily Transaction Processing and Interest Posting · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (DTPIP-C05)

As a finance controller, I want each posted transaction to update the account's current balance and current-cycle credit or debit, so that the account reflects its activity for the cycle.

Each posted transaction updates its account: the signed amount goes into the current balance, and into the current cycle's credit (zero or positive) or debit (negative). The credit-limit check and the statement rely on these totals, so a posted amount must never be left out of them or put in the wrong cycle total.

**Acceptance scenarios:**

1. **Given** Current balance: 1000.00; Amount: 150.00, **when** the Account Balance Posting processes these inputs, **then** Current balance becomes 1150.00. (DTPIP-C05-AC-01)
2. **Given** Current balance: 1150.00; Amount: -200.00, **when** the Account Balance Posting processes these inputs, **then** Current balance becomes 950.00. (DTPIP-C05-AC-02)
3. **Given** Cycle credit: 300.00; Amount: 150.00, **when** the Account Balance Posting processes these inputs, **then** Cycle credit becomes 450.00; cycle debit unchanged. (DTPIP-C05-AC-03)
4. **Given** Cycle debit: 0.00; Amount: -200.00, **when** the Account Balance Posting processes these inputs, **then** Cycle debit becomes -200.00; cycle credit unchanged. (DTPIP-C05-AC-04)
5. **Given** Account: 00000000001; Amount: 150.00, **when** the Account Balance Posting processes these inputs, **then** Account 00000000001 is rewritten with the new current balance and cycle credit. (DTPIP-C05-AC-05)
6. **Given** Account rewrite result: record not found, **when** the Account Balance Posting processes these inputs, **then** Reason 109 'ACCOUNT RECORD NOT FOUND' is set internally; the transaction is still written to the transaction master and no reject record is written. (DTPIP-C05-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C05-N-01**: The system shall add the signed amount of every posted transaction to its account's current balance. (restates DTPIP-REQ-F-023)
- **DTPIP-C05-N-02**: The system shall add a posted amount of zero or more to the account's current cycle credit and a negative amount to its current cycle debit, so the cycle debit accumulates as a negative number. (restates DTPIP-REQ-F-024)
- **DTPIP-C05-N-03**: The system shall save the updated balances to the same account that was checked when the transaction was validated. (restates DTPIP-REQ-F-025)
- **DTPIP-C05-N-04**: The system shall still record a transaction as posted, and not count it as rejected, if its account cannot be found when its balances are saved (reason 109 'ACCOUNT RECORD NOT FOUND' is noted but not acted on). (restates DTPIP-REQ-F-026)

## Requirements

### Functional requirements

- **DTPIP-REQ-F-023** (business rule): The system shall add the signed amount of every posted transaction to its account's current balance. *As built today:* When a valid transaction is posted, the system shall add the transaction amount, with its sign, to the account's current balance. Rules: DTPIP-BR-029.
- **DTPIP-REQ-F-024** (business rule): The system shall add a posted amount of zero or more to the account's current cycle credit and a negative amount to its current cycle debit, so the cycle debit accumulates as a negative number. *As built today:* When the posted amount is zero or positive, the system shall add it to the current cycle credit, and otherwise add it to the current cycle debit, so the cycle debit accumulates as a negative number. Rules: DTPIP-BR-030.
- **DTPIP-REQ-F-025** (design note): The system shall save the updated balances to the same account that was checked when the transaction was validated. *As built today:* The system shall save the updated balances back to the account record read during validation. Rules: DTPIP-BR-031.
- **DTPIP-REQ-F-026** (historical artifact): The system shall still record a transaction as posted, and not count it as rejected, if its account cannot be found when its balances are saved (reason 109 'ACCOUNT RECORD NOT FOUND' is noted but not acted on). *As built today:* If saving the account finds no account record, then the system shall set failure reason 109 'ACCOUNT RECORD NOT FOUND' and still write the transaction as posted, without rejecting it or counting it as a reject. Rules: DTPIP-BR-032.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-029 | Update account balances for posted transaction | business rule | WHEN a valid transaction is posted, THE Account Balance Posting SHALL add the transaction amount, with its sign, to the account's current balance. | high | app/cbl/CBTRN02C.cbl:545-560, app/cbl/CBTRN02C.cbl:393-400, app/cbl/CBTRN02C.cbl:202-216, app/cbl/CBTRN02C.cbl:440-442 |
| DTPIP-BR-030 | Update account balances for posted transaction | business rule | WHEN the posted amount is zero or positive, THE Account Balance Posting SHALL add it to the current cycle credit; otherwise it SHALL add it to the current cycle debit, so the cycle debit accumulates as a negative number. | high | app/cbl/CBTRN02C.cbl:545-560, app/cbl/CBTRN02C.cbl:393-400, app/cbl/CBTRN02C.cbl:202-216, app/cbl/CBTRN02C.cbl:440-442 |
| DTPIP-BR-031 | Update account balances for posted transaction | design note | THE Account Balance Posting SHALL save the updated balances back to the account record (ACCOUNT-FILE) read during validation. | high | app/cbl/CBTRN02C.cbl:545-560, app/cbl/CBTRN02C.cbl:393-400, app/cbl/CBTRN02C.cbl:202-216, app/cbl/CBTRN02C.cbl:440-442 |
| DTPIP-BR-032 | Update account balances for posted transaction | historical artifact | WHEN saving the account finds no account record, THE Account Balance Posting SHALL set failure reason 109 'ACCOUNT RECORD NOT FOUND', but nothing acts on it: the transaction is still written as posted and is neither rejected nor counted as a reject. | high | app/cbl/CBTRN02C.cbl:545-560, app/cbl/CBTRN02C.cbl:393-400, app/cbl/CBTRN02C.cbl:202-216, app/cbl/CBTRN02C.cbl:440-442 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA01Y (file record)
- CVTRA05Y (file record)
- CVTRA06Y (file record)

### Needs clarification

- SME-047: During posting, failure reason 109 is set after the category balance has already been updated. Should the new system undo that balance update, reject the transaction, or both? (Business analyst, card operations) On DTPIP-BR-031, DTPIP-BR-032.
- SME-048: Posting updates category balances, accounts and transactions one after another, and a failure stops the run without undoing earlier updates. What must count as one unit of work, and how should a partly posted run be restarted? (Batch operations / architecture) On DTPIP-BR-031, DTPIP-BR-032.
- SME-049: The card-expiry check compares the account's expiration date with the first 10 characters of the transaction's timestamp. Is this meant as a calendar-date comparison, and what date format do both values use? (Data architecture) On DTPIP-BR-031, DTPIP-BR-032.
- DEF-003: Is this intended? A failed account rewrite sets failure reason 109 but nothing checks it after posting: the transaction is still written to the transaction master, its category balance has already been updated, and it is not written to the rejects file or counted as rejected. (Subject-matter expert) On DTPIP-BR-030, DTPIP-BR-031, DTPIP-BR-032.

### Decision table gaps

None.
