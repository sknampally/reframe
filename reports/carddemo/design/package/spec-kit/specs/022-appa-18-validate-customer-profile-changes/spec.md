# Feature specification: Validate customer profile changes

**Feature:** APPA-C18 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C18)

As a staff user, I want the changes I enter to an account's customer profile checked before they can be saved, so that only valid data reaches the account and customer records.

Validates the customer profile changes a staff user makes to an account (SSN, date of birth, FICO score, state, ZIP and phone line number) and decides whether the changes are ready to confirm. It must never let invalid data through to confirmation. It must report 'no change' when nothing was edited, and must keep fields open for correction when any check fails.

**Acceptance scenarios:**

1. **Given** SSN: 912-34-5678, **when** the account update processes these inputs, **then** Rejected with the same message (APPA-C18-AC-01)
2. **Given** SSN: 123-45-6789, **when** the account update processes these inputs, **then** Accepted (APPA-C18-AC-02)
3. **Given** Date of birth: 1980-06-15, **when** the account update processes these inputs, **then** Accepted (APPA-C18-AC-03)
4. **Given** FICO score: 720, **when** the account update processes these inputs, **then** Accepted (APPA-C18-AC-04)
5. **Given** State: NY, **when** the Account Update processes these inputs, **then** State accepted (APPA-C18-AC-05)
6. **Given** State: NY; Zip: 90210, **when** the Account Update processes these inputs, **then** Changes rejected with 'Invalid zip code for state'; State and Zip both flagged (APPA-C18-AC-06)
7. **Given** State: NY; Zip: 10001, **when** the Account Update processes these inputs, **then** Combination accepted (APPA-C18-AC-07)
8. **Given** State: NY; Zip: 10001; All other fields: valid, **when** the Account Update processes these inputs, **then** Changes held for confirmation (APPA-C18-AC-08)
9. **Given** State: NY; Zip: 90210, **when** the Account Update processes these inputs, **then** Changes not held for confirmation; 'Invalid zip code for state' shown (APPA-C18-AC-09)
10. **Given** Screen state: 'S'; Credit limit: changed to 'ABC'; Key: Enter, **when** the account update screen processes these inputs, **then** State becomes 'E'; the details are shown again with the error for correction and nothing is saved. (APPA-C18-AC-10)
11. **Given** Screen state: 'E'; Credit limit: corrected to 5000.00, all other checks pass; Key: Enter, **when** the account update screen processes these inputs, **then** The changes are checked again and the state becomes 'N'. (APPA-C18-AC-11)
12. **Given** Screen state: 'S'; Credit limit: changed from 2000.00 to 5000.00 (valid); Key: Enter, **when** the account update screen processes these inputs, **then** State 'N'; message 'Changes validated.Press F5 to save'; fields are protected. (APPA-C18-AC-12)
13. **Given** On the Update account screen, Phone Number 1 has area code '212' and prefix '555' but the line number is blank, **when** The user submits the changes, **then** The input is rejected with 'Phone Number 1: Line number code must be supplied.' (APPA-C18-AC-13)
14. **Given** The customer's SSN is changed to first part '123', 4th & 5th part blank and last part '0000', **when** The user submits the changes, **then** The change is rejected, both the 4th & 5th part and the last part are flagged, and the message shown is 'SSN 4th & 5th chars must be supplied.' (APPA-C18-AC-14)
15. **Given** The customer's SSN is changed to first part '1A3', 4th & 5th part '45' and last part '6789', **when** The user submits the changes, **then** The change is rejected with 'SSN: First 3 chars must be all numeric.' (APPA-C18-AC-15)
16. **Given** The customer's FICO score is changed to '000', **when** The user submits the changes, **then** The change is rejected with 'FICO Score must not be zero.' (APPA-C18-AC-16)
17. **Given** The customer's FICO score is changed to '900', **when** The user submits the changes, **then** The change is rejected with 'FICO Score: should be between 300 and 850' (APPA-C18-AC-17)
18. **Given** An account's details have been fetched and are shown for editing, and the user has changed no value, **when** The user submits the screen, **then** The update stays where it was, nothing is validated or saved, and 'No change detected with respect to values fetched.' is shown (APPA-C18-AC-18)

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

### Functional requirements

- **APPA-REQ-F-096** (business rule): The system shall require a phone number's line number once any part of the number is given, rejecting it with '<Phone Number 1 or 2>: Line number code must be supplied.' *As built today:* If any part of a phone number is entered but the line number is blank, then the system shall reject the input with '<Phone Number 1 or 2>: Line number code must be supplied.' Rules: APPA-BR-127.
- **APPA-REQ-F-097** (business rule): The system shall require a Social Security number made of three numeric, non-zero parts (3, 2 and 4 digits), checking every part and reporting '<part> must be supplied.', '<part> must be all numeric.' or '<part> must not be zero.' for 'SSN: First 3 chars', 'SSN 4th & 5th chars' or 'SSN Last 4 chars', and shall reject a first part of 666 or 900 to 999 with 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'. *As built today:* If the first three digits of a customer's SSN are 666 or between 900 and 999, then the system shall reject the change with 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'. Rules: APPA-BR-128.
- **APPA-REQ-F-098** (business rule): The system shall require a Social Security number made of three numeric, non-zero parts (3, 2 and 4 digits), checking every part and reporting '<part> must be supplied.', '<part> must be all numeric.' or '<part> must not be zero.' for 'SSN: First 3 chars', 'SSN 4th & 5th chars' or 'SSN Last 4 chars', and shall reject a first part of 666 or 900 to 999 with 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'. *As built today:* If any of the three SSN parts (3, 2 and 4 digits) is blank, not all digits, or all zeros, then the system shall reject the change with '<part> must be supplied.', '<part> must be all numeric.' or '<part> must not be zero.' for 'SSN: First 3 chars', 'SSN 4th & 5th chars' or 'SSN Last 4 chars', checking each part whatever the result for the others. Rules: APPA-BR-129.
- **APPA-REQ-F-099** (business rule): The system shall accept only a valid calendar date in the past as the customer's date of birth, rejecting a date that is not in the past with 'Date of Birth:cannot be in the future '. *As built today:* If a changed customer's date of birth is not a valid calendar date, or is today or later, then the system shall reject the change, giving 'Date of Birth:cannot be in the future ' for a date that is not in the past. Rules: APPA-BR-130.
- **APPA-REQ-F-100** (business rule): The system shall require a three-digit, non-zero FICO score between 300 and 850, rejecting it with 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.' or 'FICO Score: should be between 300 and 850'. *As built today:* If a changed customer's FICO score is blank, not three digits, or zero, then the system shall reject it with 'FICO Score must be supplied.', 'FICO Score must be all numeric.' or 'FICO Score must not be zero.'. Rules: APPA-BR-131.
- **APPA-REQ-F-101** (business rule): The system shall require a three-digit, non-zero FICO score between 300 and 850, rejecting it with 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.' or 'FICO Score: should be between 300 and 850'. *As built today:* If a changed customer's FICO score is outside 300 to 850, then the system shall reject it with 'FICO Score: should be between 300 and 850'. Rules: APPA-BR-131.
- **APPA-REQ-F-102** (business rule): The system shall accept only a listed US state or territory code ('AL' through 'VI'), rejecting others with 'State: is not a valid state code', and only a ZIP code whose first two digits match the state (for example 'NY10', 'CA90'), rejecting others with 'Invalid zip code for state'; each message is shown only if no earlier message is showing. *As built today:* If the State entered passes the required-letters check but is not one of the listed US state or territory codes ('AL' through 'VI'), then the system shall reject the changes, mark State invalid and show 'State: is not a valid state code' if no earlier message is showing. Rules: APPA-BR-132.
- **APPA-REQ-F-103** (business rule): The system shall accept only a listed US state or territory code ('AL' through 'VI'), rejecting others with 'State: is not a valid state code', and only a ZIP code whose first two digits match the state (for example 'NY10', 'CA90'), rejecting others with 'Invalid zip code for state'; each message is shown only if no earlier message is showing. *As built today:* If State and Zip have both passed their own checks and the State followed by the first two Zip digits is not in the list of valid combinations (for example 'NY10', 'CA90'), then the system shall reject the changes, mark both State and Zip invalid and show 'Invalid zip code for state' if no earlier message is showing. Rules: APPA-BR-133.
- **APPA-REQ-F-104** (business rule): The system shall mark changed details that pass every check as validated and awaiting the user's confirmation, lock them against further editing and show 'Changes validated.Press F5 to save'. *As built today:* When all field and cross-field checks on the account update screen find no input error, the system shall mark the changes as valid and awaiting the user's confirmation. Rules: APPA-BR-134.
- **APPA-REQ-F-105** (business rule): The system shall keep changed details that fail any check open for correction, and prompt 'Update account details presented above.'. *As built today:* When the user has changed at least one value on the shown details and any field check fails, the system shall keep the changes marked as having errors (state 'E'), leave the fields open for correction and prompt 'Update account details presented above.'. Rules: APPA-BR-135.
- **APPA-REQ-F-106** (business rule): The system shall mark changed details that pass every check as validated and awaiting the user's confirmation, lock them against further editing and show 'Changes validated.Press F5 to save'. *As built today:* When the user has changed at least one value on the shown details and every field check passes, the system shall mark the changes as validated but not confirmed (state 'N'), lock all fields and show 'Changes validated.Press F5 to save'. Rules: APPA-BR-136.
- **APPA-REQ-F-107** (legacy interaction): The system shall tell the user 'No change detected with respect to values fetched.' when they submit details without changing any value, and leave the update where it was. *As built today:* When the user presses Enter on shown details without changing any value, the system shall leave the state unchanged and show 'No change detected with respect to values fetched.'. Rules: APPA-BR-137.

### Business rules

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

### Decision table gaps

None.
