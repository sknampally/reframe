# Requirements: Validate customer profile changes (APPA-C18)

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
