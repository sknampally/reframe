# Feature specification: Handle failures while posting a payment

**Feature:** APPA-C27 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C27)

As an operations user, I want failures during payment posting to be reported with clear messages, so that I know when the payment transaction and the account balance may not agree.

Reports what went wrong when a confirmed bill payment cannot be posted cleanly: a missing or unreadable card link for the account, a payment transaction that cannot be recorded, or a balance that cannot be saved. Operations users rely on these messages to know when the payment record and the account balance may not agree, so no failure may pass silently.

**Acceptance scenarios:**

1. **Given** Account ID: 00000000099; Cross-reference record: none; Confirm: 'Y', **when** the Bill Payment function processes these inputs, **then** The message 'Account ID NOT found...' is set on the screen. (APPA-C27-AC-01)
2. **Given** Cross-reference file: unavailable; Confirm: 'Y', **when** the Bill Payment function processes these inputs, **then** The message 'Unable to lookup XREF AIX file...' is set on the screen. (APPA-C27-AC-02)
3. **Given** Cross-reference lookup: 'Unable to lookup XREF AIX file...'; Current balance: 1250.75, **when** the Bill Payment screen processes these inputs, **then** The transaction write is still attempted and the balance is still reduced to 0.00 (APPA-C27-AC-03)
4. **Given** Current balance: 1250.75; Transaction write result: duplicate key, **when** the Bill Payment screen processes these inputs, **then** 'Tran ID already exist...' is raised, yet the balance is rewritten as 0.00 (APPA-C27-AC-04)
5. **Given** Transaction write result: successful; Account rewrite result: error, **when** the Bill Payment screen processes these inputs, **then** 'Unable to Update Account...' is shown; the payment transaction remains recorded (APPA-C27-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C27-N-01**: The system shall tell the user when the card linked to the paying account cannot be found ('Account ID NOT found...') or cannot be looked up ('Unable to lookup XREF AIX file...'), pointing them at the account ID. (restates APPA-REQ-F-158, APPA-REQ-F-159)
- **APPA-C27-N-02**: The system shall report each failure met while posting a payment, whether in finding the card link or the last transaction ID, in recording the payment transaction ('Tran ID already exist...', 'Unable to Add Bill pay Transaction...') or in saving the reduced balance ('Unable to Update Account...' or 'Account ID NOT found...'), so that users know when the payment record and the account balance may not agree. (restates APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162)

## Requirements

### Functional requirements

- **APPA-REQ-F-158** (error handling): The system shall tell the user when the card linked to the paying account cannot be found ('Account ID NOT found...') or cannot be looked up ('Unable to lookup XREF AIX file...'), pointing them at the account ID. *As built today:* If no card cross-reference exists for the account during a confirmed payment, then the system shall flag an error with the message 'Account ID NOT found...' and place the cursor on the account ID field. Rules: APPA-BR-200.
- **APPA-REQ-F-159** (error handling): The system shall tell the user when the card linked to the paying account cannot be found ('Account ID NOT found...') or cannot be looked up ('Unable to lookup XREF AIX file...'), pointing them at the account ID. *As built today:* If the card cross-reference lookup fails for any other reason, then the system shall flag an error with the message 'Unable to lookup XREF AIX file...' and place the cursor on the account ID field. Rules: APPA-BR-201.
- **APPA-REQ-F-160** (error handling): The system shall report each failure met while posting a payment, whether in finding the card link or the last transaction ID, in recording the payment transaction ('Tran ID already exist...', 'Unable to Add Bill pay Transaction...') or in saving the reduced balance ('Unable to Update Account...' or 'Account ID NOT found...'), so that users know when the payment record and the account balance may not agree. *As built today:* If the card cross-reference lookup or the transaction file browse fails, then the system shall flag the error message but still go on to write the payment transaction and reduce the balance. Rules: APPA-BR-202.
- **APPA-REQ-F-161** (error handling): The system shall report each failure met while posting a payment, whether in finding the card link or the last transaction ID, in recording the payment transaction ('Tran ID already exist...', 'Unable to Add Bill pay Transaction...') or in saving the reduced balance ('Unable to Update Account...' or 'Account ID NOT found...'), so that users know when the payment record and the account balance may not agree. *As built today:* If writing the payment transaction fails ('Tran ID already exist...' or 'Unable to Add Bill pay Transaction...'), then the system shall still reduce the account balance by the payment amount and save the account, although no payment transaction was recorded. Rules: APPA-BR-203.
- **APPA-REQ-F-162** (error handling): The system shall report each failure met while posting a payment, whether in finding the card link or the last transaction ID, in recording the payment transaction ('Tran ID already exist...', 'Unable to Add Bill pay Transaction...') or in saving the reduced balance ('Unable to Update Account...' or 'Account ID NOT found...'), so that users know when the payment record and the account balance may not agree. *As built today:* If saving the reduced account balance fails, then the system shall show 'Unable to Update Account...' (or 'Account ID NOT found...') while the payment transaction already written stays on file. Rules: APPA-BR-204.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-200 | Retrieve card cross-reference for account | error handling | WHEN no card cross-reference exists for the account during a confirmed payment, THE Bill Payment function SHALL flag an error with the message 'Account ID NOT found...' and place the cursor on the account ID field. | medium | app/cbl/COBIL00C.cbl:170-171, app/cbl/COBIL00C.cbl:210-211, app/cbl/COBIL00C.cbl:225, app/cbl/COBIL00C.cbl:408-436 |
| APPA-BR-201 | Retrieve card cross-reference for account | error handling | WHEN the card cross-reference lookup fails for any other reason, THE Bill Payment function SHALL flag an error with the message 'Unable to lookup XREF AIX file...' and place the cursor on the account ID field. | medium | app/cbl/COBIL00C.cbl:170-171, app/cbl/COBIL00C.cbl:210-211, app/cbl/COBIL00C.cbl:225, app/cbl/COBIL00C.cbl:408-436 |
| APPA-BR-202 | Payment posting sequence: write transaction, then reduce balance | error handling | WHEN the card cross-reference lookup or the transaction file browse fails, THE Bill Payment screen SHALL flag the error message but still go on to write the payment transaction and reduce the balance. | high | app/cbl/COBIL00C.cbl:208-235, app/cbl/COBIL00C.cbl:377-403, app/cbl/COBIL00C.cbl:408-436, app/cbl/COBIL00C.cbl:441-496 |
| APPA-BR-203 | Payment posting sequence: write transaction, then reduce balance | error handling | WHEN writing the payment transaction fails ('Tran ID already exist...' or 'Unable to Add Bill pay Transaction...'), THE Bill Payment screen SHALL still reduce the account balance by the payment amount and save the account, although no payment transaction was recorded. | high | app/cbl/COBIL00C.cbl:208-235, app/cbl/COBIL00C.cbl:377-403, app/cbl/COBIL00C.cbl:408-436, app/cbl/COBIL00C.cbl:441-496 |
| APPA-BR-204 | Payment posting sequence: write transaction, then reduce balance | error handling | WHEN saving the reduced account balance fails, THE Bill Payment screen SHALL show 'Unable to Update Account...' (or 'Account ID NOT found...') while the payment transaction already written stays on file. | high | app/cbl/COBIL00C.cbl:208-235, app/cbl/COBIL00C.cbl:377-403, app/cbl/COBIL00C.cbl:408-436, app/cbl/COBIL00C.cbl:441-496 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-086: What format and length must the transaction number generated for a bill payment have? (Data architecture team) On APPA-BR-201.
- SME-087: A new bill payment's transaction number is the latest transaction number plus one. Must the new system guarantee that two payments made at the same time cannot get the same number? (Payments architecture team) On APPA-BR-201.
- SME-088: A bill payment records the transaction first and then reduces the account balance. If the balance update fails, must the transaction be undone, so that both are saved together or neither is? Does this order match how payments should be posted? (Payments business owner) On APPA-BR-201, APPA-BR-204.
- SME-089: If the card lookup for the account fails during a bill payment, should the payment be stopped and not recorded? (Business analyst, payments) On APPA-BR-201.
- DEF-058: Is this intended? After the cross-reference read, transaction browse or transaction write fails, the error flag is set but never re-checked, so the program still writes the transaction and/or reduces and saves the balance; a failed write leaves the balance reduced with no payment record, and a failed balance update leaves a payment record with the balance unchanged. (Subject-matter expert) On APPA-BR-204.
- DEF-103: Is this intended? After a failed cross-reference lookup (and likewise after a failed transaction browse), the error flag is set but not checked again. The payment code still runs: it writes a payment transaction (with no card number when none was found), reduces the balance to zero, rewrites the account, and the 'Payment successful.' screen replaces the error message. (Subject-matter expert) On APPA-BR-201.

### Decision table gaps

- Payment posting outcomes by step result: No rule says whether the green success message replaces the earlier cross-reference error, or what card number the transaction carries.
- Payment posting outcomes by step result: No rule says which transaction ID is used when the browse fails, nor which message the user finally sees.
- Payment posting outcomes by step result: No rule says which message is shown when both the transaction write and the account save fail.
