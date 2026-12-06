# Save confirmed account and customer changes (APPA-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Writes an operator's confirmed account and customer changes in the stored formats. Dates are saved as YYYY-MM-DD and phone numbers as (AAA)BBB-CCCC. It must never write changes unless both records are held and nobody else has changed them since they were shown, and it must never store a date or phone number in any other format.

**User story:** As an operator, I want my confirmed changes saved to the account and customer records in a consistent format, only when nobody else has changed them, so that the master records stay correct.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C16-N-01**: The system shall save confirmed changes only after making sure that nobody else has changed the account or the customer since they were shown, and shall store the account open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'. (restates APPA-REQ-F-088)
- **APPA-C16-N-02**: The system shall store each customer phone number as '(AAA)BBB-CCCC', built from its area code, prefix and line number, and save the other account and customer fields as entered. (restates APPA-REQ-F-089)

## Requirements

### Requirement 1: APPA-REQ-F-088 (design note)

**Business need (APPA-C16-N-01):** The system shall save confirmed changes only after making sure that nobody else has changed the account or the customer since they were shown, and shall store the account open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'.

**As built today:** When confirmed changes are saved, after both the account and customer records are locked and found unchanged by anyone else, the system shall store the open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'.

#### Acceptance criteria

1. When confirmed changes are saved, after both the account and customer records are locked and found unchanged by anyone else, the system shall store the open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'. (rules APPA-BR-118)
2. GIVEN Validated changes with open date year 2020, month 01, day 15 and date of birth year 1980, month 07, day 04, and neither the account nor the customer has been changed by anyone else since they were shown WHEN The user confirms the save THEN The account is stored with open date '2020-01-15' and the customer with date of birth '1980-07-04' (APPA-C16-AC-01; APPA-BR-118)

### Requirement 2: APPA-REQ-F-089 (design note)

**Business need (APPA-C16-N-02):** The system shall store each customer phone number as '(AAA)BBB-CCCC', built from its area code, prefix and line number, and save the other account and customer fields as entered.

**As built today:** When confirmed changes are saved, the system shall store each customer phone number on the customer record as '(AAA)BBB-CCCC' from its area code, prefix (exchange) and line parts, and copy the other account and customer fields as entered.

#### Acceptance criteria

1. When confirmed changes are saved, the system shall store each customer phone number on the customer record as '(AAA)BBB-CCCC' from its area code, prefix (exchange) and line parts, and copy the other account and customer fields as entered. (rules APPA-BR-119, APPA-BR-120)
2. GIVEN Validated changes where Phone Number 1 has area code '212', prefix '555' and line number '1234' WHEN The user confirms the save THEN The customer is stored with Phone Number 1 '(212)555-1234', and the other changed fields are stored as entered (APPA-C16-AC-02; APPA-BR-119, APPA-BR-120)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Phone 1 (optional) | text | (AAA) BBB-CCCC in one field | Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero' |  | APPA-REQ-F-089 |
| Save changes | button | Locks and rewrites the account and customer together (phones stored as (AAA)BBB-CCCC); both or neither are saved | Changed meanwhile: 'Record changed by some one else. Please review' and the form reloads the current values |  | APPA-REQ-F-088, APPA-REQ-F-089 |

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
| APPA-BR-118 | Assemble updated account and customer records | design note | WHEN confirmed changes are saved, after both the account and customer records are locked and found unchanged by anyone else, THE account update SHALL store the open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'. | high | app/cbl/COACTUPC.cbl:3888-3949, app/cbl/COACTUPC.cbl:3953-4052, app/cbl/COACTUPC.cbl:2602-2605 |
| APPA-BR-119 | Assemble updated account and customer records | design note | WHEN confirmed changes are saved, THE account update SHALL store each customer phone number as '(AAA)BBB-CCCC' from its area code, exchange and line parts, and copy the other account and customer fields as entered. | high | app/cbl/COACTUPC.cbl:3888-3949, app/cbl/COACTUPC.cbl:3953-4052, app/cbl/COACTUPC.cbl:2602-2605 |
| APPA-BR-120 | US phone numbers optional but, if given, must be valid NANP numbers | design note | WHEN a confirmed account update is saved, THE account update SHALL store each phone number on the customer record in the format '(AAA)PPP-LLLL'. | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |

### Worked examples

None.

## Decision tables

None.

## Design notes

- APPA-BR-118: Save in one transaction with optimistic concurrency: compare a version (or the values as fetched) for both the account and the customer before writing. Write dates as ISO 'YYYY-MM-DD', built from the validated year, month and day parts.
- APPA-BR-119: Map the validated form fields onto the account and customer entities without changing them, apart from the date and phone formatting. Put each phone number's three parts together as '(AAA)BBB-CCCC' when it is saved.
- APPA-BR-120: Store phone numbers in the single canonical form '(AAA)PPP-LLLL', and split it back into its three parts when the edit form is loaded, so formatting round-trips cleanly.

## Open questions

- DEF-038: Is this intended? The check for a phone left blank tests the area code twice and never tests the line number for spaces: the third condition reads 'area code = spaces OR line number = low-values', where it should check the line number. Because blank screen fields are turned into low-values before this check, the slip has no visible effect today. (Subject-matter expert) On APPA-BR-120.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
