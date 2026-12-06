# Feature specification: Validate phone numbers

**Feature:** APPA-C14 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C14)

As an operator, I want the customer's phone numbers to be optional but, if given, checked as valid North American numbers, so that stored phone numbers can be used to reach the customer.

Checks the customer's two phone numbers when an account profile is changed. A phone number can be left out completely. If any part is given, the area code, prefix and line number must each be present, numeric, non-zero and of the right length, and the area code must be a North American general-purpose code. It must never store a partly entered or impossible phone number.

**Acceptance scenarios:**

1. **Given** Phone Number 2 area code: (blank); Phone Number 2 prefix: (blank); Phone Number 2 line number: (blank), **when** the account update screen processes these inputs, **then** No phone error; Phone Number 2 is accepted as not supplied (APPA-C14-AC-01)
2. **Given** Phone Number 1 area code: 201; Phone Number 1 prefix: 555; Phone Number 1 line number: 1234, **when** the account update screen processes these inputs, **then** All three parts are marked valid (APPA-C14-AC-02)
3. **Given** Phone Number 1 area code: 201, **when** the account update screen processes these inputs, **then** Area code accepted (APPA-C14-AC-03)
4. **Given** On the Update account screen, Phone Number 1 has prefix '555' and line number '1234' but the area code is blank, **when** The user submits the changes, **then** The input is rejected with 'Phone Number 1: Area code must be supplied.' (APPA-C14-AC-04)
5. **Given** Phone Number 2 has area code '2A1', **when** The user submits the changes, **then** The input is rejected with 'Phone Number 2: Area code must be A 3 digit number.' (APPA-C14-AC-05)
6. **Given** Phone Number 1 has area code '000', **when** The user submits the changes, **then** The input is rejected with 'Phone Number 1: Area code cannot be zero' (APPA-C14-AC-06)
7. **Given** Phone Number 1 has area code '212' and line number '1234' but the prefix is blank, **when** The user submits the changes, **then** The input is rejected with 'Phone Number 1: Prefix code must be supplied.' (APPA-C14-AC-07)
8. **Given** Phone Number 1 has prefix '5X5', **when** The user submits the changes, **then** The input is rejected with 'Phone Number 1: Prefix code must be A 3 digit number.' (APPA-C14-AC-08)
9. **Given** Phone Number 2 has prefix '000', **when** The user submits the changes, **then** The input is rejected with 'Phone Number 2: Prefix code cannot be zero' (APPA-C14-AC-09)
10. **Given** Phone Number 1 has line number '12A4', **when** The user submits the changes, **then** The input is rejected with 'Phone Number 1: Line number code must be A 4 digit number.' (APPA-C14-AC-10)
11. **Given** Phone Number 2 has line number '0000', **when** The user submits the changes, **then** The input is rejected with 'Phone Number 2: Line number code cannot be zero' (APPA-C14-AC-11)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C14-N-01**: The system shall let each of the customer's two phone numbers be left out entirely (all parts blank or '*') without any error. (restates APPA-REQ-F-075)
- **APPA-C14-N-02**: The system shall check the area code, prefix and line number of a phone number separately and flag every part that fails, not only the first. (restates APPA-REQ-F-076)
- **APPA-C14-N-03**: The system shall require a phone number's area code once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Area code must be supplied.', '<Phone Number 1 or 2>: Area code must be A 3 digit number.', '<Phone Number 1 or 2>: Area code cannot be zero' or '<Phone Number 1 or 2>: Not valid North America general purpose area code' when it is missing, not three digits, '000', or not in the list of North American general-purpose area codes. (restates APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080)
- **APPA-C14-N-04**: The system shall require a phone number's prefix once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Prefix code must be supplied.', '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' or '<Phone Number 1 or 2>: Prefix code cannot be zero' when it is missing, not three digits, or '000'. (restates APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083)
- **APPA-C14-N-05**: The system shall reject a phone line number that is not four digits with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', and one that is '0000' with '<Phone Number 1 or 2>: Line number code cannot be zero'. (restates APPA-REQ-F-084, APPA-REQ-F-085)

## Requirements

### Functional requirements

- **APPA-REQ-F-075** (business rule): The system shall let each of the customer's two phone numbers be left out entirely (all parts blank or '*') without any error. *As built today:* When the area code, prefix and line number of Phone Number 1 or Phone Number 2 are all left blank (or '*'), the system shall treat that phone number as not supplied and accept it without any phone error. Rules: APPA-BR-103.
- **APPA-REQ-F-076** (business rule): The system shall check the area code, prefix and line number of a phone number separately and flag every part that fails, not only the first. *As built today:* When a phone number is checked, the system shall check the area code, prefix and line number separately, mark each part that passes as valid, and carry on to the next part after a failure. Rules: APPA-BR-104.
- **APPA-REQ-F-077** (business rule): The system shall require a phone number's area code once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Area code must be supplied.', '<Phone Number 1 or 2>: Area code must be A 3 digit number.', '<Phone Number 1 or 2>: Area code cannot be zero' or '<Phone Number 1 or 2>: Not valid North America general purpose area code' when it is missing, not three digits, '000', or not in the list of North American general-purpose area codes. *As built today:* If any part of a phone number is entered but the area code is blank, then the system shall reject the input with '<Phone Number 1 or 2>: Area code must be supplied.' Rules: APPA-BR-105.
- **APPA-REQ-F-078** (business rule): The system shall require a phone number's area code once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Area code must be supplied.', '<Phone Number 1 or 2>: Area code must be A 3 digit number.', '<Phone Number 1 or 2>: Area code cannot be zero' or '<Phone Number 1 or 2>: Not valid North America general purpose area code' when it is missing, not three digits, '000', or not in the list of North American general-purpose area codes. *As built today:* If a phone area code is entered that is not a 3-digit number, then the system shall reject the input with '<Phone Number 1 or 2>: Area code must be A 3 digit number.' Rules: APPA-BR-106.
- **APPA-REQ-F-079** (business rule): The system shall require a phone number's area code once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Area code must be supplied.', '<Phone Number 1 or 2>: Area code must be A 3 digit number.', '<Phone Number 1 or 2>: Area code cannot be zero' or '<Phone Number 1 or 2>: Not valid North America general purpose area code' when it is missing, not three digits, '000', or not in the list of North American general-purpose area codes. *As built today:* If a phone area code is '000', then the system shall reject the input with '<Phone Number 1 or 2>: Area code cannot be zero'. Rules: APPA-BR-107.
- **APPA-REQ-F-080** (business rule): The system shall require a phone number's area code once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Area code must be supplied.', '<Phone Number 1 or 2>: Area code must be A 3 digit number.', '<Phone Number 1 or 2>: Area code cannot be zero' or '<Phone Number 1 or 2>: Not valid North America general purpose area code' when it is missing, not three digits, '000', or not in the list of North American general-purpose area codes. *As built today:* If a numeric, non-zero phone area code is not in the fixed list of North American general-purpose area codes (a list of specific codes between '201' and '989' that leaves out codes such as '211' and '911'), then the system shall reject the input with '<Phone Number 1 or 2>: Not valid North America general purpose area code'. Rules: APPA-BR-108.
- **APPA-REQ-F-081** (business rule): The system shall require a phone number's prefix once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Prefix code must be supplied.', '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' or '<Phone Number 1 or 2>: Prefix code cannot be zero' when it is missing, not three digits, or '000'. *As built today:* If any part of a phone number is entered but the prefix is blank, then the system shall reject the input with '<Phone Number 1 or 2>: Prefix code must be supplied.' Rules: APPA-BR-109.
- **APPA-REQ-F-082** (business rule): The system shall require a phone number's prefix once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Prefix code must be supplied.', '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' or '<Phone Number 1 or 2>: Prefix code cannot be zero' when it is missing, not three digits, or '000'. *As built today:* If a phone prefix is entered that is not a 3-digit number, then the system shall reject the input with '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' Rules: APPA-BR-110.
- **APPA-REQ-F-083** (business rule): The system shall require a phone number's prefix once any part of the number is given, and shall reject it with '<Phone Number 1 or 2>: Prefix code must be supplied.', '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' or '<Phone Number 1 or 2>: Prefix code cannot be zero' when it is missing, not three digits, or '000'. *As built today:* If a phone prefix is '000', then the system shall reject the input with '<Phone Number 1 or 2>: Prefix code cannot be zero'. Rules: APPA-BR-111.
- **APPA-REQ-F-084** (business rule): The system shall reject a phone line number that is not four digits with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', and one that is '0000' with '<Phone Number 1 or 2>: Line number code cannot be zero'. *As built today:* If a phone line number is entered that is not a 4-digit number, then the system shall reject the input with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.' Rules: APPA-BR-112.
- **APPA-REQ-F-085** (business rule): The system shall reject a phone line number that is not four digits with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', and one that is '0000' with '<Phone Number 1 or 2>: Line number code cannot be zero'. *As built today:* If a phone line number is '0000', then the system shall reject the input with '<Phone Number 1 or 2>: Line number code cannot be zero'. Rules: APPA-BR-113.

### Business rules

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

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSLKPCDY (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDPY (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-103, APPA-BR-113, APPA-BR-108, APPA-BR-111.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-103, APPA-BR-113, APPA-BR-108, APPA-BR-111.
- DEF-038: Is this intended? The check for a phone left blank tests the area code twice and never tests the line number for spaces: the third condition reads 'area code = spaces OR line number = low-values', where it should check the line number. Because blank screen fields are turned into low-values before this check, the slip has no visible effect today. (Subject-matter expert) On APPA-BR-103, APPA-BR-112, APPA-BR-113, APPA-BR-104, APPA-BR-105, APPA-BR-106, APPA-BR-107, APPA-BR-108, APPA-BR-109, APPA-BR-110, APPA-BR-111.

### Decision table gaps

- Phone number part checks: Area code and prefix have a 'must be supplied' rule, but no rule says what happens when only the line number is left blank; confirm the expected message.
