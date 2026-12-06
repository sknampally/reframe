# Keep fetched details as the change baseline (APPA-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Keeps the account and customer details exactly as they were read when the operator opened them, so that every change is measured against them and a save can tell whether anyone else changed the record in the meantime. It must never overwrite another person's change: if the stored details no longer match what was read, nothing is saved.

**User story:** As a staff operator, I want the account and customer details as read to be kept and protected against others' changes, so that my update never overwrites a change someone else made in the meantime.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C02-N-01**: The system shall keep the account and customer details as they were when retrieved as the baseline for the operator's changes, and refuse to save, showing 'Record changed by some one else. Please review', if any of those details has been changed by someone else since they were retrieved. (restates APPA-REQ-F-006, APPA-REQ-F-008)
- **APPA-C02-N-02**: The system shall carry the selected account's number, customer number, customer first, middle and last names, account status and card number on to whichever function the operator goes to next. (restates APPA-REQ-F-007)

## Requirements

### Requirement 1: APPA-REQ-F-006 (design note)

**Business need (APPA-C02-N-01):** The system shall keep the account and customer details as they were when retrieved as the baseline for the operator's changes, and refuse to save, showing 'Record changed by some one else. Please review', if any of those details has been changed by someone else since they were retrieved.

**As built today:** When the account, its card cross-reference and its customer have all been read, the system shall keep the read account and customer values, with open, expiry, reissue and birth dates split into year, month and day, as the original values against which entered changes are compared.

#### Acceptance criteria

1. When the account, its card cross-reference and its customer have all been read, the system shall keep the read account and customer values, with open, expiry, reissue and birth dates split into year, month and day, as the original values against which entered changes are compared. (rules APPA-BR-007)
2. GIVEN The operator has requested an account whose account record, card cross-reference and customer record all exist WHEN all three have been read THEN every read account and customer value is held as the original value for comparison, with the open, expiry, reissue and birth dates each held as separate year, month and day parts matching the stored dates (APPA-C02-AC-04; APPA-BR-007)
3. GIVEN The account and customer have been read and held as original values, and the operator then enters no different value in any field WHEN the entries are compared with the held original values THEN no field is found to differ from the original values (APPA-C02-AC-05; APPA-BR-007)

### Requirement 2: APPA-REQ-F-007 (design note)

**Business need (APPA-C02-N-02):** The system shall carry the selected account's number, customer number, customer first, middle and last names, account status and card number on to whichever function the operator goes to next.

**As built today:** When the account and customer have been read, the system shall pass on the account number, customer number, customer first, middle and last names, account status and card number to the programs it hands control to.

#### Acceptance criteria

1. When the account and customer have been read, the system shall pass on the account number, customer number, customer first, middle and last names, account status and card number to the programs it hands control to. (rules APPA-BR-008)
2. GIVEN The account and its customer have been read and are shown on the account update screen WHEN the operator leaves the account update for another function THEN that function receives the account number, customer number, customer first, middle and last names, account status and card number of the account just read (APPA-C02-AC-06; APPA-BR-008)

### Requirement 3: APPA-REQ-F-008 (error handling)

**Business need (APPA-C02-N-01):** The system shall keep the account and customer details as they were when retrieved as the baseline for the operator's changes, and refuse to save, showing 'Record changed by some one else. Please review', if any of those details has been changed by someone else since they were retrieved.

**As built today:** If any stored account or customer value differs from the originally fetched value, then the system shall show 'Record changed by some one else. Please review' and stop the save without writing.

#### Acceptance criteria

1. If any stored account or customer value differs from the originally fetched value, then the system shall show 'Record changed by some one else. Please review' and stop the save without writing. (rules APPA-BR-009)
2. GIVEN Account credit limit when the account was shown: 5000.00; Account credit limit on file when PF5 confirms the save: 6000.00 (changed by another user) WHEN the Account Update Concurrency Check processes these inputs THEN The save stops without writing; the screen shows 'Record changed by some one else. Please review' and shows the details again (APPA-C02-AC-01; APPA-BR-009)
3. GIVEN Customer first name when the account was shown: JOHN; Customer first name on file when PF5 confirms the save: john WHEN the Account Update Concurrency Check processes these inputs THEN Not treated as a change (names are compared ignoring case); the save goes ahead (APPA-C02-AC-02; APPA-BR-009)
4. GIVEN Account and customer values on file when PF5 confirms the save: same as when shown WHEN the Account Update Concurrency Check processes these inputs THEN No message; the account and customer records are updated (APPA-C02-AC-03; APPA-BR-009)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Fetch account | button | Reads the cross-reference, account and customer for editing |  |  | APPA-REQ-F-006, APPA-REQ-F-007 |
| Save changes | button | Locks and rewrites the account and customer together (phones stored as (AAA)BBB-CCCC); both or neither are saved | Changed meanwhile: 'Record changed by some one else. Please review' and the form reloads the current values |  | APPA-REQ-F-008 |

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
| APPA-BR-007 | Store fetched data as change baseline | design note | WHEN the account, its card cross-reference and its customer have all been read, THE Account Update function SHALL keep the read account and customer values, with open, expiry, reissue and birth dates split into year, month and day, as the original values against which entered changes are compared. | medium | app/cbl/COACTUPC.cbl:3801-3884, app/cbl/COACTUPC.cbl:3614-3643 |
| APPA-BR-008 | Store fetched data as change baseline | design note | WHEN the account and customer have been read, THE Account Update function SHALL pass on the account number, customer number, customer first, middle and last names, account status and card number to the programs it hands control to. | medium | app/cbl/COACTUPC.cbl:3801-3884, app/cbl/COACTUPC.cbl:3614-3643 |
| APPA-BR-009 | Stop save when concurrent change detected | error handling | IF any stored account or customer value differs from the originally fetched value, THEN THE Account Update Concurrency Check SHALL set 'Record changed by some one else. Please review' and stop the save without writing | medium | app/cbl/COACTUPC.cbl:3947-3948,3950-3952,4109,4115,4117,4119,4121,4123,4125,4127-4129,4131-4133,4135-4137,4139-4145,4152-4179,4181-4191, app/cbl/COACTUPC.cbl:4109-4195 |

### Worked examples

- APPA-BR-009: Account credit limit when the account was shown = 5000.00; Account credit limit on file when PF5 confirms the save = 6000.00 (changed by another user) → The save stops without writing; the screen shows 'Record changed by some one else. Please review' and shows the details again
- APPA-BR-009: Customer first name when the account was shown = JOHN; Customer first name on file when PF5 confirms the save = john → Not treated as a change (names are compared ignoring case); the save goes ahead
- APPA-BR-009: Account and customer values on file when PF5 confirms the save = same as when shown → No message; the account and customer records are updated

## Decision tables

None.

## Design notes

- APPA-BR-007: Keep a snapshot of the account and customer as read (or their version stamps) in the update session; it is the baseline for change detection and the optimistic-concurrency check at save time. Dates can be held as dates and presented as year/month/day parts.
- APPA-BR-008: Expose the selected account context (account number, customer number, customer names, account status, card number) in shared navigation state or as route parameters so the next screen opens on the same account without re-searching.

## Open questions

None.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
