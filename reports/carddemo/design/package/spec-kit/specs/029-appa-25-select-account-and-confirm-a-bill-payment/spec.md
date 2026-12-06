# Feature specification: Select account and confirm a bill payment

**Feature:** APPA-C25 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C25)

As a cardholder, I want to enter my account ID, see my current balance and confirm the payment with Y or N, so that a payment is only made when I deliberately confirm it and there is something to pay.

Lets a cardholder pick their account, see the current balance and confirm a bill payment with Yes or No before anything is paid. It must never post a payment unless the user has explicitly confirmed it, the account exists and the balance is above zero.

**Acceptance scenarios:**

1. **Given** Account ID: (blank), **when** the Bill Payment screen processes these inputs, **then** 'Acct ID can NOT be empty...' is shown and no payment is made (APPA-C25-AC-01)
2. **Given** Account ID: 99999999999 (not on file); Confirm: (blank), **when** the Bill Payment screen processes these inputs, **then** 'Account ID NOT found...' is shown and no payment is made (APPA-C25-AC-02)
3. **Given** Account ID: 00000012345; Account file read result: file closed / other error, **when** the Bill Payment screen processes these inputs, **then** 'Unable to lookup Account...' is shown and no payment is made (APPA-C25-AC-03)
4. **Given** Account ID: 00000000001; ACCT-CURR-BAL: 0.00, **when** the Bill Payment Validation processes these inputs, **then** No payment is made; the screen shows 'You have nothing to pay...' with the cursor on Account ID (APPA-C25-AC-04)
5. **Given** Account ID: 00000000001; ACCT-CURR-BAL: -25.00, **when** the Bill Payment Validation processes these inputs, **then** No payment is made; the screen shows 'You have nothing to pay...' (APPA-C25-AC-05)
6. **Given** Account ID: 00000000001; ACCT-CURR-BAL: 150.00, **when** the Bill Payment Validation processes these inputs, **then** No error; the balance is shown and the payment can be confirmed (APPA-C25-AC-06)
7. **Given** Account ID: 00000012345; Current balance: 0.00; Confirm: Y, **when** the Bill Payment screen processes these inputs, **then** 'You have nothing to pay...' is shown; no payment (APPA-C25-AC-07)
8. **Given** Account ID: 00000012345; Current balance: 1250.75; Confirm: (blank), **when** the Bill Payment screen processes these inputs, **then** Balance 1250.75 is shown with 'Confirm to make a bill payment...'; nothing posted (APPA-C25-AC-08)
9. **Given** Account ID: 00000012345; Current balance: 1250.75; Confirm: y, **when** the Bill Payment screen processes these inputs, **then** The payment is posted (APPA-C25-AC-09)
10. **Given** Account ID: 00000012345; Confirm: N, **when** the Bill Payment screen processes these inputs, **then** Screen is cleared; no payment (APPA-C25-AC-10)
11. **Given** Account ID: 00000012345; Confirm: X, **when** the Bill Payment screen processes these inputs, **then** 'Invalid value. Valid values are (Y/N)...' is shown; no payment (APPA-C25-AC-11)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C25-N-01**: The system shall require an account ID before it does anything else with a bill payment, and shall reply 'Acct ID can NOT be empty...' when none is given. (restates APPA-REQ-F-144)
- **APPA-C25-N-02**: The system shall make no payment for an account it cannot find, showing 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason, and shall log that failure for support. (restates APPA-REQ-F-145, APPA-REQ-F-146)
- **APPA-C25-N-03**: The system shall refuse a payment when the account's current balance is zero or less, showing 'You have nothing to pay...' and posting nothing. (restates APPA-REQ-F-147)
- **APPA-C25-N-04**: The system shall show the account's current balance and ask 'Confirm to make a bill payment...', and shall post the payment only when the user answers Yes ('Y' or 'y') for an account with a balance above zero. (restates APPA-REQ-F-148, APPA-REQ-F-149)
- **APPA-C25-N-05**: The system shall let the user decline with No ('N' or 'n'), clearing the account, balance and confirmation and posting nothing. (restates APPA-REQ-F-150)
- **APPA-C25-N-06**: The system shall accept only Yes or No as a confirmation answer, showing 'Invalid value. Valid values are (Y/N)...' and posting nothing for any other value. (restates APPA-REQ-F-151)

## Requirements

### Functional requirements

- **APPA-REQ-F-144** (business rule): The system shall require an account ID before it does anything else with a bill payment, and shall reply 'Acct ID can NOT be empty...' when none is given. *As built today:* If Enter is pressed with the account ID blank, then the system shall show 'Acct ID can NOT be empty...', put the cursor on the account ID and process nothing further. Rules: APPA-BR-183.
- **APPA-REQ-F-145** (business rule): The system shall make no payment for an account it cannot find, showing 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason, and shall log that failure for support. *As built today:* If the account is looked up (Confirm is 'Y', 'y' or blank) and the account ID is not on the account file, then the system shall show 'Account ID NOT found...' with the cursor on the account ID and make no payment. Rules: APPA-BR-184.
- **APPA-REQ-F-146** (error handling): The system shall make no payment for an account it cannot find, showing 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason, and shall log that failure for support. *As built today:* If the account file read fails for any other reason, then the system shall show 'Unable to lookup Account...' with the cursor on the account ID, log the response codes, and make no payment. Rules: APPA-BR-185.
- **APPA-REQ-F-147** (business rule): The system shall refuse a payment when the account's current balance is zero or less, showing 'You have nothing to pay...' and posting nothing. *As built today:* If an account ID was entered and the account's current balance is zero or less (Confirm blank, 'Y' or 'y'), then the system shall flag an error and show 'You have nothing to pay...' with the cursor on the account ID and post nothing. Rules: APPA-BR-186, APPA-BR-187.
- **APPA-REQ-F-148** (formatting): The system shall show the account's current balance and ask 'Confirm to make a bill payment...', and shall post the payment only when the user answers Yes ('Y' or 'y') for an account with a balance above zero. *As built today:* When a valid account with a balance above zero is entered and Confirm is blank, the system shall show the account's current balance and the message 'Confirm to make a bill payment...' with the cursor on Confirm, and post nothing. Rules: APPA-BR-188.
- **APPA-REQ-F-149** (business rule): The system shall show the account's current balance and ask 'Confirm to make a bill payment...', and shall post the payment only when the user answers Yes ('Y' or 'y') for an account with a balance above zero. *As built today:* When Confirm is 'Y' or 'y' and the account is found with a balance above zero, the system shall post the bill payment. Rules: APPA-BR-189.
- **APPA-REQ-F-150** (business rule): The system shall let the user decline with No ('N' or 'n'), clearing the account, balance and confirmation and posting nothing. *As built today:* When Confirm is 'N' or 'n', the system shall clear the account ID, balance and confirm fields and post nothing. Rules: APPA-BR-190.
- **APPA-REQ-F-151** (business rule): The system shall accept only Yes or No as a confirmation answer, showing 'Invalid value. Valid values are (Y/N)...' and posting nothing for any other value. *As built today:* If Confirm holds any value other than 'Y', 'y', 'N', 'n' or blank, then the system shall show 'Invalid value. Valid values are (Y/N)...' with the cursor on Confirm and post nothing. Rules: APPA-BR-191.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-183 | Require account ID for payment | business rule | WHEN Enter is pressed with the account ID blank, THE Bill Payment screen SHALL show 'Acct ID can NOT be empty...', put the cursor on the account ID and process nothing further. | high | app/cbl/COBIL00C.cbl:154-171, app/cbl/COBIL00C.cbl:173-184, app/cbl/COBIL00C.cbl:197-208, app/cbl/COBIL00C.cbl:343-372 |
| APPA-BR-184 | Retrieve account for payment | business rule | WHEN the account is looked up (Confirm is 'Y', 'y' or blank) and the account ID is not on the account file, THE Bill Payment screen SHALL show 'Account ID NOT found...' with the cursor on the account ID and make no payment. | high | app/cbl/COBIL00C.cbl:154-171, app/cbl/COBIL00C.cbl:173-184, app/cbl/COBIL00C.cbl:197-208, app/cbl/COBIL00C.cbl:343-372 |
| APPA-BR-185 | Retrieve account for payment | error handling | WHEN the account file read fails for any other reason, THE Bill Payment screen SHALL show 'Unable to lookup Account...' with the cursor on the account ID, log the response codes, and make no payment. | high | app/cbl/COBIL00C.cbl:154-171, app/cbl/COBIL00C.cbl:173-184, app/cbl/COBIL00C.cbl:197-208, app/cbl/COBIL00C.cbl:343-372 |
| APPA-BR-186 | Refuse payment with no balance due | business rule | IF the account's current balance (`ACCT-CURR-BAL`) is zero or less and an account ID was entered, THEN THE Bill Payment Validation SHALL flag an error and display 'You have nothing to pay...' | medium | app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:197-206 |
| APPA-BR-187 | Two-step confirmation before a bill payment is posted | business rule | WHEN the account's current balance is zero or less (Confirm blank, 'Y' or 'y'), THE Bill Payment screen SHALL show 'You have nothing to pay...' with the cursor on the account ID and post nothing. | high | app/cbl/COBIL00C.cbl:169-195, app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:236-242, app/cbl/COBIL00C.cbl:552-566 |
| APPA-BR-188 | Interpret payment confirmation entry | formatting | WHEN a valid account with a balance above zero is entered and Confirm is blank, THE Bill Payment screen SHALL show the account's current balance and the message 'Confirm to make a bill payment...' with the cursor on Confirm, and post nothing. | high | app/cbl/COBIL00C.cbl:169-195, app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:236-242, app/cbl/COBIL00C.cbl:552-566 |
| APPA-BR-189 | Interpret payment confirmation entry | business rule | WHEN Confirm is 'Y' or 'y' and the account is found with a balance above zero, THE Bill Payment screen SHALL post the bill payment. | high | app/cbl/COBIL00C.cbl:169-195, app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:236-242, app/cbl/COBIL00C.cbl:552-566 |
| APPA-BR-190 | Interpret payment confirmation entry | business rule | WHEN Confirm is 'N' or 'n', THE Bill Payment screen SHALL clear the account ID, balance and confirm fields and post nothing. | high | app/cbl/COBIL00C.cbl:169-195, app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:236-242, app/cbl/COBIL00C.cbl:552-566 |
| APPA-BR-191 | Interpret payment confirmation entry | business rule | WHEN Confirm holds any value other than 'Y', 'y', 'N', 'n' or blank, THE Bill Payment screen SHALL show 'Invalid value. Valid values are (Y/N)...' with the cursor on Confirm and post nothing. | high | app/cbl/COBIL00C.cbl:169-195, app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:236-242, app/cbl/COBIL00C.cbl:552-566 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-086: What format and length must the transaction number generated for a bill payment have? (Data architecture team) On APPA-BR-186, APPA-BR-183, APPA-BR-185, APPA-BR-188, APPA-BR-191.
- SME-087: A new bill payment's transaction number is the latest transaction number plus one. Must the new system guarantee that two payments made at the same time cannot get the same number? (Payments architecture team) On APPA-BR-186, APPA-BR-183, APPA-BR-185, APPA-BR-188, APPA-BR-191.
- SME-088: A bill payment records the transaction first and then reduces the account balance. If the balance update fails, must the transaction be undone, so that both are saved together or neither is? Does this order match how payments should be posted? (Payments business owner) On APPA-BR-186, APPA-BR-183, APPA-BR-185, APPA-BR-188, APPA-BR-191.
- SME-089: If the card lookup for the account fails during a bill payment, should the payment be stopped and not recorded? (Business analyst, payments) On APPA-BR-186, APPA-BR-183, APPA-BR-185, APPA-BR-188, APPA-BR-191.

### Decision table gaps

None.
