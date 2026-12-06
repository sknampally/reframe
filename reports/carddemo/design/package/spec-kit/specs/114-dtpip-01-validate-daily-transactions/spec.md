# Feature specification: Validate daily transactions

**Feature:** DTPIP-C01 · Daily Transaction Processing and Interest Posting · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (DTPIP-C01)

As a card operations manager, I want each daily transaction checked against its card, account, credit limit and account expiration before it is posted, so that only valid transactions reach customer accounts.

Every night, each card transaction received that day is checked before it can touch a customer's account: the card must be known, its account must exist, the transaction must stay within the credit limit and must not be dated after the account expires. Card operations rely on this so that only valid transactions are posted. It must never post a transaction that failed any check, and when both the credit-limit and expiration checks fail the reason given must be the expiration.

**Acceptance scenarios:**

1. **Given** daily transaction card number: on the card cross-reference, account found, within limit and not expired, **when** the daily transaction posting run processes these inputs, **then** The transaction is counted as processed and posted. (DTPIP-C01-AC-01)
2. **Given** daily transaction card number: not on the card cross-reference, **when** the daily transaction posting run processes these inputs, **then** The transaction is counted as processed and is not posted. (DTPIP-C01-AC-02)
3. **Given** card number: 4111000000001234; card cross-reference record: none, **when** the nightly posting batch processes these inputs, **then** Rejected with reason 100 'INVALID CARD NUMBER FOUND'; the account is not checked; the transaction goes to the daily rejects file and is not posted. (DTPIP-C01-AC-03)
4. **Given** card number: 4111000000005678; card cross-reference account: 00000000002, **when** the nightly posting batch processes these inputs, **then** The batch reads account 00000000002 to continue validation. (DTPIP-C01-AC-04)
5. **Given** Card number: 4111111111111111 (found in the card cross-reference file); Linked account id: 00000000099; Account file: no record for account 00000000099, **when** the Transaction Validation processes these inputs, **then** The transaction fails validation with reason 101 and description 'ACCOUNT RECORD NOT FOUND'; it is not posted, the reject count goes up by 1 and the transaction is written to the daily rejects file. (DTPIP-C01-AC-05)
6. **Given** Card number: 4111111111111111 (found in the card cross-reference file); Linked account id: 00000000011; Account file: record exists for account 00000000011, **when** the Transaction Validation processes these inputs, **then** No reason 101 is set; the transaction goes on to the credit limit and expiration checks. (DTPIP-C01-AC-06)
7. **Given** Card number: 4111111111111111 (found in the card cross-reference file); Linked account id: 00000000099; Account file: no record for account 00000000099, **when** the Transaction Validation processes these inputs, **then** Failure reason 101 with description 'ACCOUNT RECORD NOT FOUND'; the transaction is written to the daily rejects file instead of being posted. (DTPIP-C01-AC-07)
8. **Given** Card number: 5555000011112222 (not in the card cross-reference file), **when** the Transaction Validation processes these inputs, **then** The account is never looked up; the transaction fails with reason 100 'INVALID CARD NUMBER FOUND', not 101. (DTPIP-C01-AC-08)
9. **Given** Credit limit: 2000.00; Current cycle credit: 1500.00; Current cycle debit: 0.00; Transaction amount: 750.00; Account expiration date: 2027-06-30; Transaction original date: 2026-12-02, **when** the Transaction Validation processes these inputs, **then** 1500.00 − 0.00 + 750.00 = 2250.00 exceeds 2000.00: failure reason 102 with description 'OVERLIMIT TRANSACTION'; the transaction is written to the daily rejects file. (DTPIP-C01-AC-09)
10. **Given** Credit limit: 2000.00; Current cycle credit: 1500.00; Current cycle debit: 500.00; Transaction amount: 750.00; Account expiration date: 2027-06-30; Transaction original date: 2026-12-02, **when** the Transaction Validation processes these inputs, **then** 1500.00 − 500.00 + 750.00 = 1750.00 is within 2000.00: no failure, the transaction is posted. (DTPIP-C01-AC-10)
11. **Given** Credit limit: 5000.00; Current cycle credit: 1000.00; Current cycle debit: 200.00; Transaction amount: 4300.00; Account expiration date: 2027-12-31; Transaction original date: 2026-12-01, **when** the Transaction Validation processes these inputs, **then** 1000.00 − 200.00 + 4300.00 = 5100.00 exceeds 5000.00, so failure reason 102 'OVERLIMIT TRANSACTION' is set and the transaction is rejected. (DTPIP-C01-AC-11)
12. **Given** Credit limit: 5000.00; Current cycle credit: 1000.00; Current cycle debit: 200.00; Transaction amount: 4200.00; Account expiration date: 2027-12-31; Transaction original date: 2026-12-01, **when** the Transaction Validation processes these inputs, **then** 1000.00 − 200.00 + 4200.00 = 5000.00 is equal to the limit, so it passes and the transaction is posted. (DTPIP-C01-AC-12)
13. **Given** Account expiration date: 2025-08-31; Transaction original date: 2026-12-03, **when** the Transaction Validation processes these inputs, **then** Failure reason 103 with description 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'; the transaction is counted as rejected and written to the daily rejects file. (DTPIP-C01-AC-13)
14. **Given** Account expiration date: 2028-01-31; Transaction original date: 2026-12-03; Within credit limit: yes, **when** the Transaction Validation processes these inputs, **then** No expiration failure; the transaction is posted. (DTPIP-C01-AC-14)
15. **Given** Account expiration date: 2026-11-30; Transaction original date: 2026-12-01; Within credit limit: yes, **when** the Transaction Validation processes these inputs, **then** Failure reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'; the transaction is rejected. (DTPIP-C01-AC-15)
16. **Given** Account expiration date: 2026-11-30; Transaction original date: 2026-12-01; Within credit limit: no (would give 102 'OVERLIMIT TRANSACTION'), **when** the Transaction Validation processes these inputs, **then** The over-limit reason is replaced: the reject shows only reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'. (DTPIP-C01-AC-16)
17. **Given** Account expiration date: 2026-12-01; Transaction original date: 2026-12-01; Within credit limit: yes, **when** the Transaction Validation processes these inputs, **then** Same day as expiration is allowed: no failure, the transaction is posted. (DTPIP-C01-AC-17)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C01-N-01**: The system shall check every transaction received in the day and post only those that pass every check, counting each one processed. (restates DTPIP-REQ-F-001)
- **DTPIP-C01-N-02**: The system shall reject a transaction whose card number is not known, with reason 100 'INVALID CARD NUMBER FOUND', without checking any account, and otherwise go on to check the card's account. (restates DTPIP-REQ-F-002, DTPIP-REQ-F-003)
- **DTPIP-C01-N-03**: The system shall reject a transaction whose card's account does not exist, with reason 101 'ACCOUNT RECORD NOT FOUND'. (restates DTPIP-REQ-F-004)
- **DTPIP-C01-N-04**: The system shall reject a transaction that would take the account over its credit limit (current cycle credit minus current cycle debit plus the transaction amount greater than the credit limit), with reason 102 'OVERLIMIT TRANSACTION'. (restates DTPIP-REQ-F-005)
- **DTPIP-C01-N-05**: The system shall reject a transaction dated after its account's expiration date, with reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION', which takes precedence over an over-limit reason. (restates DTPIP-REQ-F-006)

## Requirements

### Functional requirements

- **DTPIP-REQ-F-001** (business rule): The system shall check every transaction received in the day and post only those that pass every check, counting each one processed. *As built today:* The system shall read the daily transaction file to its end and, for each transaction, add one to the processed count, clear any earlier failure reason, validate it, and post it only when no failure reason was set. Rules: DTPIP-BR-001.
- **DTPIP-REQ-F-002** (business rule): The system shall reject a transaction whose card number is not known, with reason 100 'INVALID CARD NUMBER FOUND', without checking any account, and otherwise go on to check the card's account. *As built today:* If a daily transaction's card number has no record in the card cross-reference, then the system shall reject it with reason 100 'INVALID CARD NUMBER FOUND', skip the account check, and write it with the reason to the daily rejects file instead of posting it. Rules: DTPIP-BR-002.
- **DTPIP-REQ-F-003** (business rule): The system shall reject a transaction whose card number is not known, with reason 100 'INVALID CARD NUMBER FOUND', without checking any account, and otherwise go on to check the card's account. *As built today:* When a daily transaction's card number is found in the card cross-reference, the system shall go on to check the account linked to that card. Rules: DTPIP-BR-003.
- **DTPIP-REQ-F-004** (business rule): The system shall reject a transaction whose card's account does not exist, with reason 101 'ACCOUNT RECORD NOT FOUND'. *As built today:* If no account exists in the account file for the card's linked account id, then the system shall set failure reason 101 with description 'ACCOUNT RECORD NOT FOUND'. Rules: DTPIP-BR-004, DTPIP-BR-005.
- **DTPIP-REQ-F-005** (business rule): The system shall reject a transaction that would take the account over its credit limit (current cycle credit minus current cycle debit plus the transaction amount greater than the credit limit), with reason 102 'OVERLIMIT TRANSACTION'. *As built today:* While the account for the card has been found, when the credit limit is less than current cycle credit minus current cycle debit plus the transaction amount, the system shall set failure reason 102 with description 'OVERLIMIT TRANSACTION'. Rules: DTPIP-BR-006, DTPIP-BR-007.
- **DTPIP-REQ-F-006** (business rule): The system shall reject a transaction dated after its account's expiration date, with reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION', which takes precedence over an over-limit reason. *As built today:* While the account for the card has been found, when the account expiration date is earlier than the transaction's original date, the system shall set failure reason 103 with description 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION', overriding any earlier credit-limit failure reason. Rules: DTPIP-BR-008, DTPIP-BR-009.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-001 | Drive daily transaction posting loop | business rule | THE daily transaction posting run SHALL read the daily transaction file to its end and, for each transaction, add one to the processed count, clear any earlier failure reason, validate it, and post it only when no failure reason was set. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |
| DTPIP-BR-002 | Reject unknown card number | business rule | WHEN a daily transaction's card number has no record in the card cross-reference, THE nightly posting batch SHALL reject it with reason 100 'INVALID CARD NUMBER FOUND', skip the account check, and write it with the reason to the daily rejects file instead of posting it. | high | app/cbl/CBTRN02C.cbl:207-216, app/cbl/CBTRN02C.cbl:370-391, app/cbl/CBTRN02C.cbl:393-399 |
| DTPIP-BR-003 | Reject unknown card number | business rule | WHEN a daily transaction's card number is found in the card cross-reference, THE nightly posting batch SHALL go on to check the account linked to that card. | high | app/cbl/CBTRN02C.cbl:207-216, app/cbl/CBTRN02C.cbl:370-391, app/cbl/CBTRN02C.cbl:393-399 |
| DTPIP-BR-004 | Reject when linked account missing | business rule | IF the account linked to the card is not found in the account file, THEN THE Transaction Validation SHALL set the failure reason to 101 (physical store: `ACCOUNT-FILE`) | medium | app/cbl/CBTRN02C.cbl:393-397, app/cbl/CBTRN02C.cbl:393-399 |
| DTPIP-BR-005 | Reject when account not found | business rule | IF no account exists for the card's linked account id, THEN THE Transaction Validation SHALL set failure reason 101 with description 'ACCOUNT RECORD (`ACCOUNT-FILE`) NOT FOUND' | medium | app/cbl/CBTRN02C.cbl:393-399, app/cbl/CBTRN02C.cbl:393-399 |
| DTPIP-BR-006 | Reject over-limit transaction | business rule | WHILE the account for the card has been found, WHEN the credit limit is less than current cycle credit minus current cycle debit plus the transaction amount, THE Transaction Validation SHALL set failure reason 102 with description 'OVERLIMIT TRANSACTION' | medium | app/cbl/CBTRN02C.cbl:400,403-405,407-413, app/cbl/CBTRN02C.cbl:403-413 |
| DTPIP-BR-007 | Reject transaction exceeding credit limit | business rule | WHILE the linked account was found, WHEN the credit limit is less than cycle credit minus cycle debit plus the transaction amount, THE Transaction Validation SHALL set the failure reason to 102 | medium | app/cbl/CBTRN02C.cbl:400,403-405,407-410,413, app/cbl/CBTRN02C.cbl:403-413 |
| DTPIP-BR-008 | Reject transaction after account expiration | business rule | WHILE the account for the card has been found, WHEN the account expiration date is earlier than the transaction's original date, THE Transaction Validation SHALL set failure reason 103 with description 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION' | medium | app/cbl/CBTRN02C.cbl:414-421, app/cbl/CBTRN02C.cbl:414-420 |
| DTPIP-BR-009 | Reject transaction after account expiration | business rule | WHILE the linked account was found, WHEN the account expiration date is earlier than the transaction's original date, THE Transaction Validation SHALL set the failure reason to 103, overriding any earlier credit-limit failure reason | medium | app/cbl/CBTRN02C.cbl:414-417,420-421, app/cbl/CBTRN02C.cbl:414-420 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA01Y (file record)
- CVTRA05Y (file record)
- CVTRA06Y (file record)

### Needs clarification

- SME-047: During posting, failure reason 109 is set after the category balance has already been updated. Should the new system undo that balance update, reject the transaction, or both? (Business analyst, card operations) On DTPIP-BR-008, DTPIP-BR-004, DTPIP-BR-006, DTPIP-BR-007, DTPIP-BR-005, DTPIP-BR-009, DTPIP-BR-002, DTPIP-BR-003, DTPIP-BR-001.
- SME-048: Posting updates category balances, accounts and transactions one after another, and a failure stops the run without undoing earlier updates. What must count as one unit of work, and how should a partly posted run be restarted? (Batch operations / architecture) On DTPIP-BR-008, DTPIP-BR-004, DTPIP-BR-006, DTPIP-BR-007, DTPIP-BR-005, DTPIP-BR-009, DTPIP-BR-002, DTPIP-BR-003, DTPIP-BR-001.
- SME-049: The card-expiry check compares the account's expiration date with the first 10 characters of the transaction's timestamp. Is this meant as a calendar-date comparison, and what date format do both values use? (Data architecture) On DTPIP-BR-008, DTPIP-BR-004, DTPIP-BR-006, DTPIP-BR-007, DTPIP-BR-005, DTPIP-BR-009, DTPIP-BR-002, DTPIP-BR-003, DTPIP-BR-001.
- SME-050: How should the over-credit-limit check be calculated: current-cycle credits plus current-cycle debits plus the new amount, or current balance plus the new amount? Should balances carried over from earlier cycles count? (Credit risk / card product owner) On DTPIP-BR-007.
- DEF-074: Is this intended? If rewriting the account record fails, the run sets failure reason 109 'ACCOUNT RECORD NOT FOUND' after posting has started, but nothing checks it. The category balance stays updated, the transaction is still written to the master, and it is neither counted as a reject nor written to the rejects file. (Subject-matter expert) On DTPIP-BR-001.

### Decision table gaps

None.
