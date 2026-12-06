# Feature specification: Post a full-balance bill payment

**Feature:** APPA-C26 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C26)

As a cardholder, I want a confirmed payment to pay my full current balance and be recorded as a transaction with a new ID, so that my account is paid off and I have a reference for the payment.

Posts a confirmed online bill payment: it pays the account's full current balance, records a payment transaction with a new transaction ID and the account's card number, and brings the balance to zero. It must never pay any amount other than the full current balance, and must give each payment a new transaction ID that the cardholder is shown as their reference.

**Acceptance scenarios:**

1. **Given** Account ID: 00000012345; Current balance: 1,250.75; Confirm: 'Y', **when** the Bill Payment function processes these inputs, **then** A payment transaction of 1,250.75 described 'BILL PAYMENT - ONLINE' is written and the account balance is rewritten as 0.00. (APPA-C26-AC-01)
2. **Given** Account ID: 00000000001; Confirm: 'Y'; ACCT-CURR-BAL: 250.00; Highest existing TRAN-ID: 0000000000000100, **when** the Bill Payment Transaction Recording processes these inputs, **then** A transaction 0000000000000101 is written with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount 250.00, merchant 999999999 'BILL PAYMENT', city and zip 'N/A', and original and processed timestamps set to now (APPA-C26-AC-02)
3. **Given** Account ID: 00000000001; Confirm: blank; ACCT-CURR-BAL: 250.00, **when** the Bill Payment Transaction Recording processes these inputs, **then** No transaction is written; the screen shows 'Confirm to make a bill payment...' (APPA-C26-AC-03)
4. **Given** Current balance: 1250.75; Confirm: Y, **when** the Bill Payment screen processes these inputs, **then** A transaction of 1250.75 'BILL PAYMENT - ONLINE' is written and the account balance becomes 0.00 (APPA-C26-AC-04)
5. **Given** Highest transaction ID on file: 0000000000004521; Confirm: Y, **when** the Bill Payment screen processes these inputs, **then** The payment transaction is written with ID 0000000000004522 (APPA-C26-AC-05)
6. **Given** Transaction file: no earlier transactions (end of file reached); Confirm: 'Y', **when** the Bill Payment function processes these inputs, **then** The payment is written with transaction ID 0000000000000001. (APPA-C26-AC-06)
7. **Given** Last transaction ID on file: 0000000000000457; Confirm: 'Y', **when** the Bill Payment function processes these inputs, **then** The payment is written with transaction ID 0000000000000458. (APPA-C26-AC-07)
8. **Given** Account ID: 00000000001; Cross-reference card for account: 4111111111111111; Confirm: 'Y', **when** the Bill Payment function processes these inputs, **then** The payment transaction is written with card number 4111111111111111. (APPA-C26-AC-08)
9. **Given** Account ID: 00000012345; Card linked in cross-reference: 4111111111111111; Confirm: Y, **when** the Bill Payment screen processes these inputs, **then** The payment transaction carries card number 4111111111111111 (APPA-C26-AC-09)
10. **Given** Account 00000000001 with current balance 250.00 is shown on the Pay balance screen, the user has confirmed with 'Y', and the payment transaction is written successfully with new transaction ID 0000000000000101, **when** the payment is posted, **then** the account ID, balance and confirm fields are cleared and the screen shows, in green, 'Payment successful. Your Transaction ID is 0000000000000101.' (APPA-C26-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C26-N-01**: The system shall pay the account's full current balance when a payment is confirmed, leaving the current balance at zero. (restates APPA-REQ-F-152, APPA-REQ-F-153)
- **APPA-C26-N-02**: The system shall record every confirmed bill payment as a transaction for the amount paid, with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', merchant 999999999 'BILL PAYMENT', city and ZIP 'N/A', and the time it was made. (restates APPA-REQ-F-153)
- **APPA-C26-N-03**: The system shall give each payment transaction the next transaction ID after the highest one already recorded, starting at 1 when no transaction exists, held as a 16-digit number with leading zeros. (restates APPA-REQ-F-154, APPA-REQ-F-155)
- **APPA-C26-N-04**: The system shall record on each payment transaction the card number linked to the paying account. (restates APPA-REQ-F-156)
- **APPA-C26-N-05**: The system shall tell the user that the payment succeeded and give them its transaction ID ('Payment successful. Your Transaction ID is <new ID>.'), clearing the payment form for the next one. (restates APPA-REQ-F-157)

## Requirements

### Functional requirements

- **APPA-REQ-F-152** (business rule): The system shall pay the account's full current balance when a payment is confirmed, leaving the current balance at zero. *As built today:* When the user confirms a bill payment with 'Y' or 'y' and the account's current balance is above zero, the system shall record a payment for the full current balance and reduce the account's current balance by that amount, leaving it at zero. Rules: APPA-BR-192.
- **APPA-REQ-F-153** (business rule): The system shall pay the account's full current balance when a payment is confirmed, leaving the current balance at zero. The system shall record every confirmed bill payment as a transaction for the amount paid, with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', merchant 999999999 'BILL PAYMENT', city and ZIP 'N/A', and the time it was made. *As built today:* When a confirmed bill payment is posted, the system shall write a payment transaction for the account's full current balance with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', merchant 999999999 'BILL PAYMENT', city and ZIP 'N/A' and current timestamps, then reduce the balance by that amount and save the account. Rules: APPA-BR-193, APPA-BR-194.
- **APPA-REQ-F-154** (business rule): The system shall give each payment transaction the next transaction ID after the highest one already recorded, starting at 1 when no transaction exists, held as a 16-digit number with leading zeros. *As built today:* When a confirmed bill payment is posted, the system shall number the new payment transaction as the highest transaction ID currently on the transaction file plus one, held as a 16-digit number with leading zeros. Rules: APPA-BR-195, APPA-BR-193.
- **APPA-REQ-F-155** (business rule): The system shall give each payment transaction the next transaction ID after the highest one already recorded, starting at 1 when no transaction exists, held as a 16-digit number with leading zeros. *As built today:* When a confirmed bill payment finds no earlier transaction when reading back from the end of the transaction file, the system shall treat the last transaction ID as zero, so the new payment gets transaction ID 1. Rules: APPA-BR-196.
- **APPA-REQ-F-156** (business rule): The system shall record on each payment transaction the card number linked to the paying account. *As built today:* When the user confirms a bill payment, the system shall look up the account's card number in the card cross-reference by account ID and record that card number on the payment transaction. Rules: APPA-BR-197, APPA-BR-198.
- **APPA-REQ-F-157** (formatting): The system shall tell the user that the payment succeeded and give them its transaction ID ('Payment successful. Your Transaction ID is <new ID>.'), clearing the payment form for the next one. *As built today:* When the payment transaction is written successfully, the system shall clear the account ID, balance and confirm fields and show in green 'Payment successful. Your Transaction ID is <new ID>.' Rules: APPA-BR-199.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-192 | Online bill payment always pays the full current balance | business rule | WHEN the user confirms a bill payment with 'Y' or 'y' and the account's current balance is above zero, THE Bill Payment function SHALL record a payment for the full current balance and reduce the account's current balance by that amount, leaving it at zero. | medium | app/cbl/COBIL00C.cbl:173-177, app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:223-235 |
| APPA-BR-193 | Build and record bill payment transaction | business rule | WHEN a confirmed payment has a new transaction number, THE Bill Payment Transaction Recording SHALL build a bill payment transaction for the full current balance with type '02', category 2, source 'POS TERM', merchant 999999999 'BILL PAYMENT', and current timestamps, then write it | medium | app/cbl/COBIL00C.cbl:218-233, app/cbl/COBIL00C.cbl:218-232 |
| APPA-BR-194 | Reduce account balance by payment | business rule | WHEN a confirmed bill payment is posted, THE Bill Payment screen SHALL write a payment transaction for the account's full current balance (type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', merchant 999999999 'BILL PAYMENT', city and ZIP 'N/A', current timestamp), then reduce the balance by that amount and save the account. | high | app/cbl/COBIL00C.cbl:208-235, app/cbl/COBIL00C.cbl:377-403, app/cbl/COBIL00C.cbl:408-436, app/cbl/COBIL00C.cbl:441-496 |
| APPA-BR-195 | Derive next transaction identifier | business rule | WHEN a confirmed bill payment is posted, THE Bill Payment screen SHALL number the new payment transaction as the highest transaction ID currently on the transaction file plus one, held as a 16-digit number with leading zeros. | high | app/cbl/COBIL00C.cbl:208-219, app/cbl/COBIL00C.cbl:225, app/cbl/COBIL00C.cbl:408-418, app/cbl/COBIL00C.cbl:441-449 |
| APPA-BR-196 | Start numbering from zero for empty history | business rule | WHEN a confirmed bill payment finds no earlier transaction when reading back from the end of the transaction file, THE Bill Payment function SHALL treat the last transaction ID as zero, so the new payment gets transaction ID 1 (last ID plus one). | medium | app/cbl/COBIL00C.cbl:212-219, app/cbl/COBIL00C.cbl:484-488 |
| APPA-BR-197 | Retrieve card cross-reference for account | design note | WHEN the user confirms a bill payment, THE Bill Payment function SHALL look up the account's card number in the card cross-reference by account ID (alternate index CXACAIX) and record that card number on the payment transaction. | medium | app/cbl/COBIL00C.cbl:170-171, app/cbl/COBIL00C.cbl:210-211, app/cbl/COBIL00C.cbl:225, app/cbl/COBIL00C.cbl:408-436 |
| APPA-BR-198 | Derive next transaction identifier | business rule | WHEN a confirmed bill payment is posted, THE Bill Payment screen SHALL look up the account in the card cross-reference (by account ID) and record the card number found there on the payment transaction. | high | app/cbl/COBIL00C.cbl:208-219, app/cbl/COBIL00C.cbl:225, app/cbl/COBIL00C.cbl:408-418, app/cbl/COBIL00C.cbl:441-449 |
| APPA-BR-199 | Confirm successful payment to user | formatting | WHEN the payment transaction is written successfully, THE Bill Payment screen SHALL clear the account ID, balance and confirm fields and show in green 'Payment successful. Your Transaction ID is <new ID>.' | high | app/cbl/COBIL00C.cbl:208-219, app/cbl/COBIL00C.cbl:225, app/cbl/COBIL00C.cbl:408-418, app/cbl/COBIL00C.cbl:441-449 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-086: What format and length must the transaction number generated for a bill payment have? (Data architecture team) On APPA-BR-193, APPA-BR-196, APPA-BR-197, APPA-BR-195, APPA-BR-198, APPA-BR-199, APPA-BR-194.
- SME-087: A new bill payment's transaction number is the latest transaction number plus one. Must the new system guarantee that two payments made at the same time cannot get the same number? (Payments architecture team) On APPA-BR-193, APPA-BR-196, APPA-BR-197, APPA-BR-195, APPA-BR-198, APPA-BR-199, APPA-BR-194.
- SME-088: A bill payment records the transaction first and then reduces the account balance. If the balance update fails, must the transaction be undone, so that both are saved together or neither is? Does this order match how payments should be posted? (Payments business owner) On APPA-BR-193, APPA-BR-196, APPA-BR-197, APPA-BR-195, APPA-BR-198, APPA-BR-199, APPA-BR-194.
- SME-089: If the card lookup for the account fails during a bill payment, should the payment be stopped and not recorded? (Business analyst, payments) On APPA-BR-193, APPA-BR-196, APPA-BR-197, APPA-BR-195, APPA-BR-198, APPA-BR-199, APPA-BR-194.
- DEF-058: Is this intended? After the cross-reference read, transaction browse or transaction write fails, the error flag is set but never re-checked, so the program still writes the transaction and/or reduces and saves the balance; a failed write leaves the balance reduced with no payment record, and a failed balance update leaves a payment record with the balance unchanged. (Subject-matter expert) On APPA-BR-194.
- DEF-103: Is this intended? After a failed cross-reference lookup (and likewise after a failed transaction browse), the error flag is set but not checked again. The payment code still runs: it writes a payment transaction (with no card number when none was found), reduces the balance to zero, rewrites the account, and the 'Payment successful.' screen replaces the error message. (Subject-matter expert) On APPA-BR-197.

### Decision table gaps

None.
