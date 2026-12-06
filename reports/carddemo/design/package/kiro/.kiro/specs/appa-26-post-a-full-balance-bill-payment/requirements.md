# Requirements: Post a full-balance bill payment (APPA-C26)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Posts a confirmed online bill payment: it pays the account's full current balance, records a payment transaction with a new transaction ID and the account's card number, and brings the balance to zero. It must never pay any amount other than the full current balance, and must give each payment a new transaction ID that the cardholder is shown as their reference.

**User story:** As a cardholder, I want a confirmed payment to pay my full current balance and be recorded as a transaction with a new ID, so that my account is paid off and I have a reference for the payment.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C26-N-01**: The system shall pay the account's full current balance when a payment is confirmed, leaving the current balance at zero. (restates APPA-REQ-F-152, APPA-REQ-F-153)
- **APPA-C26-N-02**: The system shall record every confirmed bill payment as a transaction for the amount paid, with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', merchant 999999999 'BILL PAYMENT', city and ZIP 'N/A', and the time it was made. (restates APPA-REQ-F-153)
- **APPA-C26-N-03**: The system shall give each payment transaction the next transaction ID after the highest one already recorded, starting at 1 when no transaction exists, held as a 16-digit number with leading zeros. (restates APPA-REQ-F-154, APPA-REQ-F-155)
- **APPA-C26-N-04**: The system shall record on each payment transaction the card number linked to the paying account. (restates APPA-REQ-F-156)
- **APPA-C26-N-05**: The system shall tell the user that the payment succeeded and give them its transaction ID ('Payment successful. Your Transaction ID is <new ID>.'), clearing the payment form for the next one. (restates APPA-REQ-F-157)

## Requirements

### Requirement 1: APPA-REQ-F-152 (business rule)

**Business need (APPA-C26-N-01):** The system shall pay the account's full current balance when a payment is confirmed, leaving the current balance at zero.

**As built today:** When the user confirms a bill payment with 'Y' or 'y' and the account's current balance is above zero, the system shall record a payment for the full current balance and reduce the account's current balance by that amount, leaving it at zero.

#### Acceptance criteria

1. When the user confirms a bill payment with 'Y' or 'y' and the account's current balance is above zero, the system shall record a payment for the full current balance and reduce the account's current balance by that amount, leaving it at zero. (rules APPA-BR-192)
2. GIVEN Account ID: 00000012345; Current balance: 1,250.75; Confirm: 'Y' WHEN the Bill Payment function processes these inputs THEN A payment transaction of 1,250.75 described 'BILL PAYMENT - ONLINE' is written and the account balance is rewritten as 0.00. (APPA-C26-AC-01; APPA-BR-192)

### Requirement 2: APPA-REQ-F-153 (business rule)

**Business need (APPA-C26-N-01, APPA-C26-N-02):** The system shall pay the account's full current balance when a payment is confirmed, leaving the current balance at zero. The system shall record every confirmed bill payment as a transaction for the amount paid, with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', merchant 999999999 'BILL PAYMENT', city and ZIP 'N/A', and the time it was made.

**As built today:** When a confirmed bill payment is posted, the system shall write a payment transaction for the account's full current balance with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', merchant 999999999 'BILL PAYMENT', city and ZIP 'N/A' and current timestamps, then reduce the balance by that amount and save the account.

#### Acceptance criteria

1. When a confirmed bill payment is posted, the system shall write a payment transaction for the account's full current balance with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', merchant 999999999 'BILL PAYMENT', city and ZIP 'N/A' and current timestamps, then reduce the balance by that amount and save the account. (rules APPA-BR-193, APPA-BR-194)
2. GIVEN Account ID: 00000000001; Confirm: 'Y'; ACCT-CURR-BAL: 250.00; Highest existing TRAN-ID: 0000000000000100 WHEN the Bill Payment Transaction Recording processes these inputs THEN A transaction 0000000000000101 is written with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount 250.00, merchant 999999999 'BILL PAYMENT', city and zip 'N/A', and original and processed timestamps set to now (APPA-C26-AC-02; APPA-BR-193)
3. GIVEN Account ID: 00000000001; Confirm: blank; ACCT-CURR-BAL: 250.00 WHEN the Bill Payment Transaction Recording processes these inputs THEN No transaction is written; the screen shows 'Confirm to make a bill payment...' (APPA-C26-AC-03; APPA-BR-193)
4. GIVEN Current balance: 1250.75; Confirm: Y WHEN the Bill Payment screen processes these inputs THEN A transaction of 1250.75 'BILL PAYMENT - ONLINE' is written and the account balance becomes 0.00 (APPA-C26-AC-04; APPA-BR-194)

### Requirement 3: APPA-REQ-F-154 (business rule)

**Business need (APPA-C26-N-03):** The system shall give each payment transaction the next transaction ID after the highest one already recorded, starting at 1 when no transaction exists, held as a 16-digit number with leading zeros.

**As built today:** When a confirmed bill payment is posted, the system shall number the new payment transaction as the highest transaction ID currently on the transaction file plus one, held as a 16-digit number with leading zeros.

#### Acceptance criteria

1. When a confirmed bill payment is posted, the system shall number the new payment transaction as the highest transaction ID currently on the transaction file plus one, held as a 16-digit number with leading zeros. (rules APPA-BR-195, APPA-BR-193)
2. GIVEN Account ID: 00000000001; Confirm: 'Y'; ACCT-CURR-BAL: 250.00; Highest existing TRAN-ID: 0000000000000100 WHEN the Bill Payment Transaction Recording processes these inputs THEN A transaction 0000000000000101 is written with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount 250.00, merchant 999999999 'BILL PAYMENT', city and zip 'N/A', and original and processed timestamps set to now (APPA-C26-AC-02; APPA-BR-193)
3. GIVEN Highest transaction ID on file: 0000000000004521; Confirm: Y WHEN the Bill Payment screen processes these inputs THEN The payment transaction is written with ID 0000000000004522 (APPA-C26-AC-05; APPA-BR-195)

### Requirement 4: APPA-REQ-F-155 (business rule)

**Business need (APPA-C26-N-03):** The system shall give each payment transaction the next transaction ID after the highest one already recorded, starting at 1 when no transaction exists, held as a 16-digit number with leading zeros.

**As built today:** When a confirmed bill payment finds no earlier transaction when reading back from the end of the transaction file, the system shall treat the last transaction ID as zero, so the new payment gets transaction ID 1.

#### Acceptance criteria

1. When a confirmed bill payment finds no earlier transaction when reading back from the end of the transaction file, the system shall treat the last transaction ID as zero, so the new payment gets transaction ID 1. (rules APPA-BR-196)
2. GIVEN Transaction file: no earlier transactions (end of file reached); Confirm: 'Y' WHEN the Bill Payment function processes these inputs THEN The payment is written with transaction ID 0000000000000001. (APPA-C26-AC-06; APPA-BR-196)
3. GIVEN Last transaction ID on file: 0000000000000457; Confirm: 'Y' WHEN the Bill Payment function processes these inputs THEN The payment is written with transaction ID 0000000000000458. (APPA-C26-AC-07; APPA-BR-196)

### Requirement 5: APPA-REQ-F-156 (business rule)

**Business need (APPA-C26-N-04):** The system shall record on each payment transaction the card number linked to the paying account.

**As built today:** When the user confirms a bill payment, the system shall look up the account's card number in the card cross-reference by account ID and record that card number on the payment transaction.

#### Acceptance criteria

1. When the user confirms a bill payment, the system shall look up the account's card number in the card cross-reference by account ID and record that card number on the payment transaction. (rules APPA-BR-197, APPA-BR-198)
2. GIVEN Account ID: 00000000001; Cross-reference card for account: 4111111111111111; Confirm: 'Y' WHEN the Bill Payment function processes these inputs THEN The payment transaction is written with card number 4111111111111111. (APPA-C26-AC-08; APPA-BR-197)
3. GIVEN Account ID: 00000012345; Card linked in cross-reference: 4111111111111111; Confirm: Y WHEN the Bill Payment screen processes these inputs THEN The payment transaction carries card number 4111111111111111 (APPA-C26-AC-09; APPA-BR-198)

### Requirement 6: APPA-REQ-F-157 (formatting)

**Business need (APPA-C26-N-05):** The system shall tell the user that the payment succeeded and give them its transaction ID ('Payment successful. Your Transaction ID is <new ID>.'), clearing the payment form for the next one.

**As built today:** When the payment transaction is written successfully, the system shall clear the account ID, balance and confirm fields and show in green 'Payment successful. Your Transaction ID is <new ID>.'

#### Acceptance criteria

1. When the payment transaction is written successfully, the system shall clear the account ID, balance and confirm fields and show in green 'Payment successful. Your Transaction ID is <new ID>.' (rules APPA-BR-199)
2. GIVEN Account 00000000001 with current balance 250.00 is shown on the Pay balance screen, the user has confirmed with 'Y', and the payment transaction is written successfully with new transaction ID 0000000000000101 WHEN the payment is posted THEN the account ID, balance and confirm fields are cleared and the screen shows, in green, 'Payment successful. Your Transaction ID is 0000000000000101.' (APPA-C26-AC-10; APPA-BR-199)
