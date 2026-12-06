# Edit account and customer details (APPA-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Lets the operator edit an account's and its customer's details once they are shown or after a failed check, while keeping the identifiers that tie the record together locked. It must never let the account number, customer number or country be changed from this screen.

**User story:** As an operator, I want to edit the account and customer details shown for review, while key identifiers stay protected, so that I can correct the profile without changing which account and customer it belongs to.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C07-N-01**: The system shall let the operator edit the account status, credit and cash credit limits, current balance, cycle credit and debit, open, expiry and reissue dates, account group, SSN, FICO score, date of birth, names, address, state, ZIP, both phone numbers, government ID, funds transfer account and primary card holder indicator while the details are under review or have failed validation. (restates APPA-REQ-F-040)
- **APPA-C07-N-02**: The system shall keep the account number, customer number and country protected from editing while the details are under review or have failed validation. (restates APPA-REQ-F-041)

## Requirements

### Requirement 1: APPA-REQ-F-040 (formatting)

**Business need (APPA-C07-N-01):** The system shall let the operator edit the account status, credit and cash credit limits, current balance, cycle credit and debit, open, expiry and reissue dates, account group, SSN, FICO score, date of birth, names, address, state, ZIP, both phone numbers, government ID, funds transfer account and primary card holder indicator while the details are under review or have failed validation.

**As built today:** While account details are shown for review (state 'S') or were rejected by validation (state 'E'), the system shall let the operator edit status, credit and cash limits, current balance, cycle credit and debit, open, expiry and reissue dates, group, SSN, FICO score, date of birth, names, address, state, ZIP, both phones, government id, EFT account id and primary card holder flag.

#### Acceptance criteria

1. While account details are shown for review (state 'S') or were rejected by validation (state 'E'), the system shall let the operator edit status, credit and cash limits, current balance, cycle credit and debit, open, expiry and reissue dates, group, SSN, FICO score, date of birth, names, address, state, ZIP, both phones, government id, EFT account id and primary card holder flag. (rules APPA-BR-068)
2. GIVEN Screen state: 'S' WHEN the account update screen processes these inputs THEN The credit limit, address and phone fields accept typing. (APPA-C07-AC-01; APPA-BR-068)
3. GIVEN Screen state: 'E' WHEN the account update screen processes these inputs THEN The same fields stay editable so the operator can correct them. (APPA-C07-AC-02; APPA-BR-068)

### Requirement 2: APPA-REQ-F-041 (formatting)

**Business need (APPA-C07-N-02):** The system shall keep the account number, customer number and country protected from editing while the details are under review or have failed validation.

**As built today:** While account details are shown for review (state 'S') or were rejected by validation (state 'E'), the system shall keep the account number, customer number and country protected from editing.

#### Acceptance criteria

1. While account details are shown for review (state 'S') or were rejected by validation (state 'E'), the system shall keep the account number, customer number and country protected from editing. (rules APPA-BR-069)
2. GIVEN Screen state: 'S'; Field: Country WHEN the account update screen processes these inputs THEN The country field cannot be typed into. (APPA-C07-AC-03; APPA-BR-069)
3. GIVEN Screen state: 'E'; Field: Account number WHEN the account update screen processes these inputs THEN The account number cannot be changed. (APPA-C07-AC-04; APPA-BR-069)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account and customer details | form | Only fields the operator may change are editable; account number, customer ID and country are read-only; tab order follows the sections |  |  | APPA-REQ-F-040, APPA-REQ-F-041 |
| Customer ID | display | Read-only |  |  |  |
| Country | display | Read-only |  |  | APPA-REQ-F-041 |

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
| APPA-BR-068 | Which fields an operator may edit | formatting | WHEN account details are shown for review (state 'S') or were rejected by validation (state 'E'), THE account update screen SHALL let the operator edit status, credit and cash limits, current balance, cycle credit and debit, open, expiry and reissue dates, group, SSN, FICO score, date of birth, names, address, state, ZIP, both phones, government id, EFT account id and primary card holder flag. | medium | app/cbl/COACTUPC.cbl:2986-3006, app/cbl/COACTUPC.cbl:3500-3561 |
| APPA-BR-069 | Which fields an operator may edit | formatting | WHEN account details are shown for review (state 'S') or were rejected by validation (state 'E'), THE account update screen SHALL keep the account number, customer number and country protected from editing; the country is protected because most edits are USA-specific. | medium | app/cbl/COACTUPC.cbl:2986-3006, app/cbl/COACTUPC.cbl:3500-3561 |

### Worked examples

- APPA-BR-068: Screen state = 'S' → The credit limit, address and phone fields accept typing.
- APPA-BR-068: Screen state = 'E' → The same fields stay editable so the operator can correct them.
- APPA-BR-069: Screen state = 'S'; Field = Country → The country field cannot be typed into.
- APPA-BR-069: Screen state = 'E'; Field = Account number → The account number cannot be changed.

## Decision tables

None.

## Design notes

None.

## Open questions

None.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
