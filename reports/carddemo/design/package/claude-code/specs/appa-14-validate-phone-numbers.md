# Validate phone numbers (APPA-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Checks the customer's two phone numbers when an account profile is changed. A phone number can be left out completely. If any part is given, the area code, prefix and line number must each be present, numeric, non-zero and of the right length, and the area code must be a North American general-purpose code. It must never store a partly entered or impossible phone number.

**User story:** As an operator, I want the customer's phone numbers to be optional but, if given, checked as valid North American numbers, so that stored phone numbers can be used to reach the customer.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C14-N-01**: The system shall let each of the customer's two phone numbers be left out entirely (all parts blank or '*') without any error. (restates APPA-REQ-F-075)
- **APPA-C14-N-02**: The system shall check the area code, prefix and line number of a phone number separately and flag every part that fails, not only the first. (restates APPA-REQ-F-076)
- **APPA-C14-N-03**: The system shall require a phone number's area code once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Area code must be supplied.', '<Phone Number 1 or 2>: Area code must be A 3 digit number.', '<Phone Number 1 or 2>: Area code cannot be zero' or '<Phone Number 1 or 2>: Not valid North America general purpose area code' when it is missing, not three digits, '000', or not in the list of North American general-purpose area codes. (restates APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080)
- **APPA-C14-N-04**: The system shall require a phone number's prefix once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Prefix code must be supplied.', '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' or '<Phone Number 1 or 2>: Prefix code cannot be zero' when it is missing, not three digits, or '000'. (restates APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083)
- **APPA-C14-N-05**: The system shall reject a phone line number that is not four digits with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', and one that is '0000' with '<Phone Number 1 or 2>: Line number code cannot be zero'. (restates APPA-REQ-F-084, APPA-REQ-F-085)

## Requirements

### Requirement 1: APPA-REQ-F-075 (business rule)

**Business need (APPA-C14-N-01):** The system shall let each of the customer's two phone numbers be left out entirely (all parts blank or '*') without any error.

**As built today:** When the area code, prefix and line number of Phone Number 1 or Phone Number 2 are all left blank (or '*'), the system shall treat that phone number as not supplied and accept it without any phone error.

#### Acceptance criteria

1. When the area code, prefix and line number of Phone Number 1 or Phone Number 2 are all left blank (or '*'), the system shall treat that phone number as not supplied and accept it without any phone error. (rules APPA-BR-103)
2. GIVEN Phone Number 2 area code: (blank); Phone Number 2 prefix: (blank); Phone Number 2 line number: (blank) WHEN the account update screen processes these inputs THEN No phone error; Phone Number 2 is accepted as not supplied (APPA-C14-AC-01; APPA-BR-103)

### Requirement 2: APPA-REQ-F-076 (business rule)

**Business need (APPA-C14-N-02):** The system shall check the area code, prefix and line number of a phone number separately and flag every part that fails, not only the first.

**As built today:** When a phone number is checked, the system shall check the area code, prefix and line number separately, mark each part that passes as valid, and carry on to the next part after a failure.

#### Acceptance criteria

1. When a phone number is checked, the system shall check the area code, prefix and line number separately, mark each part that passes as valid, and carry on to the next part after a failure. (rules APPA-BR-104)
2. GIVEN Phone Number 1 area code: 201; Phone Number 1 prefix: 555; Phone Number 1 line number: 1234 WHEN the account update screen processes these inputs THEN All three parts are marked valid (APPA-C14-AC-02; APPA-BR-104)

### Requirement 3: APPA-REQ-F-077 (business rule)

**Business need (APPA-C14-N-03):** The system shall require a phone number's area code once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Area code must be supplied.', '<Phone Number 1 or 2>: Area code must be A 3 digit number.', '<Phone Number 1 or 2>: Area code cannot be zero' or '<Phone Number 1 or 2>: Not valid North America general purpose area code' when it is missing, not three digits, '000', or not in the list of North American general-purpose area codes.

**As built today:** If any part of a phone number is entered but the area code is blank, then the system shall reject the input with '<Phone Number 1 or 2>: Area code must be supplied.'

#### Acceptance criteria

1. If any part of a phone number is entered but the area code is blank, then the system shall reject the input with '<Phone Number 1 or 2>: Area code must be supplied.' (rules APPA-BR-105)
2. GIVEN On the Update account screen, Phone Number 1 has prefix '555' and line number '1234' but the area code is blank WHEN The user submits the changes THEN The input is rejected with 'Phone Number 1: Area code must be supplied.' (APPA-C14-AC-04; APPA-BR-105)

### Requirement 4: APPA-REQ-F-078 (business rule)

**Business need (APPA-C14-N-03):** The system shall require a phone number's area code once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Area code must be supplied.', '<Phone Number 1 or 2>: Area code must be A 3 digit number.', '<Phone Number 1 or 2>: Area code cannot be zero' or '<Phone Number 1 or 2>: Not valid North America general purpose area code' when it is missing, not three digits, '000', or not in the list of North American general-purpose area codes.

**As built today:** If a phone area code is entered that is not a 3-digit number, then the system shall reject the input with '<Phone Number 1 or 2>: Area code must be A 3 digit number.'

#### Acceptance criteria

1. If a phone area code is entered that is not a 3-digit number, then the system shall reject the input with '<Phone Number 1 or 2>: Area code must be A 3 digit number.' (rules APPA-BR-106)
2. GIVEN Phone Number 2 has area code '2A1' WHEN The user submits the changes THEN The input is rejected with 'Phone Number 2: Area code must be A 3 digit number.' (APPA-C14-AC-05; APPA-BR-106)

### Requirement 5: APPA-REQ-F-079 (business rule)

**Business need (APPA-C14-N-03):** The system shall require a phone number's area code once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Area code must be supplied.', '<Phone Number 1 or 2>: Area code must be A 3 digit number.', '<Phone Number 1 or 2>: Area code cannot be zero' or '<Phone Number 1 or 2>: Not valid North America general purpose area code' when it is missing, not three digits, '000', or not in the list of North American general-purpose area codes.

**As built today:** If a phone area code is '000', then the system shall reject the input with '<Phone Number 1 or 2>: Area code cannot be zero'.

#### Acceptance criteria

1. If a phone area code is '000', then the system shall reject the input with '<Phone Number 1 or 2>: Area code cannot be zero'. (rules APPA-BR-107)
2. GIVEN Phone Number 1 has area code '000' WHEN The user submits the changes THEN The input is rejected with 'Phone Number 1: Area code cannot be zero' (APPA-C14-AC-06; APPA-BR-107)

### Requirement 6: APPA-REQ-F-080 (business rule)

**Business need (APPA-C14-N-03):** The system shall require a phone number's area code once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Area code must be supplied.', '<Phone Number 1 or 2>: Area code must be A 3 digit number.', '<Phone Number 1 or 2>: Area code cannot be zero' or '<Phone Number 1 or 2>: Not valid North America general purpose area code' when it is missing, not three digits, '000', or not in the list of North American general-purpose area codes.

**As built today:** If a numeric, non-zero phone area code is not in the fixed list of North American general-purpose area codes (a list of specific codes between '201' and '989' that leaves out codes such as '211' and '911'), then the system shall reject the input with '<Phone Number 1 or 2>: Not valid North America general purpose area code'.

#### Acceptance criteria

1. If a numeric, non-zero phone area code is not in the fixed list of North American general-purpose area codes (a list of specific codes between '201' and '989' that leaves out codes such as '211' and '911'), then the system shall reject the input with '<Phone Number 1 or 2>: Not valid North America general purpose area code'. (rules APPA-BR-108)
2. GIVEN Phone Number 1 area code: 201 WHEN the account update screen processes these inputs THEN Area code accepted (APPA-C14-AC-03; APPA-BR-108)

### Requirement 7: APPA-REQ-F-081 (business rule)

**Business need (APPA-C14-N-04):** The system shall require a phone number's prefix once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Prefix code must be supplied.', '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' or '<Phone Number 1 or 2>: Prefix code cannot be zero' when it is missing, not three digits, or '000'.

**As built today:** If any part of a phone number is entered but the prefix is blank, then the system shall reject the input with '<Phone Number 1 or 2>: Prefix code must be supplied.'

#### Acceptance criteria

1. If any part of a phone number is entered but the prefix is blank, then the system shall reject the input with '<Phone Number 1 or 2>: Prefix code must be supplied.' (rules APPA-BR-109)
2. GIVEN Phone Number 1 has area code '212' and line number '1234' but the prefix is blank WHEN The user submits the changes THEN The input is rejected with 'Phone Number 1: Prefix code must be supplied.' (APPA-C14-AC-07; APPA-BR-109)

### Requirement 8: APPA-REQ-F-082 (business rule)

**Business need (APPA-C14-N-04):** The system shall require a phone number's prefix once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Prefix code must be supplied.', '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' or '<Phone Number 1 or 2>: Prefix code cannot be zero' when it is missing, not three digits, or '000'.

**As built today:** If a phone prefix is entered that is not a 3-digit number, then the system shall reject the input with '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.'

#### Acceptance criteria

1. If a phone prefix is entered that is not a 3-digit number, then the system shall reject the input with '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' (rules APPA-BR-110)
2. GIVEN Phone Number 1 has prefix '5X5' WHEN The user submits the changes THEN The input is rejected with 'Phone Number 1: Prefix code must be A 3 digit number.' (APPA-C14-AC-08; APPA-BR-110)

### Requirement 9: APPA-REQ-F-083 (business rule)

**Business need (APPA-C14-N-04):** The system shall require a phone number's prefix once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Prefix code must be supplied.', '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' or '<Phone Number 1 or 2>: Prefix code cannot be zero' when it is missing, not three digits, or '000'.

**As built today:** If a phone prefix is '000', then the system shall reject the input with '<Phone Number 1 or 2>: Prefix code cannot be zero'.

#### Acceptance criteria

1. If a phone prefix is '000', then the system shall reject the input with '<Phone Number 1 or 2>: Prefix code cannot be zero'. (rules APPA-BR-111)
2. GIVEN Phone Number 2 has prefix '000' WHEN The user submits the changes THEN The input is rejected with 'Phone Number 2: Prefix code cannot be zero' (APPA-C14-AC-09; APPA-BR-111)

### Requirement 10: APPA-REQ-F-084 (business rule)

**Business need (APPA-C14-N-05):** The system shall reject a phone line number that is not four digits with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', and one that is '0000' with '<Phone Number 1 or 2>: Line number code cannot be zero'.

**As built today:** If a phone line number is entered that is not a 4-digit number, then the system shall reject the input with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.'

#### Acceptance criteria

1. If a phone line number is entered that is not a 4-digit number, then the system shall reject the input with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.' (rules APPA-BR-112)
2. GIVEN Phone Number 1 has line number '12A4' WHEN The user submits the changes THEN The input is rejected with 'Phone Number 1: Line number code must be A 4 digit number.' (APPA-C14-AC-10; APPA-BR-112)

### Requirement 11: APPA-REQ-F-085 (business rule)

**Business need (APPA-C14-N-05):** The system shall reject a phone line number that is not four digits with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', and one that is '0000' with '<Phone Number 1 or 2>: Line number code cannot be zero'.

**As built today:** If a phone line number is '0000', then the system shall reject the input with '<Phone Number 1 or 2>: Line number code cannot be zero'.

#### Acceptance criteria

1. If a phone line number is '0000', then the system shall reject the input with '<Phone Number 1 or 2>: Line number code cannot be zero'. (rules APPA-BR-113)
2. GIVEN Phone Number 2 has line number '0000' WHEN The user submits the changes THEN The input is rejected with 'Phone Number 2: Line number code cannot be zero' (APPA-C14-AC-11; APPA-BR-113)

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
