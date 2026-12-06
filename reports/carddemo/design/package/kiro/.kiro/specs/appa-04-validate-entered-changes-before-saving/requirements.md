# Requirements: Validate entered changes before saving (APPA-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Checks every account and customer field once the operator has changed anything, marks each field that fails and shows the first problem, and only when everything passes asks the operator to confirm the save. It must never let invalid details reach the account or customer record: a wrong status, an invalid date, a future birth date, a FICO score outside 300 to 850 or a missing first address line all stop the save.

**User story:** As a staff operator, I want my changed account and customer details checked and confirmed before saving, so that only valid details are written to the account and customer records.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C04-N-01**: The system shall check every account and customer field whenever the operator has changed any of them and the changes are not already validated or saved, mark each field that fails, show the message of the first failure, and skip the checks when nothing has changed or the changes are already validated or saved. (restates APPA-REQ-F-022, APPA-REQ-F-024)
- **APPA-C04-N-02**: The system shall accept an account status only as Y or N, the open, expiry and reissue dates only as valid dates, and the credit limit, cash credit limit, current balance, cycle credit and cycle debit only as signed amounts. (restates APPA-REQ-F-023)
- **APPA-C04-N-03**: The system shall reject a customer date of birth that is today or later, flagging the birth day, month and year and reporting that the date cannot be in the future. (restates APPA-REQ-F-026)
- **APPA-C04-N-04**: The system shall accept a FICO score only between 300 and 850, otherwise showing ': should be between 300 and 850'. (restates APPA-REQ-F-027)
- **APPA-C04-N-05**: The system shall require Address Line 1, showing 'Address Line 1 must be supplied.' when it is empty and no earlier error is being shown. (restates APPA-REQ-F-028)
- **APPA-C04-N-06**: The system shall ask the operator to confirm the save with 'Changes validated.Press F5 to save' only when every check passes, and otherwise keep the details open for correction with 'Update account details presented above.' (restates APPA-REQ-F-025, APPA-REQ-F-029)

## Requirements

### Requirement 1: APPA-REQ-F-022 (business rule)

**Business need (APPA-C04-N-01):** The system shall check every account and customer field whenever the operator has changed any of them and the changes are not already validated or saved, mark each field that fails, show the message of the first failure, and skip the checks when nothing has changed or the changes are already validated or saved.

**As built today:** When account details are shown and any entered value differs from the fetched values and the changes are not already validated or saved, the system shall mark the changes as not yet valid, apply its field check to every account and customer field, mark each failing field, and show the message of the first failure only.

#### Acceptance criteria

1. When account details are shown and any entered value differs from the fetched values and the changes are not already validated or saved, the system shall mark the changes as not yet valid, apply its field check to every account and customer field, mark each failing field, and show the message of the first failure only. (rules APPA-BR-041, APPA-BR-042)
2. GIVEN Credit limit: changed to 'ABC'; Zip: changed to blank WHEN the account update processes these inputs THEN Both fields are marked as in error; only the credit limit's message is shown (APPA-C04-AC-01; APPA-BR-041)
3. GIVEN Account status: X; Other fields: unchanged WHEN the Account Update Input Validation processes these inputs THEN Account status check fails and changes stay not valid (APPA-C04-AC-02; APPA-BR-042)
4. GIVEN Credit limit: unchanged; Current balance: -120.50 WHEN the Account Update Input Validation processes these inputs THEN Change detected; all account fields are checked and the balance passes as a signed amount (APPA-C04-AC-03; APPA-BR-042)

### Requirement 2: APPA-REQ-F-023 (business rule)

**Business need (APPA-C04-N-02):** The system shall accept an account status only as Y or N, the open, expiry and reissue dates only as valid dates, and the credit limit, cash credit limit, current balance, cycle credit and cycle debit only as signed amounts.

**As built today:** When changed account details are checked, the system shall check the account status as Y/N, the open, expiry and reissue dates as valid dates, and the credit limit, cash credit limit, current balance, cycle credit and cycle debit as signed amounts.

#### Acceptance criteria

1. When changed account details are checked, the system shall check the account status as Y/N, the open, expiry and reissue dates as valid dates, and the credit limit, cash credit limit, current balance, cycle credit and cycle debit as signed amounts. (rules APPA-BR-042)
2. GIVEN Account status: X; Other fields: unchanged WHEN the Account Update Input Validation processes these inputs THEN Account status check fails and changes stay not valid (APPA-C04-AC-02; APPA-BR-042)
3. GIVEN Credit limit: unchanged; Current balance: -120.50 WHEN the Account Update Input Validation processes these inputs THEN Change detected; all account fields are checked and the balance passes as a signed amount (APPA-C04-AC-03; APPA-BR-042)

### Requirement 3: APPA-REQ-F-024 (business rule)

**Business need (APPA-C04-N-01):** The system shall check every account and customer field whenever the operator has changed any of them and the changes are not already validated or saved, mark each field that fails, show the message of the first failure, and skip the checks when nothing has changed or the changes are already validated or saved.

**As built today:** When no entered value differs from the fetched values, or the changes are already validated and awaiting confirmation or saved, the system shall skip the field checks.

#### Acceptance criteria

1. When no entered value differs from the fetched values, or the changes are already validated and awaiting confirmation or saved, the system shall skip the field checks. (rules APPA-BR-043, APPA-BR-044)
2. GIVEN Entered values: identical to fetched values WHEN the account update processes these inputs THEN No field checks run (APPA-C04-AC-04; APPA-BR-043)
3. GIVEN All fields: unchanged WHEN the Account Update Input Validation processes these inputs THEN No field checks are run (APPA-C04-AC-05; APPA-BR-044)

### Requirement 4: APPA-REQ-F-025 (business rule)

**Business need (APPA-C04-N-06):** The system shall ask the operator to confirm the save with 'Changes validated.Press F5 to save' only when every check passes, and otherwise keep the details open for correction with 'Update account details presented above.'

**As built today:** When every field check passes, the system shall mark the changes as validated and awaiting confirmation, prompting 'Changes validated.Press F5 to save'.

#### Acceptance criteria

1. When every field check passes, the system shall mark the changes as validated and awaiting confirmation, prompting 'Changes validated.Press F5 to save'. (rules APPA-BR-045)
2. GIVEN Credit limit: changed from 5000.00 to 6000.00; Other fields: valid WHEN the account update processes these inputs THEN Prompt 'Changes validated.Press F5 to save' (APPA-C04-AC-06; APPA-BR-045) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: APPA-REQ-F-026 (business rule)

**Business need (APPA-C04-N-03):** The system shall reject a customer date of birth that is today or later, flagging the birth day, month and year and reporting that the date cannot be in the future.

**As built today:** If the customer's date of birth is today or later than today, then the system shall raise an input error, flag the birth day, month and year as invalid and report that the date cannot be in the future.

#### Acceptance criteria

1. If the customer's date of birth is today or later than today, then the system shall raise an input error, flag the birth day, month and year as invalid and report that the date cannot be in the future. (rules APPA-BR-046, APPA-BR-047)
2. GIVEN Today's date: 2026-12-05; Date of Birth: 1980-04-12 WHEN the Customer Date of Birth Validation processes these inputs THEN Accepted (APPA-C04-AC-07; APPA-BR-046)
3. GIVEN Today's date: 2026-12-05; Date of Birth: 2026-12-04 WHEN the Customer Date of Birth Validation processes these inputs THEN Accepted (APPA-C04-AC-08; APPA-BR-047)

### Requirement 6: APPA-REQ-F-027 (business rule)

**Business need (APPA-C04-N-04):** The system shall accept a FICO score only between 300 and 850, otherwise showing ': should be between 300 and 850'.

**As built today:** If the numeric FICO score is below 300 or above 850, then the system shall flag the FICO score invalid with the message ': should be between 300 and 850'.

#### Acceptance criteria

1. If the numeric FICO score is below 300 or above 850, then the system shall flag the FICO score invalid with the message ': should be between 300 and 850'. (rules APPA-BR-048, APPA-BR-049)
2. GIVEN FICO Score: 300 WHEN the Customer Credit Score Validation processes these inputs THEN Accepted (APPA-C04-AC-09; APPA-BR-048)
3. GIVEN FICO Score: 851 WHEN the Customer Credit Score Validation processes these inputs THEN Input error; the FICO score is flagged (APPA-C04-AC-10; APPA-BR-048)
4. GIVEN FICO Score: 850 WHEN the Account Update Input Validation processes these inputs THEN Accepted (APPA-C04-AC-11; APPA-BR-049)
5. GIVEN FICO Score: 900; Earlier field already in error: yes (message already set) WHEN the Account Update Input Validation processes these inputs THEN FICO score is flagged invalid but the earlier message stays on screen (APPA-C04-AC-12; APPA-BR-049)

### Requirement 7: APPA-REQ-F-028 (business rule)

**Business need (APPA-C04-N-05):** The system shall require Address Line 1, showing 'Address Line 1 must be supplied.' when it is empty and no earlier error is being shown.

**As built today:** If the operator submits changes with Address Line 1 empty or only spaces, then the system shall mark the input in error and, if no earlier error message was set, show 'Address Line 1 must be supplied.'

#### Acceptance criteria

1. If the operator submits changes with Address Line 1 empty or only spaces, then the system shall mark the input in error and, if no earlier error message was set, show 'Address Line 1 must be supplied.' (rules APPA-BR-050, APPA-BR-051)
2. GIVEN Address line 1: 12 Main St WHEN the Account Update Input Validation processes these inputs THEN Address line 1 is accepted (APPA-C04-AC-13; APPA-BR-051)

### Requirement 8: APPA-REQ-F-029 (formatting)

**Business need (APPA-C04-N-06):** The system shall ask the operator to confirm the save with 'Changes validated.Press F5 to save' only when every check passes, and otherwise keep the details open for correction with 'Update account details presented above.'

**As built today:** When the account update screen is shown after an account's details have been displayed for editing, or after the entered changes failed validation, the system shall show the information message 'Update account details presented above.'

#### Acceptance criteria

1. When the account update screen is shown after an account's details have been displayed for editing, or after the entered changes failed validation, the system shall show the information message 'Update account details presented above.' (rules APPA-BR-052)
2. GIVEN Account: found and details shown WHEN the Account Update screen processes these inputs THEN Message 'Update account details presented above.' is shown (APPA-C04-AC-14; APPA-BR-052)
3. GIVEN Entered changes: failed validation WHEN the Account Update screen processes these inputs THEN Message 'Update account details presented above.' is shown with the error message (APPA-C04-AC-15; APPA-BR-052)
