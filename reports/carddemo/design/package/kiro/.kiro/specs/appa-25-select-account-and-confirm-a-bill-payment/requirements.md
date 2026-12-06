# Requirements: Select account and confirm a bill payment (APPA-C25)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Lets a cardholder pick their account, see the current balance and confirm a bill payment with Yes or No before anything is paid. It must never post a payment unless the user has explicitly confirmed it, the account exists and the balance is above zero.

**User story:** As a cardholder, I want to enter my account ID, see my current balance and confirm the payment with Y or N, so that a payment is only made when I deliberately confirm it and there is something to pay.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C25-N-01**: The system shall require an account ID before it does anything else with a bill payment, and shall reply 'Acct ID can NOT be empty...' when none is given. (restates APPA-REQ-F-144)
- **APPA-C25-N-02**: The system shall make no payment for an account it cannot find, showing 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason, and shall log that failure for support. (restates APPA-REQ-F-145, APPA-REQ-F-146)
- **APPA-C25-N-03**: The system shall refuse a payment when the account's current balance is zero or less, showing 'You have nothing to pay...' and posting nothing. (restates APPA-REQ-F-147)
- **APPA-C25-N-04**: The system shall show the account's current balance and ask 'Confirm to make a bill payment...', and shall post the payment only when the user answers Yes ('Y' or 'y') for an account with a balance above zero. (restates APPA-REQ-F-148, APPA-REQ-F-149)
- **APPA-C25-N-05**: The system shall let the user decline with No ('N' or 'n'), clearing the account, balance and confirmation and posting nothing. (restates APPA-REQ-F-150)
- **APPA-C25-N-06**: The system shall accept only Yes or No as a confirmation answer, showing 'Invalid value. Valid values are (Y/N)...' and posting nothing for any other value. (restates APPA-REQ-F-151)

## Requirements

### Requirement 1: APPA-REQ-F-144 (business rule)

**Business need (APPA-C25-N-01):** The system shall require an account ID before it does anything else with a bill payment, and shall reply 'Acct ID can NOT be empty...' when none is given.

**As built today:** If Enter is pressed with the account ID blank, then the system shall show 'Acct ID can NOT be empty...', put the cursor on the account ID and process nothing further.

#### Acceptance criteria

1. If Enter is pressed with the account ID blank, then the system shall show 'Acct ID can NOT be empty...', put the cursor on the account ID and process nothing further. (rules APPA-BR-183)
2. GIVEN Account ID: (blank) WHEN the Bill Payment screen processes these inputs THEN 'Acct ID can NOT be empty...' is shown and no payment is made (APPA-C25-AC-01; APPA-BR-183) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-145 (business rule)

**Business need (APPA-C25-N-02):** The system shall make no payment for an account it cannot find, showing 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason, and shall log that failure for support.

**As built today:** If the account is looked up (Confirm is 'Y', 'y' or blank) and the account ID is not on the account file, then the system shall show 'Account ID NOT found...' with the cursor on the account ID and make no payment.

#### Acceptance criteria

1. If the account is looked up (Confirm is 'Y', 'y' or blank) and the account ID is not on the account file, then the system shall show 'Account ID NOT found...' with the cursor on the account ID and make no payment. (rules APPA-BR-184)
2. GIVEN Account ID: 99999999999 (not on file); Confirm: (blank) WHEN the Bill Payment screen processes these inputs THEN 'Account ID NOT found...' is shown and no payment is made (APPA-C25-AC-02; APPA-BR-184) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-146 (error handling)

**Business need (APPA-C25-N-02):** The system shall make no payment for an account it cannot find, showing 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason, and shall log that failure for support.

**As built today:** If the account file read fails for any other reason, then the system shall show 'Unable to lookup Account...' with the cursor on the account ID, log the response codes, and make no payment.

#### Acceptance criteria

1. If the account file read fails for any other reason, then the system shall show 'Unable to lookup Account...' with the cursor on the account ID, log the response codes, and make no payment. (rules APPA-BR-185)
2. GIVEN Account ID: 00000012345; Account file read result: file closed / other error WHEN the Bill Payment screen processes these inputs THEN 'Unable to lookup Account...' is shown and no payment is made (APPA-C25-AC-03; APPA-BR-185) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: APPA-REQ-F-147 (business rule)

**Business need (APPA-C25-N-03):** The system shall refuse a payment when the account's current balance is zero or less, showing 'You have nothing to pay...' and posting nothing.

**As built today:** If an account ID was entered and the account's current balance is zero or less (Confirm blank, 'Y' or 'y'), then the system shall flag an error and show 'You have nothing to pay...' with the cursor on the account ID and post nothing.

#### Acceptance criteria

1. If an account ID was entered and the account's current balance is zero or less (Confirm blank, 'Y' or 'y'), then the system shall flag an error and show 'You have nothing to pay...' with the cursor on the account ID and post nothing. (rules APPA-BR-186, APPA-BR-187)
2. GIVEN Account ID: 00000000001; ACCT-CURR-BAL: 0.00 WHEN the Bill Payment Validation processes these inputs THEN No payment is made; the screen shows 'You have nothing to pay...' with the cursor on Account ID (APPA-C25-AC-04; APPA-BR-186)
3. GIVEN Account ID: 00000000001; ACCT-CURR-BAL: -25.00 WHEN the Bill Payment Validation processes these inputs THEN No payment is made; the screen shows 'You have nothing to pay...' (APPA-C25-AC-05; APPA-BR-186)
4. GIVEN Account ID: 00000000001; ACCT-CURR-BAL: 150.00 WHEN the Bill Payment Validation processes these inputs THEN No error; the balance is shown and the payment can be confirmed (APPA-C25-AC-06; APPA-BR-186)
5. GIVEN Account ID: 00000012345; Current balance: 0.00; Confirm: Y WHEN the Bill Payment screen processes these inputs THEN 'You have nothing to pay...' is shown; no payment (APPA-C25-AC-07; APPA-BR-187) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: APPA-REQ-F-148 (formatting)

**Business need (APPA-C25-N-04):** The system shall show the account's current balance and ask 'Confirm to make a bill payment...', and shall post the payment only when the user answers Yes ('Y' or 'y') for an account with a balance above zero.

**As built today:** When a valid account with a balance above zero is entered and Confirm is blank, the system shall show the account's current balance and the message 'Confirm to make a bill payment...' with the cursor on Confirm, and post nothing.

#### Acceptance criteria

1. When a valid account with a balance above zero is entered and Confirm is blank, the system shall show the account's current balance and the message 'Confirm to make a bill payment...' with the cursor on Confirm, and post nothing. (rules APPA-BR-188)
2. GIVEN Account ID: 00000012345; Current balance: 1250.75; Confirm: (blank) WHEN the Bill Payment screen processes these inputs THEN Balance 1250.75 is shown with 'Confirm to make a bill payment...'; nothing posted (APPA-C25-AC-08; APPA-BR-188) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: APPA-REQ-F-149 (business rule)

**Business need (APPA-C25-N-04):** The system shall show the account's current balance and ask 'Confirm to make a bill payment...', and shall post the payment only when the user answers Yes ('Y' or 'y') for an account with a balance above zero.

**As built today:** When Confirm is 'Y' or 'y' and the account is found with a balance above zero, the system shall post the bill payment.

#### Acceptance criteria

1. When Confirm is 'Y' or 'y' and the account is found with a balance above zero, the system shall post the bill payment. (rules APPA-BR-189)
2. GIVEN Account ID: 00000012345; Current balance: 1250.75; Confirm: y WHEN the Bill Payment screen processes these inputs THEN The payment is posted (APPA-C25-AC-09; APPA-BR-189)

### Requirement 7: APPA-REQ-F-150 (business rule)

**Business need (APPA-C25-N-05):** The system shall let the user decline with No ('N' or 'n'), clearing the account, balance and confirmation and posting nothing.

**As built today:** When Confirm is 'N' or 'n', the system shall clear the account ID, balance and confirm fields and post nothing.

#### Acceptance criteria

1. When Confirm is 'N' or 'n', the system shall clear the account ID, balance and confirm fields and post nothing. (rules APPA-BR-190)
2. GIVEN Account ID: 00000012345; Confirm: N WHEN the Bill Payment screen processes these inputs THEN Screen is cleared; no payment (APPA-C25-AC-10; APPA-BR-190) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: APPA-REQ-F-151 (business rule)

**Business need (APPA-C25-N-06):** The system shall accept only Yes or No as a confirmation answer, showing 'Invalid value. Valid values are (Y/N)...' and posting nothing for any other value.

**As built today:** If Confirm holds any value other than 'Y', 'y', 'N', 'n' or blank, then the system shall show 'Invalid value. Valid values are (Y/N)...' with the cursor on Confirm and post nothing.

#### Acceptance criteria

1. If Confirm holds any value other than 'Y', 'y', 'N', 'n' or blank, then the system shall show 'Invalid value. Valid values are (Y/N)...' with the cursor on Confirm and post nothing. (rules APPA-BR-191)
2. GIVEN Account ID: 00000012345; Confirm: X WHEN the Bill Payment screen processes these inputs THEN 'Invalid value. Valid values are (Y/N)...' is shown; no payment (APPA-C25-AC-11; APPA-BR-191) *Legacy interaction: (Y/N), cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
