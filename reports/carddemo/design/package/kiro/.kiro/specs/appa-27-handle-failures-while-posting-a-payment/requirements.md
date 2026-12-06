# Requirements: Handle failures while posting a payment (APPA-C27)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Reports what went wrong when a confirmed bill payment cannot be posted cleanly: a missing or unreadable card link for the account, a payment transaction that cannot be recorded, or a balance that cannot be saved. Operations users rely on these messages to know when the payment record and the account balance may not agree, so no failure may pass silently.

**User story:** As an operations user, I want failures during payment posting to be reported with clear messages, so that I know when the payment transaction and the account balance may not agree.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C27-N-01**: The system shall tell the user when the card linked to the paying account cannot be found ('Account ID NOT found...') or cannot be looked up ('Unable to lookup XREF AIX file...'), pointing them at the account ID. (restates APPA-REQ-F-158, APPA-REQ-F-159)
- **APPA-C27-N-02**: The system shall report each failure met while posting a payment, whether in finding the card link or the last transaction ID, in recording the payment transaction ('Tran ID already exist...', 'Unable to Add Bill pay Transaction...') or in saving the reduced balance ('Unable to Update Account...' or 'Account ID NOT found...'), so that users know when the payment record and the account balance may not agree. (restates APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162)

## Requirements

### Requirement 1: APPA-REQ-F-158 (error handling)

**Business need (APPA-C27-N-01):** The system shall tell the user when the card linked to the paying account cannot be found ('Account ID NOT found...') or cannot be looked up ('Unable to lookup XREF AIX file...'), pointing them at the account ID.

**As built today:** If no card cross-reference exists for the account during a confirmed payment, then the system shall flag an error with the message 'Account ID NOT found...' and place the cursor on the account ID field.

#### Acceptance criteria

1. If no card cross-reference exists for the account during a confirmed payment, then the system shall flag an error with the message 'Account ID NOT found...' and place the cursor on the account ID field. (rules APPA-BR-200)
2. GIVEN Account ID: 00000000099; Cross-reference record: none; Confirm: 'Y' WHEN the Bill Payment function processes these inputs THEN The message 'Account ID NOT found...' is set on the screen. (APPA-C27-AC-01; APPA-BR-200) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-159 (error handling)

**Business need (APPA-C27-N-01):** The system shall tell the user when the card linked to the paying account cannot be found ('Account ID NOT found...') or cannot be looked up ('Unable to lookup XREF AIX file...'), pointing them at the account ID.

**As built today:** If the card cross-reference lookup fails for any other reason, then the system shall flag an error with the message 'Unable to lookup XREF AIX file...' and place the cursor on the account ID field.

#### Acceptance criteria

1. If the card cross-reference lookup fails for any other reason, then the system shall flag an error with the message 'Unable to lookup XREF AIX file...' and place the cursor on the account ID field. (rules APPA-BR-201)
2. GIVEN Cross-reference file: unavailable; Confirm: 'Y' WHEN the Bill Payment function processes these inputs THEN The message 'Unable to lookup XREF AIX file...' is set on the screen. (APPA-C27-AC-02; APPA-BR-201) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-160 (error handling)

**Business need (APPA-C27-N-02):** The system shall report each failure met while posting a payment, whether in finding the card link or the last transaction ID, in recording the payment transaction ('Tran ID already exist...', 'Unable to Add Bill pay Transaction...') or in saving the reduced balance ('Unable to Update Account...' or 'Account ID NOT found...'), so that users know when the payment record and the account balance may not agree.

**As built today:** If the card cross-reference lookup or the transaction file browse fails, then the system shall flag the error message but still go on to write the payment transaction and reduce the balance.

#### Acceptance criteria

1. If the card cross-reference lookup or the transaction file browse fails, then the system shall flag the error message but still go on to write the payment transaction and reduce the balance. (rules APPA-BR-202)
2. GIVEN Cross-reference lookup: 'Unable to lookup XREF AIX file...'; Current balance: 1250.75 WHEN the Bill Payment screen processes these inputs THEN The transaction write is still attempted and the balance is still reduced to 0.00 (APPA-C27-AC-03; APPA-BR-202)

### Requirement 4: APPA-REQ-F-161 (error handling)

**Business need (APPA-C27-N-02):** The system shall report each failure met while posting a payment, whether in finding the card link or the last transaction ID, in recording the payment transaction ('Tran ID already exist...', 'Unable to Add Bill pay Transaction...') or in saving the reduced balance ('Unable to Update Account...' or 'Account ID NOT found...'), so that users know when the payment record and the account balance may not agree.

**As built today:** If writing the payment transaction fails ('Tran ID already exist...' or 'Unable to Add Bill pay Transaction...'), then the system shall still reduce the account balance by the payment amount and save the account, although no payment transaction was recorded.

#### Acceptance criteria

1. If writing the payment transaction fails ('Tran ID already exist...' or 'Unable to Add Bill pay Transaction...'), then the system shall still reduce the account balance by the payment amount and save the account, although no payment transaction was recorded. (rules APPA-BR-203)
2. GIVEN Current balance: 1250.75; Transaction write result: duplicate key WHEN the Bill Payment screen processes these inputs THEN 'Tran ID already exist...' is raised, yet the balance is rewritten as 0.00 (APPA-C27-AC-04; APPA-BR-203)

### Requirement 5: APPA-REQ-F-162 (error handling)

**Business need (APPA-C27-N-02):** The system shall report each failure met while posting a payment, whether in finding the card link or the last transaction ID, in recording the payment transaction ('Tran ID already exist...', 'Unable to Add Bill pay Transaction...') or in saving the reduced balance ('Unable to Update Account...' or 'Account ID NOT found...'), so that users know when the payment record and the account balance may not agree.

**As built today:** If saving the reduced account balance fails, then the system shall show 'Unable to Update Account...' (or 'Account ID NOT found...') while the payment transaction already written stays on file.

#### Acceptance criteria

1. If saving the reduced account balance fails, then the system shall show 'Unable to Update Account...' (or 'Account ID NOT found...') while the payment transaction already written stays on file. (rules APPA-BR-204)
2. GIVEN Transaction write result: successful; Account rewrite result: error WHEN the Bill Payment screen processes these inputs THEN 'Unable to Update Account...' is shown; the payment transaction remains recorded (APPA-C27-AC-05; APPA-BR-204)
