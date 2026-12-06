# Requirements: Validate phone numbers (APPA-C14)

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
