# Handle failures while posting a payment (APPA-C27)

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

## Screens and components

### Pay balance (S-BILL-PAYMENT)

Pay an account's full current balance: find the account, see the balance, confirm in a dialog instead of typing Y or N.

Prototype: `ui-reference/index.html#/S-BILL-PAYMENT`. Replaces the legacy screens COBIL0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Payment result | message | Success: 'Payment successful. Your Transaction ID is <id>.' Errors: 'Unable to lookup Account...', 'Unable to lookup XREF AIX file...', 'Tran ID already exist...', 'Unable to Add Bill pay Transaction...', 'Unable to Update Account...' |  |  | APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162 |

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
| APPA-BR-200 | Retrieve card cross-reference for account | error handling | WHEN no card cross-reference exists for the account during a confirmed payment, THE Bill Payment function SHALL flag an error with the message 'Account ID NOT found...' and place the cursor on the account ID field. | medium | app/cbl/COBIL00C.cbl:170-171, app/cbl/COBIL00C.cbl:210-211, app/cbl/COBIL00C.cbl:225, app/cbl/COBIL00C.cbl:408-436 |
| APPA-BR-201 | Retrieve card cross-reference for account | error handling | WHEN the card cross-reference lookup fails for any other reason, THE Bill Payment function SHALL flag an error with the message 'Unable to lookup XREF AIX file...' and place the cursor on the account ID field. | medium | app/cbl/COBIL00C.cbl:170-171, app/cbl/COBIL00C.cbl:210-211, app/cbl/COBIL00C.cbl:225, app/cbl/COBIL00C.cbl:408-436 |
| APPA-BR-202 | Payment posting sequence: write transaction, then reduce balance | error handling | WHEN the card cross-reference lookup or the transaction file browse fails, THE Bill Payment screen SHALL flag the error message but still go on to write the payment transaction and reduce the balance. | high | app/cbl/COBIL00C.cbl:208-235, app/cbl/COBIL00C.cbl:377-403, app/cbl/COBIL00C.cbl:408-436, app/cbl/COBIL00C.cbl:441-496 |
| APPA-BR-203 | Payment posting sequence: write transaction, then reduce balance | error handling | WHEN writing the payment transaction fails ('Tran ID already exist...' or 'Unable to Add Bill pay Transaction...'), THE Bill Payment screen SHALL still reduce the account balance by the payment amount and save the account, although no payment transaction was recorded. | high | app/cbl/COBIL00C.cbl:208-235, app/cbl/COBIL00C.cbl:377-403, app/cbl/COBIL00C.cbl:408-436, app/cbl/COBIL00C.cbl:441-496 |
| APPA-BR-204 | Payment posting sequence: write transaction, then reduce balance | error handling | WHEN saving the reduced account balance fails, THE Bill Payment screen SHALL show 'Unable to Update Account...' (or 'Account ID NOT found...') while the payment transaction already written stays on file. | high | app/cbl/COBIL00C.cbl:208-235, app/cbl/COBIL00C.cbl:377-403, app/cbl/COBIL00C.cbl:408-436, app/cbl/COBIL00C.cbl:441-496 |

### Worked examples

- APPA-BR-200: Account ID = 00000000099; Cross-reference record = none; Confirm = 'Y' → The message 'Account ID NOT found...' is set on the screen.
- APPA-BR-201: Cross-reference file = unavailable; Confirm = 'Y' → The message 'Unable to lookup XREF AIX file...' is set on the screen.
- APPA-BR-202: Cross-reference lookup = 'Unable to lookup XREF AIX file...'; Current balance = 1250.75 → The transaction write is still attempted and the balance is still reduced to 0.00
- APPA-BR-203: Current balance = 1250.75; Transaction write result = duplicate key → 'Tran ID already exist...' is raised, yet the balance is rewritten as 0.00
- APPA-BR-204: Transaction write result = successful; Account rewrite result = error → 'Unable to Update Account...' is shown; the payment transaction remains recorded

## Decision tables

#### Payment posting outcomes by step result

| Card cross-reference lookup | Transaction file browse | Payment transaction write | Account save | Result | Rule |
|---|---|---|---|---|---|
| found | succeeds | succeeds | succeeds | Fields cleared, green 'Payment successful. Your Transaction ID is <new ID>.' |  |
| no record for account | any | attempted | attempted | Flag 'Account ID NOT found...', still write transaction and reduce balance | APPA-BR-202 |
| fails for other reason | any | attempted | attempted | Flag 'Unable to lookup XREF AIX file...', still write transaction and reduce balance | APPA-BR-202 |
| any | fails | attempted | attempted | Flag error, still write transaction and reduce balance | APPA-BR-202 |
| any | any | fails | succeeds | 'Tran ID already exist...' or 'Unable to Add Bill pay Transaction...'; balance still reduced and account saved, no transaction recorded | APPA-BR-203 |
| any | any | succeeds | fails | 'Unable to Update Account...' (or 'Account ID NOT found...'); written transaction stays on file | APPA-BR-204 |
| no record or fails | any | succeeds | succeeds | **Gap:** No rule says whether the green success message replaces the earlier cross-reference error, or what card number the transaction carries. | |
| any | fails | succeeds | succeeds | **Gap:** No rule says which transaction ID is used when the browse fails, nor which message the user finally sees. | |
| any | any | fails | fails | **Gap:** No rule says which message is shown when both the transaction write and the account save fail. | |


## Design notes

None.

## Open questions

- SME-086: What format and length must the transaction number generated for a bill payment have? (Data architecture team) On APPA-BR-201.
- SME-087: A new bill payment's transaction number is the latest transaction number plus one. Must the new system guarantee that two payments made at the same time cannot get the same number? (Payments architecture team) On APPA-BR-201.
- SME-088: A bill payment records the transaction first and then reduces the account balance. If the balance update fails, must the transaction be undone, so that both are saved together or neither is? Does this order match how payments should be posted? (Payments business owner) On APPA-BR-201, APPA-BR-204.
- SME-089: If the card lookup for the account fails during a bill payment, should the payment be stopped and not recorded? (Business analyst, payments) On APPA-BR-201.
- DEF-058: Is this intended? After the cross-reference read, transaction browse or transaction write fails, the error flag is set but never re-checked, so the program still writes the transaction and/or reduces and saves the balance; a failed write leaves the balance reduced with no payment record, and a failed balance update leaves a payment record with the balance unchanged. (Subject-matter expert) On APPA-BR-204.
- DEF-103: Is this intended? After a failed cross-reference lookup (and likewise after a failed transaction browse), the error flag is set but not checked again. The payment code still runs: it writes a payment transaction (with no card number when none was found), reduces the balance to zero, rewrites the account, and the 'Payment successful.' screen replaces the error message. (Subject-matter expert) On APPA-BR-201.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).
