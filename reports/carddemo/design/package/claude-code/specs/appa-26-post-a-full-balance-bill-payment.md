# Post a full-balance bill payment (APPA-C26)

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

## Screens and components

### Pay balance (S-BILL-PAYMENT)

Pay an account's full current balance: find the account, see the balance, confirm in a dialog instead of typing Y or N.

Prototype: `ui-reference/index.html#/S-BILL-PAYMENT`. Replaces the legacy screens COBIL0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Pay the balance now? | dialog | Account ID and the amount that will be paid (the full current balance) | Only Pay or Cancel can be chosen, so 'Invalid value. Valid values are (Y/N)...' cannot arise |  | APPA-REQ-F-152 |
| Pay | button | Records the payment transaction (next transaction ID, card from the cross-reference) and reduces the balance |  |  | APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156 |
| Payment result | message | Success: 'Payment successful. Your Transaction ID is <id>.' Errors: 'Unable to lookup Account...', 'Unable to lookup XREF AIX file...', 'Tran ID already exist...', 'Unable to Add Bill pay Transaction...', 'Unable to Update Account...' |  |  | APPA-REQ-F-157 |

Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).

## Data models

#### CVACT01Y

File record of COBIL00C. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

#### CVACT03Y

File record of COBIL00C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA05Y

File record of COBIL00C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |

- COCOM01Y (working storage of COBIL00C): see data-contracts.md.
- COTTL01Y (working storage of COBIL00C): see data-contracts.md.
- CSDAT01Y (working storage of COBIL00C): see data-contracts.md.
- CSMSG01Y (working storage of COBIL00C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- APPA-BR-192: Account ID = 00000012345; Current balance = 1,250.75; Confirm = 'Y' → A payment transaction of 1,250.75 described 'BILL PAYMENT - ONLINE' is written and the account balance is rewritten as 0.00.
- APPA-BR-193: Account ID = 00000000001; Confirm = 'Y'; ACCT-CURR-BAL = 250.00; Highest existing TRAN-ID = 0000000000000100 → A transaction 0000000000000101 is written with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount 250.00, merchant 999999999 'BILL PAYMENT', city and zip 'N/A', and original and processed timestamps set to now
- APPA-BR-193: Account ID = 00000000001; Confirm = blank; ACCT-CURR-BAL = 250.00 → No transaction is written; the screen shows 'Confirm to make a bill payment...'
- APPA-BR-194: Current balance = 1250.75; Confirm = Y → A transaction of 1250.75 'BILL PAYMENT - ONLINE' is written and the account balance becomes 0.00
- APPA-BR-195: Highest transaction ID on file = 0000000000004521; Confirm = Y → The payment transaction is written with ID 0000000000004522
- APPA-BR-196: Transaction file = no earlier transactions (end of file reached); Confirm = 'Y' → The payment is written with transaction ID 0000000000000001.
- APPA-BR-196: Last transaction ID on file = 0000000000000457; Confirm = 'Y' → The payment is written with transaction ID 0000000000000458.
- APPA-BR-197: Account ID = 00000000001; Cross-reference card for account = 4111111111111111; Confirm = 'Y' → The payment transaction is written with card number 4111111111111111.
- APPA-BR-198: Account ID = 00000012345; Card linked in cross-reference = 4111111111111111; Confirm = Y → The payment transaction carries card number 4111111111111111

## Decision tables

None.

## Design notes

- APPA-BR-197: The payment needs a keyed lookup from account ID to the card number linked to that account (the card-account link looked up by account rather than by card), so the card number can be stamped on the payment transaction; an index or query on account ID in the card-account link store serves this.

## Open questions

- SME-086: What format and length must the transaction number generated for a bill payment have? (Data architecture team) On APPA-BR-193, APPA-BR-196, APPA-BR-197, APPA-BR-195, APPA-BR-198, APPA-BR-199, APPA-BR-194.
- SME-087: A new bill payment's transaction number is the latest transaction number plus one. Must the new system guarantee that two payments made at the same time cannot get the same number? (Payments architecture team) On APPA-BR-193, APPA-BR-196, APPA-BR-197, APPA-BR-195, APPA-BR-198, APPA-BR-199, APPA-BR-194.
- SME-088: A bill payment records the transaction first and then reduces the account balance. If the balance update fails, must the transaction be undone, so that both are saved together or neither is? Does this order match how payments should be posted? (Payments business owner) On APPA-BR-193, APPA-BR-196, APPA-BR-197, APPA-BR-195, APPA-BR-198, APPA-BR-199, APPA-BR-194.
- SME-089: If the card lookup for the account fails during a bill payment, should the payment be stopped and not recorded? (Business analyst, payments) On APPA-BR-193, APPA-BR-196, APPA-BR-197, APPA-BR-195, APPA-BR-198, APPA-BR-199, APPA-BR-194.
- DEF-058: Is this intended? After the cross-reference read, transaction browse or transaction write fails, the error flag is set but never re-checked, so the program still writes the transaction and/or reduces and saves the balance; a failed write leaves the balance reduced with no payment record, and a failed balance update leaves a payment record with the balance unchanged. (Subject-matter expert) On APPA-BR-194.
- DEF-103: Is this intended? After a failed cross-reference lookup (and likewise after a failed transaction browse), the error flag is set but not checked again. The payment code still runs: it writes a payment transaction (with no card number when none was found), reduces the balance to zero, rewrites the account, and the 'Payment successful.' screen replaces the error message. (Subject-matter expert) On APPA-BR-197.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).
