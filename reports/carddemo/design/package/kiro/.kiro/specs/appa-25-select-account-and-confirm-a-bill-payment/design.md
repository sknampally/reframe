# Design: Select account and confirm a bill payment (APPA-C25)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets a cardholder pick their account, see the current balance and confirm a bill payment with Yes or No before anything is paid. It must never post a payment unless the user has explicitly confirmed it, the account exists and the balance is above zero.

Runs as online. Journeys: J04.

## Screens and components

### Pay balance (S-BILL-PAYMENT)

Pay an account's full current balance: find the account, see the balance, confirm in a dialog instead of typing Y or N.

Prototype: `ui-reference/index.html#/S-BILL-PAYMENT`. Replaces the legacy screens COBIL0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account ID | text | 11-digit account ID; prefilled when opened from the account view | Blank: 'Acct ID can NOT be empty...'; unknown: 'Account ID NOT found...' |  | APPA-REQ-F-144, APPA-REQ-F-145 |
| Current balance | display | Balance due with currency | Zero or less: 'You have nothing to pay...' and Pay is not offered |  | APPA-REQ-F-147, APPA-REQ-F-148 |
| Pay the balance now? | dialog | Account ID and the amount that will be paid (the full current balance) | Only Pay or Cancel can be chosen, so 'Invalid value. Valid values are (Y/N)...' cannot arise |  | APPA-REQ-F-151 |
| Pay | button | Records the payment transaction (next transaction ID, card from the cross-reference) and reduces the balance |  |  | APPA-REQ-F-149 |
| Cancel | button | Closes the dialog and pays nothing |  |  | APPA-REQ-F-150 |
| Payment result | message | Success: 'Payment successful. Your Transaction ID is <id>.' Errors: 'Unable to lookup Account...', 'Unable to lookup XREF AIX file...', 'Tran ID already exist...', 'Unable to Add Bill pay Transaction...', 'Unable to Update Account...' |  |  | APPA-REQ-F-146 |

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
| APPA-BR-183 | Require account ID for payment | business rule | WHEN Enter is pressed with the account ID blank, THE Bill Payment screen SHALL show 'Acct ID can NOT be empty...', put the cursor on the account ID and process nothing further. | high | app/cbl/COBIL00C.cbl:154-171, app/cbl/COBIL00C.cbl:173-184, app/cbl/COBIL00C.cbl:197-208, app/cbl/COBIL00C.cbl:343-372 |
| APPA-BR-184 | Retrieve account for payment | business rule | WHEN the account is looked up (Confirm is 'Y', 'y' or blank) and the account ID is not on the account file, THE Bill Payment screen SHALL show 'Account ID NOT found...' with the cursor on the account ID and make no payment. | high | app/cbl/COBIL00C.cbl:154-171, app/cbl/COBIL00C.cbl:173-184, app/cbl/COBIL00C.cbl:197-208, app/cbl/COBIL00C.cbl:343-372 |
| APPA-BR-185 | Retrieve account for payment | error handling | WHEN the account file read fails for any other reason, THE Bill Payment screen SHALL show 'Unable to lookup Account...' with the cursor on the account ID, log the response codes, and make no payment. | high | app/cbl/COBIL00C.cbl:154-171, app/cbl/COBIL00C.cbl:173-184, app/cbl/COBIL00C.cbl:197-208, app/cbl/COBIL00C.cbl:343-372 |
| APPA-BR-186 | Refuse payment with no balance due | business rule | IF the account's current balance (`ACCT-CURR-BAL`) is zero or less and an account ID was entered, THEN THE Bill Payment Validation SHALL flag an error and display 'You have nothing to pay...' | medium | app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:197-206 |
| APPA-BR-187 | Two-step confirmation before a bill payment is posted | business rule | WHEN the account's current balance is zero or less (Confirm blank, 'Y' or 'y'), THE Bill Payment screen SHALL show 'You have nothing to pay...' with the cursor on the account ID and post nothing. | high | app/cbl/COBIL00C.cbl:169-195, app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:236-242, app/cbl/COBIL00C.cbl:552-566 |
| APPA-BR-188 | Interpret payment confirmation entry | formatting | WHEN a valid account with a balance above zero is entered and Confirm is blank, THE Bill Payment screen SHALL show the account's current balance and the message 'Confirm to make a bill payment...' with the cursor on Confirm, and post nothing. | high | app/cbl/COBIL00C.cbl:169-195, app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:236-242, app/cbl/COBIL00C.cbl:552-566 |
| APPA-BR-189 | Interpret payment confirmation entry | business rule | WHEN Confirm is 'Y' or 'y' and the account is found with a balance above zero, THE Bill Payment screen SHALL post the bill payment. | high | app/cbl/COBIL00C.cbl:169-195, app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:236-242, app/cbl/COBIL00C.cbl:552-566 |
| APPA-BR-190 | Interpret payment confirmation entry | business rule | WHEN Confirm is 'N' or 'n', THE Bill Payment screen SHALL clear the account ID, balance and confirm fields and post nothing. | high | app/cbl/COBIL00C.cbl:169-195, app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:236-242, app/cbl/COBIL00C.cbl:552-566 |
| APPA-BR-191 | Interpret payment confirmation entry | business rule | WHEN Confirm holds any value other than 'Y', 'y', 'N', 'n' or blank, THE Bill Payment screen SHALL show 'Invalid value. Valid values are (Y/N)...' with the cursor on Confirm and post nothing. | high | app/cbl/COBIL00C.cbl:169-195, app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:236-242, app/cbl/COBIL00C.cbl:552-566 |

### Worked examples

- APPA-BR-183: Account ID = (blank) → 'Acct ID can NOT be empty...' is shown and no payment is made
- APPA-BR-184: Account ID = 99999999999 (not on file); Confirm = (blank) → 'Account ID NOT found...' is shown and no payment is made
- APPA-BR-185: Account ID = 00000012345; Account file read result = file closed / other error → 'Unable to lookup Account...' is shown and no payment is made
- APPA-BR-186: Account ID = 00000000001; ACCT-CURR-BAL = 0.00 → No payment is made; the screen shows 'You have nothing to pay...' with the cursor on Account ID
- APPA-BR-186: Account ID = 00000000001; ACCT-CURR-BAL = -25.00 → No payment is made; the screen shows 'You have nothing to pay...'
- APPA-BR-186: Account ID = 00000000001; ACCT-CURR-BAL = 150.00 → No error; the balance is shown and the payment can be confirmed
- APPA-BR-187: Account ID = 00000012345; Current balance = 0.00; Confirm = Y → 'You have nothing to pay...' is shown; no payment
- APPA-BR-188: Account ID = 00000012345; Current balance = 1250.75; Confirm = (blank) → Balance 1250.75 is shown with 'Confirm to make a bill payment...'; nothing posted
- APPA-BR-189: Account ID = 00000012345; Current balance = 1250.75; Confirm = y → The payment is posted
- APPA-BR-190: Account ID = 00000012345; Confirm = N → Screen is cleared; no payment
- APPA-BR-191: Account ID = 00000012345; Confirm = X → 'Invalid value. Valid values are (Y/N)...' is shown; no payment

## Decision tables

#### Bill payment entry and confirmation

| Account ID entered | Confirm value | Account lookup | Current balance | Screen response | Rule |
|---|---|---|---|---|---|
| No | any | not performed | - | Show 'Acct ID can NOT be empty...', cursor on account ID, nothing further processed | APPA-BR-183 |
| Yes | 'Y', 'y' or blank | not on account file | - | Show 'Account ID NOT found...', cursor on account ID, no payment | APPA-BR-184 |
| Yes | 'Y', 'y' or blank | read fails for other reason | - | Show 'Unable to lookup Account...', log response codes, no payment | APPA-BR-185 |
| Yes | 'Y', 'y' or blank | found | zero or less | Show 'You have nothing to pay...', cursor on account ID, nothing posted | APPA-BR-187 |
| Yes | blank | found | above zero | Show current balance and 'Confirm to make a bill payment...', cursor on Confirm, nothing posted | APPA-BR-188 |
| Yes | 'Y' or 'y' | found | above zero | Post the bill payment | APPA-BR-189 |
| Yes | 'N' or 'n' | not performed | - | Clear account ID, balance and confirm fields, nothing posted | APPA-BR-190 |
| Yes | any other value | not performed | - | Show 'Invalid value. Valid values are (Y/N)...', cursor on Confirm, nothing posted | APPA-BR-191 |


## Design notes

None.

## Open questions

- SME-086: What format and length must the transaction number generated for a bill payment have? (Data architecture team) On APPA-BR-186, APPA-BR-183, APPA-BR-185, APPA-BR-188, APPA-BR-191.
- SME-087: A new bill payment's transaction number is the latest transaction number plus one. Must the new system guarantee that two payments made at the same time cannot get the same number? (Payments architecture team) On APPA-BR-186, APPA-BR-183, APPA-BR-185, APPA-BR-188, APPA-BR-191.
- SME-088: A bill payment records the transaction first and then reduces the account balance. If the balance update fails, must the transaction be undone, so that both are saved together or neither is? Does this order match how payments should be posted? (Payments business owner) On APPA-BR-186, APPA-BR-183, APPA-BR-185, APPA-BR-188, APPA-BR-191.
- SME-089: If the card lookup for the account fails during a bill payment, should the payment be stopped and not recorded? (Business analyst, payments) On APPA-BR-186, APPA-BR-183, APPA-BR-185, APPA-BR-188, APPA-BR-191.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (11 in all).