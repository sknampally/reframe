# Design: Validate phone numbers (APPA-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Checks the customer's two phone numbers when an account profile is changed. A phone number can be left out completely. If any part is given, the area code, prefix and line number must each be present, numeric, non-zero and of the right length, and the area code must be a North American general-purpose code. It must never store a partly entered or impossible phone number.

Runs as online. Journeys: J03.

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Phone 1 (optional) | text | (AAA) BBB-CCCC in one field | Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero' |  | APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085 |
| Phone 2 (optional) | text | (AAA) BBB-CCCC in one field | Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero' |  | APPA-REQ-F-075 |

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
| APPA-BR-103 | Accept omitted phone number | business rule | WHEN the area code, prefix and line number of Phone Number 1 or Phone Number 2 are all left blank (or '*'), THE account update screen SHALL treat that phone number as not supplied and accept it without any phone error. | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-104 | Accept valid phone prefix | business rule | WHEN a phone number is checked, THE account update screen SHALL check the area code, prefix and line number separately, mark each part that passes as valid, carry on to the next part after a failure, and show only the first error message found on the screen. | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-105 | Reject missing phone area code | business rule | WHEN any part of a phone number is entered but the area code is blank, THE account update screen SHALL reject the input with '<Phone Number 1 or 2>: Area code must be supplied.' | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-106 | Reject non-numeric phone area code | business rule | WHEN a phone area code is entered that is not a 3-digit number, THE account update screen SHALL reject the input with '<Phone Number 1 or 2>: Area code must be A 3 digit number.' | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-107 | Reject zero phone area code | business rule | WHEN a phone area code is '000', THE account update screen SHALL reject the input with '<Phone Number 1 or 2>: Area code cannot be zero'. | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-108 | Check area code against valid list | business rule | WHEN a numeric, non-zero phone area code is not in the fixed list of North American general-purpose area codes (VALID-GENERAL-PURP-CODE, a list of specific codes between '201' and '989' that leaves out codes such as '211' and '911'), THE account update screen SHALL reject the input with '<Phone Number 1 or 2>: Not valid North America general purpose area code'. | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-109 | Reject missing phone prefix | business rule | WHEN any part of a phone number is entered but the prefix is blank, THE account update screen SHALL reject the input with '<Phone Number 1 or 2>: Prefix code must be supplied.' | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-110 | Reject non-numeric phone prefix | business rule | WHEN a phone prefix is entered that is not a 3-digit number, THE account update screen SHALL reject the input with '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-111 | Reject zero phone prefix | business rule | WHEN a phone prefix is '000', THE account update screen SHALL reject the input with '<Phone Number 1 or 2>: Prefix code cannot be zero'. | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-112 | Reject non-numeric phone line number | business rule | WHEN a phone line number is entered that is not a 4-digit number, THE account update screen SHALL reject the input with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.' | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-113 | Reject zero phone line number | business rule | WHEN a phone line number is '0000', THE account update screen SHALL reject the input with '<Phone Number 1 or 2>: Line number code cannot be zero'. | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |

### Worked examples

- APPA-BR-103: Phone Number 2 area code = (blank); Phone Number 2 prefix = (blank); Phone Number 2 line number = (blank) → No phone error; Phone Number 2 is accepted as not supplied
- APPA-BR-104: Phone Number 1 area code = 201; Phone Number 1 prefix = 555; Phone Number 1 line number = 1234 → All three parts are marked valid
- APPA-BR-108: Phone Number 1 area code = 201 → Area code accepted

## Decision tables

#### Phone number part checks

| Phone part | Entry | Result | Rule |
|---|---|---|---|
| all three parts | all blank or '*' | Not supplied; accept without error | APPA-BR-103 |
| area code | blank while another part entered | Reject: 'Area code must be supplied.' | APPA-BR-105 |
| area code | not a 3-digit number | Reject: 'Area code must be A 3 digit number.' | APPA-BR-106 |
| area code | '000' | Reject: 'Area code cannot be zero' | APPA-BR-107 |
| area code | numeric, non-zero, not in general-purpose list | Reject: 'Not valid North America general purpose area code' | APPA-BR-108 |
| prefix | blank while another part entered | Reject: 'Prefix code must be supplied.' | APPA-BR-109 |
| prefix | not a 3-digit number | Reject: 'Prefix code must be A 3 digit number.' | APPA-BR-110 |
| prefix | '000' | Reject: 'Prefix code cannot be zero' | APPA-BR-111 |
| line number | not a 4-digit number | Reject: 'Line number code must be A 4 digit number.' | APPA-BR-112 |
| line number | '0000' | Reject: 'Line number code cannot be zero' | APPA-BR-113 |
| line number | blank while another part entered | **Gap:** Area code and prefix have a 'must be supplied' rule, but no rule says what happens when only the line number is left blank; confirm the expected message. | |


## Design notes

None.

## Open questions

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-103, APPA-BR-113, APPA-BR-108, APPA-BR-111.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-103, APPA-BR-113, APPA-BR-108, APPA-BR-111.
- DEF-038: Is this intended? The check for a phone left blank tests the area code twice and never tests the line number for spaces: the third condition reads 'area code = spaces OR line number = low-values', where it should check the line number. Because blank screen fields are turned into low-values before this check, the slip has no visible effect today. (Subject-matter expert) On APPA-BR-103, APPA-BR-112, APPA-BR-113, APPA-BR-104, APPA-BR-105, APPA-BR-106, APPA-BR-107, APPA-BR-108, APPA-BR-109, APPA-BR-110, APPA-BR-111.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (11 in all).