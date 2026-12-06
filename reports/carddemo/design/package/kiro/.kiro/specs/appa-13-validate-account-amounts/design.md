# Design: Validate account amounts (APPA-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Checks the five money amounts an operator can change on an account: Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit and Current Cycle Debit. Each must be filled in and must be a valid currency amount before the change can be saved. It must never save a missing or badly formed amount. It must not add limit checks the business has not asked for: negative amounts are allowed, and the amounts are not compared with each other.

Runs as online. Journeys: J03.

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Credit Limit | money | Credit Limit, signed amount with 2 decimals | Required: 'Credit Limit must be supplied.'; not an amount: 'Credit Limit is not valid'. Negative values and any size are accepted |  | APPA-REQ-F-070, APPA-REQ-F-071, APPA-REQ-F-072, APPA-REQ-F-073, APPA-REQ-F-074 |
| Cash Credit Limit | money | Cash Credit Limit, signed amount with 2 decimals | Required: 'Cash Credit Limit must be supplied.'; not an amount: 'Cash Credit Limit is not valid'. Negative values and any size are accepted |  |  |
| Current Balance | money | Current Balance, signed amount with 2 decimals | Required: 'Current Balance must be supplied.'; not an amount: 'Current Balance is not valid'. Negative values and any size are accepted |  |  |
| Current Cycle Credit | money | Current Cycle Credit, signed amount with 2 decimals | Required: 'Current Cycle Credit must be supplied.'; not an amount: 'Current Cycle Credit is not valid'. Negative values and any size are accepted |  |  |
| Current Cycle Debit | money | Current Cycle Debit, signed amount with 2 decimals | Required: 'Current Cycle Debit must be supplied.'; not an amount: 'Current Cycle Debit is not valid'. Negative values and any size are accepted |  |  |

Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).

## Data models

#### CSMSG02Y

File record of COACTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT01Y

File record of COACTUPC. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COACTUPC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COACTUPC. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |

- COCOM01Y (working storage of COACTUPC): see data-contracts.md.
- COTTL01Y (working storage of COACTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COACTUPC): see data-contracts.md.
- CSLKPCDY (working storage of COACTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COACTUPC): see data-contracts.md.
- CSSETATY (working storage of COACTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COACTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COACTUPC): see data-contracts.md.
- CSUTLDPY (working storage of COACTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COACTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COACTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-098 | Capture entered credit limit amount | design note | WHEN the operator types anything other than '*' or blank into Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit or Current Cycle Debit, THE Account Update screen SHALL keep the entry as typed and, if it is a valid currency-formatted number, convert it to a signed amount with two decimals. | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |
| APPA-BR-099 | Capture entered credit limit amount | design note | WHEN the operator enters '*' or leaves blank any of the five amount fields, THE Account Update screen SHALL treat that amount as not supplied. | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |
| APPA-BR-100 | Validate signed monetary amount | business rule | WHEN the account has been fetched, the operator has changed it, and an amount field is not supplied, THE Account Update validation SHALL reject it with '<field name> must be supplied.', the field names being 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |
| APPA-BR-101 | Validate signed monetary amount | business rule | WHEN an amount field is supplied but is not a valid currency-formatted number, THE Account Update validation SHALL reject it with '<field name> is not valid'. | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |
| APPA-BR-102 | Validate signed currency amounts | business rule | THE Account Update validation SHALL accept any validly formatted amount, including negative values, without checking minimum or maximum values or comparing one amount with another (such as cash credit limit against credit limit). | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |

### Worked examples

- APPA-BR-098: Credit Limit entered = 5,000.00 → The new credit limit is 5000.00
- APPA-BR-098: Current Balance entered = -125.50 → The new current balance is -125.50
- APPA-BR-098: Cash Credit Limit entered = ABC → The entry is kept as typed and no amount is converted
- APPA-BR-099: Credit Limit entered = * → Credit limit is treated as not supplied
- APPA-BR-101: Credit Limit entered = ABC → Error 'Credit Limit is not valid'
- APPA-BR-102: Credit Limit entered = -1,000.00; Cash Credit Limit entered = 9,999,999.00 → Both amounts pass validation

## Decision tables

#### Amount field checks

| Entry | Currency format | Result | Rule |
|---|---|---|---|
| '*' or blank | n/a | Not supplied; reject with '<field name> must be supplied.' | APPA-BR-100 |
| other entry | not valid | Reject: '<field name> is not valid' | APPA-BR-101 |
| other entry | valid (including negative) | Accept as signed amount with two decimals; no range or cross-field check | APPA-BR-102 |


## Design notes

- APPA-BR-098: Keep each amount field's raw text so it can be shown back as typed. Parse it with a currency-aware parser into a signed decimal with two decimal places, and use only the parsed value for validation and storage.
- APPA-BR-099: Before validating, turn an empty or '*' amount input into 'not supplied' (null), so the required-field check can tell it apart from a zero amount.

## Open questions

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-101.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-099.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-101.
- SME-071: On the account update screen, must the credit limit be zero or more, must the cash credit limit be no higher than the credit limit, and should the current balance and the cycle credit and debit amounts be editable there at all? (Credit policy owner) On APPA-BR-102.
- DEF-037: Is this intended? The edit has no size or range check. A valid number with more than 10 whole digits fits the 15-character input but is converted into a 10-digit amount with no size-error handling, so it may be stored truncated. The cycle credit and cycle debit amounts are also labelled 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit' in messages. (Subject-matter expert) On APPA-BR-099, APPA-BR-101, APPA-BR-102.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).