# Requirements: Validate daily transactions (DTPIP-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Daily Transaction Processing and Interest Posting · runs as scheduled job · risk high

## Introduction

Every night, each card transaction received that day is checked before it can touch a customer's account: the card must be known, its account must exist, the transaction must stay within the credit limit and must not be dated after the account expires. Card operations rely on this so that only valid transactions are posted. It must never post a transaction that failed any check, and when both the credit-limit and expiration checks fail the reason given must be the expiration.

**User story:** As a card operations manager, I want each daily transaction checked against its card, account, credit limit and account expiration before it is posted, so that only valid transactions reach customer accounts.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C01-N-01**: The system shall check every transaction received in the day and post only those that pass every check, counting each one processed. (restates DTPIP-REQ-F-001)
- **DTPIP-C01-N-02**: The system shall reject a transaction whose card number is not known, with reason 100 'INVALID CARD NUMBER FOUND', without checking any account, and otherwise go on to check the card's account. (restates DTPIP-REQ-F-002, DTPIP-REQ-F-003)
- **DTPIP-C01-N-03**: The system shall reject a transaction whose card's account does not exist, with reason 101 'ACCOUNT RECORD NOT FOUND'. (restates DTPIP-REQ-F-004)
- **DTPIP-C01-N-04**: The system shall reject a transaction that would take the account over its credit limit (current cycle credit minus current cycle debit plus the transaction amount greater than the credit limit), with reason 102 'OVERLIMIT TRANSACTION'. (restates DTPIP-REQ-F-005)
- **DTPIP-C01-N-05**: The system shall reject a transaction dated after its account's expiration date, with reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION', which takes precedence over an over-limit reason. (restates DTPIP-REQ-F-006)

## Requirements

### Requirement 1: DTPIP-REQ-F-001 (business rule)

**Business need (DTPIP-C01-N-01):** The system shall check every transaction received in the day and post only those that pass every check, counting each one processed.

**As built today:** The system shall read the daily transaction file to its end and, for each transaction, add one to the processed count, clear any earlier failure reason, validate it, and post it only when no failure reason was set.

#### Acceptance criteria

1. The system shall read the daily transaction file to its end and, for each transaction, add one to the processed count, clear any earlier failure reason, validate it, and post it only when no failure reason was set. (rules DTPIP-BR-001)
2. GIVEN daily transaction card number: on the card cross-reference, account found, within limit and not expired WHEN the daily transaction posting run processes these inputs THEN The transaction is counted as processed and posted. (DTPIP-C01-AC-01; DTPIP-BR-001) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN daily transaction card number: not on the card cross-reference WHEN the daily transaction posting run processes these inputs THEN The transaction is counted as processed and is not posted. (DTPIP-C01-AC-02; DTPIP-BR-001) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: DTPIP-REQ-F-002 (business rule)

**Business need (DTPIP-C01-N-02):** The system shall reject a transaction whose card number is not known, with reason 100 'INVALID CARD NUMBER FOUND', without checking any account, and otherwise go on to check the card's account.

**As built today:** If a daily transaction's card number has no record in the card cross-reference, then the system shall reject it with reason 100 'INVALID CARD NUMBER FOUND', skip the account check, and write it with the reason to the daily rejects file instead of posting it.

#### Acceptance criteria

1. If a daily transaction's card number has no record in the card cross-reference, then the system shall reject it with reason 100 'INVALID CARD NUMBER FOUND', skip the account check, and write it with the reason to the daily rejects file instead of posting it. (rules DTPIP-BR-002)
2. GIVEN card number: 4111000000001234; card cross-reference record: none WHEN the nightly posting batch processes these inputs THEN Rejected with reason 100 'INVALID CARD NUMBER FOUND'; the account is not checked; the transaction goes to the daily rejects file and is not posted. (DTPIP-C01-AC-03; DTPIP-BR-002)

### Requirement 3: DTPIP-REQ-F-003 (business rule)

**Business need (DTPIP-C01-N-02):** The system shall reject a transaction whose card number is not known, with reason 100 'INVALID CARD NUMBER FOUND', without checking any account, and otherwise go on to check the card's account.

**As built today:** When a daily transaction's card number is found in the card cross-reference, the system shall go on to check the account linked to that card.

#### Acceptance criteria

1. When a daily transaction's card number is found in the card cross-reference, the system shall go on to check the account linked to that card. (rules DTPIP-BR-003)
2. GIVEN card number: 4111000000005678; card cross-reference account: 00000000002 WHEN the nightly posting batch processes these inputs THEN The batch reads account 00000000002 to continue validation. (DTPIP-C01-AC-04; DTPIP-BR-003)

### Requirement 4: DTPIP-REQ-F-004 (business rule)

**Business need (DTPIP-C01-N-03):** The system shall reject a transaction whose card's account does not exist, with reason 101 'ACCOUNT RECORD NOT FOUND'.

**As built today:** If no account exists in the account file for the card's linked account id, then the system shall set failure reason 101 with description 'ACCOUNT RECORD NOT FOUND'.

#### Acceptance criteria

1. If no account exists in the account file for the card's linked account id, then the system shall set failure reason 101 with description 'ACCOUNT RECORD NOT FOUND'. (rules DTPIP-BR-004, DTPIP-BR-005)
2. GIVEN Card number: 4111111111111111 (found in the card cross-reference file); Linked account id: 00000000099; Account file: no record for account 00000000099 WHEN the Transaction Validation processes these inputs THEN The transaction fails validation with reason 101 and description 'ACCOUNT RECORD NOT FOUND'; it is not posted, the reject count goes up by 1 and the transaction is written to the daily rejects file. (DTPIP-C01-AC-05; DTPIP-BR-004)
3. GIVEN Card number: 4111111111111111 (found in the card cross-reference file); Linked account id: 00000000011; Account file: record exists for account 00000000011 WHEN the Transaction Validation processes these inputs THEN No reason 101 is set; the transaction goes on to the credit limit and expiration checks. (DTPIP-C01-AC-06; DTPIP-BR-004)
4. GIVEN Card number: 4111111111111111 (found in the card cross-reference file); Linked account id: 00000000099; Account file: no record for account 00000000099 WHEN the Transaction Validation processes these inputs THEN Failure reason 101 with description 'ACCOUNT RECORD NOT FOUND'; the transaction is written to the daily rejects file instead of being posted. (DTPIP-C01-AC-07; DTPIP-BR-005)
5. GIVEN Card number: 5555000011112222 (not in the card cross-reference file) WHEN the Transaction Validation processes these inputs THEN The account is never looked up; the transaction fails with reason 100 'INVALID CARD NUMBER FOUND', not 101. (DTPIP-C01-AC-08; DTPIP-BR-005)

### Requirement 5: DTPIP-REQ-F-005 (business rule)

**Business need (DTPIP-C01-N-04):** The system shall reject a transaction that would take the account over its credit limit (current cycle credit minus current cycle debit plus the transaction amount greater than the credit limit), with reason 102 'OVERLIMIT TRANSACTION'.

**As built today:** While the account for the card has been found, when the credit limit is less than current cycle credit minus current cycle debit plus the transaction amount, the system shall set failure reason 102 with description 'OVERLIMIT TRANSACTION'.

#### Acceptance criteria

1. While the account for the card has been found, when the credit limit is less than current cycle credit minus current cycle debit plus the transaction amount, the system shall set failure reason 102 with description 'OVERLIMIT TRANSACTION'. (rules DTPIP-BR-006, DTPIP-BR-007)
2. GIVEN Credit limit: 2000.00; Current cycle credit: 1500.00; Current cycle debit: 0.00; Transaction amount: 750.00; Account expiration date: 2027-06-30; Transaction original date: 2026-12-02 WHEN the Transaction Validation processes these inputs THEN 1500.00 − 0.00 + 750.00 = 2250.00 exceeds 2000.00: failure reason 102 with description 'OVERLIMIT TRANSACTION'; the transaction is written to the daily rejects file. (DTPIP-C01-AC-09; DTPIP-BR-006)
3. GIVEN Credit limit: 2000.00; Current cycle credit: 1500.00; Current cycle debit: 500.00; Transaction amount: 750.00; Account expiration date: 2027-06-30; Transaction original date: 2026-12-02 WHEN the Transaction Validation processes these inputs THEN 1500.00 − 500.00 + 750.00 = 1750.00 is within 2000.00: no failure, the transaction is posted. (DTPIP-C01-AC-10; DTPIP-BR-006)
4. GIVEN Credit limit: 5000.00; Current cycle credit: 1000.00; Current cycle debit: 200.00; Transaction amount: 4300.00; Account expiration date: 2027-12-31; Transaction original date: 2026-12-01 WHEN the Transaction Validation processes these inputs THEN 1000.00 − 200.00 + 4300.00 = 5100.00 exceeds 5000.00, so failure reason 102 'OVERLIMIT TRANSACTION' is set and the transaction is rejected. (DTPIP-C01-AC-11; DTPIP-BR-007)
5. GIVEN Credit limit: 5000.00; Current cycle credit: 1000.00; Current cycle debit: 200.00; Transaction amount: 4200.00; Account expiration date: 2027-12-31; Transaction original date: 2026-12-01 WHEN the Transaction Validation processes these inputs THEN 1000.00 − 200.00 + 4200.00 = 5000.00 is equal to the limit, so it passes and the transaction is posted. (DTPIP-C01-AC-12; DTPIP-BR-007)

### Requirement 6: DTPIP-REQ-F-006 (business rule)

**Business need (DTPIP-C01-N-05):** The system shall reject a transaction dated after its account's expiration date, with reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION', which takes precedence over an over-limit reason.

**As built today:** While the account for the card has been found, when the account expiration date is earlier than the transaction's original date, the system shall set failure reason 103 with description 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION', overriding any earlier credit-limit failure reason.

#### Acceptance criteria

1. While the account for the card has been found, when the account expiration date is earlier than the transaction's original date, the system shall set failure reason 103 with description 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION', overriding any earlier credit-limit failure reason. (rules DTPIP-BR-008, DTPIP-BR-009)
2. GIVEN Account expiration date: 2025-08-31; Transaction original date: 2026-12-03 WHEN the Transaction Validation processes these inputs THEN Failure reason 103 with description 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'; the transaction is counted as rejected and written to the daily rejects file. (DTPIP-C01-AC-13; DTPIP-BR-008)
3. GIVEN Account expiration date: 2028-01-31; Transaction original date: 2026-12-03; Within credit limit: yes WHEN the Transaction Validation processes these inputs THEN No expiration failure; the transaction is posted. (DTPIP-C01-AC-14; DTPIP-BR-008)
4. GIVEN Account expiration date: 2026-11-30; Transaction original date: 2026-12-01; Within credit limit: yes WHEN the Transaction Validation processes these inputs THEN Failure reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'; the transaction is rejected. (DTPIP-C01-AC-15; DTPIP-BR-009)
5. GIVEN Account expiration date: 2026-11-30; Transaction original date: 2026-12-01; Within credit limit: no (would give 102 'OVERLIMIT TRANSACTION') WHEN the Transaction Validation processes these inputs THEN The over-limit reason is replaced: the reject shows only reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'. (DTPIP-C01-AC-16; DTPIP-BR-009)
6. GIVEN Account expiration date: 2026-12-01; Transaction original date: 2026-12-01; Within credit limit: yes WHEN the Transaction Validation processes these inputs THEN Same day as expiration is allowed: no failure, the transaction is posted. (DTPIP-C01-AC-17; DTPIP-BR-009)
