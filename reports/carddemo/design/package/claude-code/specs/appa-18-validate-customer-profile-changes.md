# Validate customer profile changes (APPA-C18)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Validates the customer profile changes a staff user makes to an account (SSN, date of birth, FICO score, state, ZIP and phone line number) and decides whether the changes are ready to confirm. It must never let invalid data through to confirmation. It must report 'no change' when nothing was edited, and must keep fields open for correction when any check fails.

**User story:** As a staff user, I want the changes I enter to an account's customer profile checked before they can be saved, so that only valid data reaches the account and customer records.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C18-N-01**: The system shall require a phone number's line number once any part of the number is given, rejecting it with '<Phone Number 1 or 2>: Line number code must be supplied.' (restates APPA-REQ-F-096)
- **APPA-C18-N-02**: The system shall require a Social Security number made of three numeric, non-zero parts (3, 2 and 4 digits), checking every part and reporting '<part> must be supplied.', '<part> must be all numeric.' or '<part> must not be zero.' for 'SSN: First 3 chars', 'SSN 4th & 5th chars' or 'SSN Last 4 chars', and shall reject a first part of 666 or 900 to 999 with 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'. (restates APPA-REQ-F-097, APPA-REQ-F-098)
- **APPA-C18-N-03**: The system shall accept only a valid calendar date in the past as the customer's date of birth, rejecting a date that is not in the past with 'Date of Birth:cannot be in the future '. (restates APPA-REQ-F-099)
- **APPA-C18-N-04**: The system shall require a three-digit, non-zero FICO score between 300 and 850, rejecting it with 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.' or 'FICO Score: should be between 300 and 850'. (restates APPA-REQ-F-100, APPA-REQ-F-101)
- **APPA-C18-N-05**: The system shall accept only a listed US state or territory code ('AL' through 'VI'), rejecting others with 'State: is not a valid state code', and only a ZIP code whose first two digits match the state (for example 'NY10', 'CA90'), rejecting others with 'Invalid zip code for state'; each message is shown only if no earlier message is showing. (restates APPA-REQ-F-102, APPA-REQ-F-103)
- **APPA-C18-N-06**: The system shall mark changed details that pass every check as validated and awaiting the user's confirmation, lock them against further editing and show 'Changes validated.Press F5 to save'. (restates APPA-REQ-F-104, APPA-REQ-F-106)
- **APPA-C18-N-07**: The system shall keep changed details that fail any check open for correction, and prompt 'Update account details presented above.'. (restates APPA-REQ-F-105)
- **APPA-C18-N-08**: The system shall tell the user 'No change detected with respect to values fetched.' when they submit details without changing any value, and leave the update where it was. (restates APPA-REQ-F-107)

## Requirements

### Requirement 1: APPA-REQ-F-096 (business rule)

**Business need (APPA-C18-N-01):** The system shall require a phone number's line number once any part of the number is given, rejecting it with '<Phone Number 1 or 2>: Line number code must be supplied.'

**As built today:** If any part of a phone number is entered but the line number is blank, then the system shall reject the input with '<Phone Number 1 or 2>: Line number code must be supplied.'

#### Acceptance criteria

1. If any part of a phone number is entered but the line number is blank, then the system shall reject the input with '<Phone Number 1 or 2>: Line number code must be supplied.' (rules APPA-BR-127)
2. GIVEN On the Update account screen, Phone Number 1 has area code '212' and prefix '555' but the line number is blank WHEN The user submits the changes THEN The input is rejected with 'Phone Number 1: Line number code must be supplied.' (APPA-C18-AC-13; APPA-BR-127)

### Requirement 2: APPA-REQ-F-097 (business rule)

**Business need (APPA-C18-N-02):** The system shall require a Social Security number made of three numeric, non-zero parts (3, 2 and 4 digits), checking every part and reporting '<part> must be supplied.', '<part> must be all numeric.' or '<part> must not be zero.' for 'SSN: First 3 chars', 'SSN 4th & 5th chars' or 'SSN Last 4 chars', and shall reject a first part of 666 or 900 to 999 with 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'.

**As built today:** If the first three digits of a customer's SSN are 666 or between 900 and 999, then the system shall reject the change with 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'.

#### Acceptance criteria

1. If the first three digits of a customer's SSN are 666 or between 900 and 999, then the system shall reject the change with 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'. (rules APPA-BR-128)
2. GIVEN SSN: 912-34-5678 WHEN the account update processes these inputs THEN Rejected with the same message (APPA-C18-AC-01; APPA-BR-128)
3. GIVEN SSN: 123-45-6789 WHEN the account update processes these inputs THEN Accepted (APPA-C18-AC-02; APPA-BR-128)

### Requirement 3: APPA-REQ-F-098 (business rule)

**Business need (APPA-C18-N-02):** The system shall require a Social Security number made of three numeric, non-zero parts (3, 2 and 4 digits), checking every part and reporting '<part> must be supplied.', '<part> must be all numeric.' or '<part> must not be zero.' for 'SSN: First 3 chars', 'SSN 4th & 5th chars' or 'SSN Last 4 chars', and shall reject a first part of 666 or 900 to 999 with 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'.

**As built today:** If any of the three SSN parts (3, 2 and 4 digits) is blank, not all digits, or all zeros, then the system shall reject the change with '<part> must be supplied.', '<part> must be all numeric.' or '<part> must not be zero.' for 'SSN: First 3 chars', 'SSN 4th & 5th chars' or 'SSN Last 4 chars', checking each part whatever the result for the others.

#### Acceptance criteria

1. If any of the three SSN parts (3, 2 and 4 digits) is blank, not all digits, or all zeros, then the system shall reject the change with '<part> must be supplied.', '<part> must be all numeric.' or '<part> must not be zero.' for 'SSN: First 3 chars', 'SSN 4th & 5th chars' or 'SSN Last 4 chars', checking each part whatever the result for the others. (rules APPA-BR-129)
2. GIVEN The customer's SSN is changed to first part '123', 4th & 5th part blank and last part '0000' WHEN The user submits the changes THEN The change is rejected, both the 4th & 5th part and the last part are flagged, and the message shown is 'SSN 4th & 5th chars must be supplied.' (APPA-C18-AC-14; APPA-BR-129)
3. GIVEN The customer's SSN is changed to first part '1A3', 4th & 5th part '45' and last part '6789' WHEN The user submits the changes THEN The change is rejected with 'SSN: First 3 chars must be all numeric.' (APPA-C18-AC-15; APPA-BR-129)

### Requirement 4: APPA-REQ-F-099 (business rule)

**Business need (APPA-C18-N-03):** The system shall accept only a valid calendar date in the past as the customer's date of birth, rejecting a date that is not in the past with 'Date of Birth:cannot be in the future '.

**As built today:** If a changed customer's date of birth is not a valid calendar date, or is today or later, then the system shall reject the change, giving 'Date of Birth:cannot be in the future ' for a date that is not in the past.

#### Acceptance criteria

1. If a changed customer's date of birth is not a valid calendar date, or is today or later, then the system shall reject the change, giving 'Date of Birth:cannot be in the future ' for a date that is not in the past. (rules APPA-BR-130)
2. GIVEN Date of birth: 1980-06-15 WHEN the account update processes these inputs THEN Accepted (APPA-C18-AC-03; APPA-BR-130)

### Requirement 5: APPA-REQ-F-100 (business rule)

**Business need (APPA-C18-N-04):** The system shall require a three-digit, non-zero FICO score between 300 and 850, rejecting it with 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.' or 'FICO Score: should be between 300 and 850'.

**As built today:** If a changed customer's FICO score is blank, not three digits, or zero, then the system shall reject it with 'FICO Score must be supplied.', 'FICO Score must be all numeric.' or 'FICO Score must not be zero.'.

#### Acceptance criteria

1. If a changed customer's FICO score is blank, not three digits, or zero, then the system shall reject it with 'FICO Score must be supplied.', 'FICO Score must be all numeric.' or 'FICO Score must not be zero.'. (rules APPA-BR-131)
2. GIVEN FICO score: 720 WHEN the account update processes these inputs THEN Accepted (APPA-C18-AC-04; APPA-BR-131)
3. GIVEN The customer's FICO score is changed to '000' WHEN The user submits the changes THEN The change is rejected with 'FICO Score must not be zero.' (APPA-C18-AC-16; APPA-BR-131)

### Requirement 6: APPA-REQ-F-101 (business rule)

**Business need (APPA-C18-N-04):** The system shall require a three-digit, non-zero FICO score between 300 and 850, rejecting it with 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.' or 'FICO Score: should be between 300 and 850'.

**As built today:** If a changed customer's FICO score is outside 300 to 850, then the system shall reject it with 'FICO Score: should be between 300 and 850'.

#### Acceptance criteria

1. If a changed customer's FICO score is outside 300 to 850, then the system shall reject it with 'FICO Score: should be between 300 and 850'. (rules APPA-BR-131)
2. GIVEN FICO score: 720 WHEN the account update processes these inputs THEN Accepted (APPA-C18-AC-04; APPA-BR-131)
3. GIVEN The customer's FICO score is changed to '900' WHEN The user submits the changes THEN The change is rejected with 'FICO Score: should be between 300 and 850' (APPA-C18-AC-17; APPA-BR-131)

### Requirement 7: APPA-REQ-F-102 (business rule)

**Business need (APPA-C18-N-05):** The system shall accept only a listed US state or territory code ('AL' through 'VI'), rejecting others with 'State: is not a valid state code', and only a ZIP code whose first two digits match the state (for example 'NY10', 'CA90'), rejecting others with 'Invalid zip code for state'; each message is shown only if no earlier message is showing.

**As built today:** If the State entered passes the required-letters check but is not one of the listed US state or territory codes ('AL' through 'VI'), then the system shall reject the changes, mark State invalid and show 'State: is not a valid state code' if no earlier message is showing.

#### Acceptance criteria

1. If the State entered passes the required-letters check but is not one of the listed US state or territory codes ('AL' through 'VI'), then the system shall reject the changes, mark State invalid and show 'State: is not a valid state code' if no earlier message is showing. (rules APPA-BR-132)
2. GIVEN State: NY WHEN the Account Update processes these inputs THEN State accepted (APPA-C18-AC-05; APPA-BR-132)

### Requirement 8: APPA-REQ-F-103 (business rule)

**Business need (APPA-C18-N-05):** The system shall accept only a listed US state or territory code ('AL' through 'VI'), rejecting others with 'State: is not a valid state code', and only a ZIP code whose first two digits match the state (for example 'NY10', 'CA90'), rejecting others with 'Invalid zip code for state'; each message is shown only if no earlier message is showing.

**As built today:** If State and Zip have both passed their own checks and the State followed by the first two Zip digits is not in the list of valid combinations (for example 'NY10', 'CA90'), then the system shall reject the changes, mark both State and Zip invalid and show 'Invalid zip code for state' if no earlier message is showing.

#### Acceptance criteria

1. If State and Zip have both passed their own checks and the State followed by the first two Zip digits is not in the list of valid combinations (for example 'NY10', 'CA90'), then the system shall reject the changes, mark both State and Zip invalid and show 'Invalid zip code for state' if no earlier message is showing. (rules APPA-BR-133)
2. GIVEN State: NY; Zip: 90210 WHEN the Account Update processes these inputs THEN Changes rejected with 'Invalid zip code for state'; State and Zip both flagged (APPA-C18-AC-06; APPA-BR-133)
3. GIVEN State: NY; Zip: 10001 WHEN the Account Update processes these inputs THEN Combination accepted (APPA-C18-AC-07; APPA-BR-133)

### Requirement 9: APPA-REQ-F-104 (business rule)

**Business need (APPA-C18-N-06):** The system shall mark changed details that pass every check as validated and awaiting the user's confirmation, lock them against further editing and show 'Changes validated.Press F5 to save'.

**As built today:** When all field and cross-field checks on the account update screen find no input error, the system shall mark the changes as valid and awaiting the user's confirmation.

#### Acceptance criteria

1. When all field and cross-field checks on the account update screen find no input error, the system shall mark the changes as valid and awaiting the user's confirmation. (rules APPA-BR-134)
2. GIVEN State: NY; Zip: 10001; All other fields: valid WHEN the Account Update processes these inputs THEN Changes held for confirmation (APPA-C18-AC-08; APPA-BR-134)
3. GIVEN State: NY; Zip: 90210 WHEN the Account Update processes these inputs THEN Changes not held for confirmation; 'Invalid zip code for state' shown (APPA-C18-AC-09; APPA-BR-134)

### Requirement 10: APPA-REQ-F-105 (business rule)

**Business need (APPA-C18-N-07):** The system shall keep changed details that fail any check open for correction, and prompt 'Update account details presented above.'.

**As built today:** When the user has changed at least one value on the shown details and any field check fails, the system shall keep the changes marked as having errors (state 'E'), leave the fields open for correction and prompt 'Update account details presented above.'.

#### Acceptance criteria

1. When the user has changed at least one value on the shown details and any field check fails, the system shall keep the changes marked as having errors (state 'E'), leave the fields open for correction and prompt 'Update account details presented above.'. (rules APPA-BR-135)
2. GIVEN Screen state: 'S'; Credit limit: changed to 'ABC'; Key: Enter WHEN the account update screen processes these inputs THEN State becomes 'E'; the details are shown again with the error for correction and nothing is saved. (APPA-C18-AC-10; APPA-BR-135)
3. GIVEN Screen state: 'E'; Credit limit: corrected to 5000.00, all other checks pass; Key: Enter WHEN the account update screen processes these inputs THEN The changes are checked again and the state becomes 'N'. (APPA-C18-AC-11; APPA-BR-135)

### Requirement 11: APPA-REQ-F-106 (business rule)

**Business need (APPA-C18-N-06):** The system shall mark changed details that pass every check as validated and awaiting the user's confirmation, lock them against further editing and show 'Changes validated.Press F5 to save'.

**As built today:** When the user has changed at least one value on the shown details and every field check passes, the system shall mark the changes as validated but not confirmed (state 'N'), lock all fields and show 'Changes validated.Press F5 to save'.

#### Acceptance criteria

1. When the user has changed at least one value on the shown details and every field check passes, the system shall mark the changes as validated but not confirmed (state 'N'), lock all fields and show 'Changes validated.Press F5 to save'. (rules APPA-BR-136)
2. GIVEN Screen state: 'S'; Credit limit: changed from 2000.00 to 5000.00 (valid); Key: Enter WHEN the account update screen processes these inputs THEN State 'N'; message 'Changes validated.Press F5 to save'; fields are protected. (APPA-C18-AC-12; APPA-BR-136) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: APPA-REQ-F-107 (legacy interaction)

**Business need (APPA-C18-N-08):** The system shall tell the user 'No change detected with respect to values fetched.' when they submit details without changing any value, and leave the update where it was.

**As built today:** When the user presses Enter on shown details without changing any value, the system shall leave the state unchanged and show 'No change detected with respect to values fetched.'.

#### Acceptance criteria

1. When the user presses Enter on shown details without changing any value, the system shall leave the state unchanged and show 'No change detected with respect to values fetched.'. (rules APPA-BR-137)
2. GIVEN An account's details have been fetched and are shown for editing, and the user has changed no value WHEN The user submits the screen THEN The update stays where it was, nothing is validated or saved, and 'No change detected with respect to values fetched.' is shown (APPA-C18-AC-18; APPA-BR-137)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Fix these before saving | message | After Review: every failing field listed with its message, each a link that moves focus to the field (the legacy showed only the first) |  |  | APPA-REQ-F-105 |
| SSN | text | NNN-NN-NNNN in one field, masked until focused | Each part: '<part> must be supplied.', '<part> must be all numeric.', '<part> must not be zero.'; 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999' |  | APPA-REQ-F-097, APPA-REQ-F-098 |
| Date of Birth | date | Date of Birth as one date (picker or typed YYYY-MM-DD) | 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future ' |  | APPA-REQ-F-099 |
| FICO score | number | 3 digits | 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.'; outside 300-850: 'FICO Score: should be between 300 and 850' |  | APPA-REQ-F-100, APPA-REQ-F-101 |
| State | select | US state or territory codes AL-VI | 'State must be supplied.'; 'State: is not a valid state code'; with ZIP: 'Invalid zip code for state' |  | APPA-REQ-F-102, APPA-REQ-F-103 |
| ZIP code | text | 5 digits | 'Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'; with State: 'Invalid zip code for state' |  | APPA-REQ-F-103 |
| Phone 1 (optional) | text | (AAA) BBB-CCCC in one field | Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero' |  | APPA-REQ-F-096 |
| Phone 2 (optional) | text | (AAA) BBB-CCCC in one field | Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero' |  |  |
| Review changes | button | Runs every field and cross-field check; when all pass opens the confirm dialog (the dialog replaces 'Changes validated.Press F5 to save') | Nothing changed: 'No change detected with respect to values fetched.' |  | APPA-REQ-F-104, APPA-REQ-F-106, APPA-REQ-F-107 |

Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- APPA-BR-137 Request confirmation of valid changes: an exit key.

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
| APPA-BR-127 | Reject missing phone line number | business rule | WHEN any part of a phone number is entered but the line number is blank, THE account update screen SHALL reject the input with '<Phone Number 1 or 2>: Line number code must be supplied.' | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-128 | Validate social security number parts | business rule | WHEN the first three digits of a customer's SSN are 666 or between 900 and 999, THE account update SHALL reject the change with the message 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'. | high | app/cbl/COACTUPC.cbl:117-123, app/cbl/COACTUPC.cbl:2431-2491, app/cbl/COACTUPC.cbl:2109-2175, app/cbl/COACTUPC.cbl:1529-1556 |
| APPA-BR-129 | Validate social security number parts | business rule | WHEN any of the three SSN parts (3, 2 and 4 digits) is blank, not all digits, or all zeros, THE account update SHALL reject the change with '<part> must be supplied.', '<part> must be all numeric.' or '<part> must not be zero.', where the part is 'SSN: First 3 chars', 'SSN 4th & 5th chars' or 'SSN Last 4 chars'; each part is checked whatever the result for the others. | high | app/cbl/COACTUPC.cbl:117-123, app/cbl/COACTUPC.cbl:2431-2491, app/cbl/COACTUPC.cbl:2109-2175, app/cbl/COACTUPC.cbl:1529-1556 |
| APPA-BR-130 | Validate SSN, birth date and credit score | business rule | WHEN a changed customer's date of birth is not a valid calendar date, or is today or later, THE account update SHALL reject the change; a date that is not in the past gives the message 'Date of Birth:cannot be in the future '. | high | app/cbl/COACTUPC.cbl:117-123, app/cbl/COACTUPC.cbl:2431-2491, app/cbl/COACTUPC.cbl:2109-2175, app/cbl/COACTUPC.cbl:1529-1556 |
| APPA-BR-131 | Validate SSN, birth date and credit score | business rule | WHEN a changed customer's FICO score is blank, not three digits, or zero, THE account update SHALL reject it ('FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.'), and WHEN it is outside 300 to 850 SHALL reject it with 'FICO Score: should be between 300 and 850'. | high | app/cbl/COACTUPC.cbl:117-123, app/cbl/COACTUPC.cbl:2431-2491, app/cbl/COACTUPC.cbl:2109-2175, app/cbl/COACTUPC.cbl:1529-1556 |
| APPA-BR-132 | Validate US state code | business rule | WHEN the State entered passes the required-letters check but is not one of the listed US state or territory codes ('AL' through 'VI'), THE Account Update SHALL reject the changes, mark State invalid and show 'State: is not a valid state code' if no earlier message is showing. | high | app/cbl/COACTUPC.cbl:1593-1611, app/cbl/COACTUPC.cbl:1665-1675, app/cbl/COACTUPC.cbl:2493-2512, app/cbl/COACTUPC.cbl:2536-2560 |
| APPA-BR-133 | Validate state and ZIP prefix combination | business rule | WHEN both State and Zip have passed their own checks and the State followed by the first two Zip digits is not in the list of valid combinations (for example 'NY10', 'CA90'), THE Account Update SHALL reject the changes, mark both State and Zip invalid and show 'Invalid zip code for state' if no earlier message is showing. | high | app/cbl/COACTUPC.cbl:1593-1611, app/cbl/COACTUPC.cbl:1665-1675, app/cbl/COACTUPC.cbl:2493-2512, app/cbl/COACTUPC.cbl:2536-2560 |
| APPA-BR-134 | Cross-check state and zip, accept edits | business rule | WHEN all field and cross-field checks on the account update screen find no input error, THE Account Update SHALL mark the changes as valid and awaiting the user's confirmation. | high | app/cbl/COACTUPC.cbl:1593-1611, app/cbl/COACTUPC.cbl:1665-1675, app/cbl/COACTUPC.cbl:2493-2512, app/cbl/COACTUPC.cbl:2536-2560 |
| APPA-BR-135 | Set edit verdict for entered changes | business rule | WHEN the user has changed at least one value on the shown details and any field check fails, THE account update screen SHALL keep the changes marked as having errors (state 'E'), leave the fields open for correction and prompt 'Update account details presented above.'. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |
| APPA-BR-136 | Set edit verdict for entered changes | business rule | WHEN the user has changed at least one value on the shown details and every field check passes, THE account update screen SHALL mark the changes as validated but not confirmed (state 'N'), lock all fields and show 'Changes validated.Press F5 to save'. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |
| APPA-BR-137 | Request confirmation of valid changes | legacy interaction | WHEN the user presses Enter on shown details without changing any value, THE account update screen SHALL leave the state unchanged and show 'No change detected with respect to values fetched.'. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |

### Worked examples

- APPA-BR-128: SSN = 912-34-5678 → Rejected with the same message
- APPA-BR-128: SSN = 123-45-6789 → Accepted
- APPA-BR-130: Date of birth = 1980-06-15 → Accepted
- APPA-BR-131: FICO score = 720 → Accepted
- APPA-BR-132: State = NY → State accepted
- APPA-BR-133: State = NY; Zip = 90210 → Changes rejected with 'Invalid zip code for state'; State and Zip both flagged
- APPA-BR-133: State = NY; Zip = 10001 → Combination accepted
- APPA-BR-134: State = NY; Zip = 10001; All other fields = valid → Changes held for confirmation
- APPA-BR-134: State = NY; Zip = 90210 → Changes not held for confirmation; 'Invalid zip code for state' shown
- APPA-BR-135: Screen state = 'S'; Credit limit = changed to 'ABC'; Key = Enter → State becomes 'E'; the details are shown again with the error for correction and nothing is saved.
- APPA-BR-135: Screen state = 'E'; Credit limit = corrected to 5000.00, all other checks pass; Key = Enter → The changes are checked again and the state becomes 'N'.
- APPA-BR-136: Screen state = 'S'; Credit limit = changed from 2000.00 to 5000.00 (valid); Key = Enter → State 'N'; message 'Changes validated.Press F5 to save'; fields are protected.
- APPA-BR-137: Screen state = 'S'; Values = all as fetched; Key = Enter → State stays 'S'; message 'No change detected with respect to values fetched.'

## Decision tables

#### Edit verdict for entered changes

| At least one value changed | Every field check passes | Update state and message | Rule |
|---|---|---|---|
| Yes | No | State 'E', fields open for correction, prompt 'Update account details presented above.' | APPA-BR-135 |
| Yes | Yes | State 'N', all fields locked, 'Changes validated.Press F5 to save' | APPA-BR-136 |
| No | - | State unchanged, 'No change detected with respect to values fetched.' | APPA-BR-137 |


## Design notes

None.

## Open questions

- SME-062: When the account update screen cannot find the customer record for an account, should it stop retrieving details and block the operator from editing that account? (Business analyst, account servicing) On APPA-BR-136.
- SME-063: When an account update is saved, the account record is written first and then the customer record. If the customer write fails, must the account change be undone too, so that both are saved together or neither is? (Solution architect) On APPA-BR-136.
- SME-064: Which state and ZIP-code prefix combinations are valid (for example 'CA90', 'NY10'), what is the full list, and who maintains it? (Data governance) On APPA-BR-136.
- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-127, APPA-BR-129, APPA-BR-132, APPA-BR-133, APPA-BR-136.
- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-136.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-136.
- SME-068: On the account update screen, the error message says the account number must be an 11-digit non-zero number, but only blank, non-numeric and zero values are rejected. Should exactly 11 digits be required? (Business analyst, account servicing) On APPA-BR-136.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-127, APPA-BR-129, APPA-BR-132, APPA-BR-133.
- SME-072: Do the stages of an account update as described (find the account, edit, validate, confirm, save) and the moves between them match how account updates should work? (Business analyst) On APPA-BR-137.
- DEF-038: Is this intended? The check for a phone left blank tests the area code twice and never tests the line number for spaces: the third condition reads 'area code = spaces OR line number = low-values', where it should check the line number. Because blank screen fields are turned into low-values before this check, the slip has no visible effect today. (Subject-matter expert) On APPA-BR-127.
- DEF-056: Is this intended? When F5 save cannot lock the customer record (or any save error arrives while another message is already set), the save outcome matches none of the lock, update-failed or changed-by-someone cases and falls to 'otherwise', so the screen is marked 'C' and shows 'Changes committed to database' although nothing was rewritten. Separately, the decision's branch for state 'C' is unreachable because the main program resets 'C' first. (Subject-matter expert) On APPA-BR-135, APPA-BR-136, APPA-BR-137.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (18 in all).
