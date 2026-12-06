# Requirements: Update account balances for posted transactions (DTPIP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Daily Transaction Processing and Interest Posting · runs as scheduled job · risk high

## Introduction

Each posted transaction updates its account: the signed amount goes into the current balance, and into the current cycle's credit (zero or positive) or debit (negative). The credit-limit check and the statement rely on these totals, so a posted amount must never be left out of them or put in the wrong cycle total.

**User story:** As a finance controller, I want each posted transaction to update the account's current balance and current-cycle credit or debit, so that the account reflects its activity for the cycle.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C05-N-01**: The system shall add the signed amount of every posted transaction to its account's current balance. (restates DTPIP-REQ-F-023)
- **DTPIP-C05-N-02**: The system shall add a posted amount of zero or more to the account's current cycle credit and a negative amount to its current cycle debit, so the cycle debit accumulates as a negative number. (restates DTPIP-REQ-F-024)
- **DTPIP-C05-N-03**: The system shall save the updated balances to the same account that was checked when the transaction was validated. (restates DTPIP-REQ-F-025)
- **DTPIP-C05-N-04**: The system shall still record a transaction as posted, and not count it as rejected, if its account cannot be found when its balances are saved (reason 109 'ACCOUNT RECORD NOT FOUND' is noted but not acted on). (restates DTPIP-REQ-F-026)

## Requirements

### Requirement 1: DTPIP-REQ-F-023 (business rule)

**Business need (DTPIP-C05-N-01):** The system shall add the signed amount of every posted transaction to its account's current balance.

**As built today:** When a valid transaction is posted, the system shall add the transaction amount, with its sign, to the account's current balance.

#### Acceptance criteria

1. When a valid transaction is posted, the system shall add the transaction amount, with its sign, to the account's current balance. (rules DTPIP-BR-029)
2. GIVEN Current balance: 1000.00; Amount: 150.00 WHEN the Account Balance Posting processes these inputs THEN Current balance becomes 1150.00. (DTPIP-C05-AC-01; DTPIP-BR-029)
3. GIVEN Current balance: 1150.00; Amount: -200.00 WHEN the Account Balance Posting processes these inputs THEN Current balance becomes 950.00. (DTPIP-C05-AC-02; DTPIP-BR-029)

### Requirement 2: DTPIP-REQ-F-024 (business rule)

**Business need (DTPIP-C05-N-02):** The system shall add a posted amount of zero or more to the account's current cycle credit and a negative amount to its current cycle debit, so the cycle debit accumulates as a negative number.

**As built today:** When the posted amount is zero or positive, the system shall add it to the current cycle credit, and otherwise add it to the current cycle debit, so the cycle debit accumulates as a negative number.

#### Acceptance criteria

1. When the posted amount is zero or positive, the system shall add it to the current cycle credit, and otherwise add it to the current cycle debit, so the cycle debit accumulates as a negative number. (rules DTPIP-BR-030)
2. GIVEN Cycle credit: 300.00; Amount: 150.00 WHEN the Account Balance Posting processes these inputs THEN Cycle credit becomes 450.00; cycle debit unchanged. (DTPIP-C05-AC-03; DTPIP-BR-030)
3. GIVEN Cycle debit: 0.00; Amount: -200.00 WHEN the Account Balance Posting processes these inputs THEN Cycle debit becomes -200.00; cycle credit unchanged. (DTPIP-C05-AC-04; DTPIP-BR-030)

### Requirement 3: DTPIP-REQ-F-025 (design note)

**Business need (DTPIP-C05-N-03):** The system shall save the updated balances to the same account that was checked when the transaction was validated.

**As built today:** The system shall save the updated balances back to the account record read during validation.

#### Acceptance criteria

1. The system shall save the updated balances back to the account record read during validation. (rules DTPIP-BR-031)
2. GIVEN Account: 00000000001; Amount: 150.00 WHEN the Account Balance Posting processes these inputs THEN Account 00000000001 is rewritten with the new current balance and cycle credit. (DTPIP-C05-AC-05; DTPIP-BR-031)

### Requirement 4: DTPIP-REQ-F-026 (historical artifact)

**Business need (DTPIP-C05-N-04):** The system shall still record a transaction as posted, and not count it as rejected, if its account cannot be found when its balances are saved (reason 109 'ACCOUNT RECORD NOT FOUND' is noted but not acted on).

**As built today:** If saving the account finds no account record, then the system shall set failure reason 109 'ACCOUNT RECORD NOT FOUND' and still write the transaction as posted, without rejecting it or counting it as a reject.

#### Acceptance criteria

1. If saving the account finds no account record, then the system shall set failure reason 109 'ACCOUNT RECORD NOT FOUND' and still write the transaction as posted, without rejecting it or counting it as a reject. (rules DTPIP-BR-032)
2. GIVEN Account rewrite result: record not found WHEN the Account Balance Posting processes these inputs THEN Reason 109 'ACCOUNT RECORD NOT FOUND' is set internally; the transaction is still written to the transaction master and no reject record is written. (DTPIP-C05-AC-06; DTPIP-BR-032)
