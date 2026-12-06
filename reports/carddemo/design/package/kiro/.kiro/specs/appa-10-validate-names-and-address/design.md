# Design: Validate names and address (APPA-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Checks the customer's names and US address whenever the operator changes account details, so the customer record holds complete, sensible data. It must never save a missing first name, last name, city, state, country or first address line, letters-only fields holding other characters, an invalid US state, ZIP or phone number, or a state that does not match the ZIP.

Runs as online. Journeys: J03.

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| First name | text |  | 'First Name must be supplied.'; 'First Name can have alphabets only.' |  | APPA-REQ-F-058, APPA-REQ-F-059 |
| Middle name (optional) | text |  | 'Middle Name can have alphabets only.' |  | APPA-REQ-F-060 |
| Last name | text |  | 'Last Name must be supplied.'; 'Last Name can have alphabets only.' |  | APPA-REQ-F-058, APPA-REQ-F-059 |
| Address line 1 | text |  | 'Address Line 1 must be supplied.' |  | APPA-REQ-F-061 |
| Address line 2 (optional) | text |  |  |  |  |
| City | text |  | 'City must be supplied.'; 'City can have alphabets only.' |  | APPA-REQ-F-058, APPA-REQ-F-059 |
| State | select | US state or territory codes AL-VI | 'State must be supplied.'; 'State: is not a valid state code'; with ZIP: 'Invalid zip code for state' |  | APPA-REQ-F-062 |
| ZIP code | text | 5 digits | 'Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'; with State: 'Invalid zip code for state' |  | APPA-REQ-F-062 |
| Country | display | Read-only |  |  |  |
| Phone 1 (optional) | text | (AAA) BBB-CCCC in one field | Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero' |  | APPA-REQ-F-062 |
| Phone 2 (optional) | text | (AAA) BBB-CCCC in one field | Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero' |  |  |
| EFT account ID | text | 10 digits | 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.', 'EFT Account Id must not be zero.' |  | APPA-REQ-F-062 |
| Primary card holder | radio | Yes / No | 'Primary Card Holder must be supplied.'; 'Primary Card Holder must be Y or N.' |  |  |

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
| APPA-BR-086 | Validate required alphabetic field | business rule | WHEN changed account details are submitted and a required name or address field (First Name, Last Name, State, City, Country) is empty, THE Account Update screen SHALL reject the input with the message '<field> must be supplied.'. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |
| APPA-BR-087 | Validate required alphabetic field | business rule | WHEN a required name or address field (First Name, Last Name, State, City, Country) contains anything other than letters and spaces, THE Account Update screen SHALL reject the input with the message '<field> can have alphabets only.'. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |
| APPA-BR-088 | Validate optional alphabetic field | business rule | WHEN changed account details are submitted, THE Account Update screen SHALL accept an empty Middle Name, but SHALL reject a Middle Name containing anything other than letters and spaces with the message 'Middle Name can have alphabets only.'. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |
| APPA-BR-089 | Validate names, address and contact data | business rule | WHEN changed account details are submitted, THE Account Update screen SHALL require Address Line 1 to be filled in (any characters allowed), rejecting an empty value with 'Address Line 1 must be supplied.', and SHALL not check Address Line 2. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |
| APPA-BR-090 | Validate names, address and contact data | business rule | WHEN changed account details are submitted, THE Account Update screen SHALL also check that the State is a valid US state code, the Zip and EFT Account Id are numeric and non-zero, both phone numbers are valid US numbers, the Primary Card Holder flag is 'Y' or 'N', and the State matches the Zip. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |

### Worked examples

- APPA-BR-087: First Name = Mary Ann → Accepted
- APPA-BR-088: Middle Name = (blank) → Accepted
- APPA-BR-089: Address Line 1 = 12 Main St #4 → Accepted

## Decision tables

#### Name and address field checks

| Field | Entry | Result | Rule |
|---|---|---|---|
| First Name, Last Name, State, City or Country | empty | Reject: '<field> must be supplied.' | APPA-BR-086 |
| First Name, Last Name, State, City or Country | contains anything other than letters and spaces | Reject: '<field> can have alphabets only.' | APPA-BR-087 |
| Middle Name | empty | Accept | APPA-BR-088 |
| Middle Name | contains anything other than letters and spaces | Reject: 'Middle Name can have alphabets only.' | APPA-BR-088 |
| Address Line 1 | empty | Reject: 'Address Line 1 must be supplied.' | APPA-BR-089 |
| Address Line 1 | any characters | Accept | APPA-BR-089 |
| Address Line 2 | any | Not checked | APPA-BR-089 |
| Country | any | **Gap:** Country is listed as a required alphabetic field (R21, R22) but is protected from editing (R5); confirm whether these checks can ever apply to it. | |


## Design notes

None.

## Open questions

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-087, APPA-BR-088.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-087, APPA-BR-088.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).