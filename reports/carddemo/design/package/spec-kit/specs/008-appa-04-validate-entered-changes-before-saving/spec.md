# Feature specification: Validate entered changes before saving

**Feature:** APPA-C04 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C04)

As a staff operator, I want my changed account and customer details checked and confirmed before saving, so that only valid details are written to the account and customer records.

Checks every account and customer field once the operator has changed anything, marks each field that fails and shows the first problem, and only when everything passes asks the operator to confirm the save. It must never let invalid details reach the account or customer record: a wrong status, an invalid date, a future birth date, a FICO score outside 300 to 850 or a missing first address line all stop the save.

**Acceptance scenarios:**

1. **Given** Credit limit: changed to 'ABC'; Zip: changed to blank, **when** the account update processes these inputs, **then** Both fields are marked as in error; only the credit limit's message is shown (APPA-C04-AC-01)
2. **Given** Account status: X; Other fields: unchanged, **when** the Account Update Input Validation processes these inputs, **then** Account status check fails and changes stay not valid (APPA-C04-AC-02)
3. **Given** Credit limit: unchanged; Current balance: -120.50, **when** the Account Update Input Validation processes these inputs, **then** Change detected; all account fields are checked and the balance passes as a signed amount (APPA-C04-AC-03)
4. **Given** Entered values: identical to fetched values, **when** the account update processes these inputs, **then** No field checks run (APPA-C04-AC-04)
5. **Given** All fields: unchanged, **when** the Account Update Input Validation processes these inputs, **then** No field checks are run (APPA-C04-AC-05)
6. **Given** Credit limit: changed from 5000.00 to 6000.00; Other fields: valid, **when** the account update processes these inputs, **then** Prompt 'Changes validated.Press F5 to save' (APPA-C04-AC-06)
7. **Given** Today's date: 2026-12-05; Date of Birth: 1980-04-12, **when** the Customer Date of Birth Validation processes these inputs, **then** Accepted (APPA-C04-AC-07)
8. **Given** Today's date: 2026-12-05; Date of Birth: 2026-12-04, **when** the Customer Date of Birth Validation processes these inputs, **then** Accepted (APPA-C04-AC-08)
9. **Given** FICO Score: 300, **when** the Customer Credit Score Validation processes these inputs, **then** Accepted (APPA-C04-AC-09)
10. **Given** FICO Score: 851, **when** the Customer Credit Score Validation processes these inputs, **then** Input error; the FICO score is flagged (APPA-C04-AC-10)
11. **Given** FICO Score: 850, **when** the Account Update Input Validation processes these inputs, **then** Accepted (APPA-C04-AC-11)
12. **Given** FICO Score: 900; Earlier field already in error: yes (message already set), **when** the Account Update Input Validation processes these inputs, **then** FICO score is flagged invalid but the earlier message stays on screen (APPA-C04-AC-12)
13. **Given** Address line 1: 12 Main St, **when** the Account Update Input Validation processes these inputs, **then** Address line 1 is accepted (APPA-C04-AC-13)
14. **Given** Account: found and details shown, **when** the Account Update screen processes these inputs, **then** Message 'Update account details presented above.' is shown (APPA-C04-AC-14)
15. **Given** Entered changes: failed validation, **when** the Account Update screen processes these inputs, **then** Message 'Update account details presented above.' is shown with the error message (APPA-C04-AC-15)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C04-N-01**: The system shall check every account and customer field whenever the operator has changed any of them and the changes are not already validated or saved, mark each field that fails, show the message of the first failure, and skip the checks when nothing has changed or the changes are already validated or saved. (restates APPA-REQ-F-022, APPA-REQ-F-024)
- **APPA-C04-N-02**: The system shall accept an account status only as Y or N, the open, expiry and reissue dates only as valid dates, and the credit limit, cash credit limit, current balance, cycle credit and cycle debit only as signed amounts. (restates APPA-REQ-F-023)
- **APPA-C04-N-03**: The system shall reject a customer date of birth that is today or later, flagging the birth day, month and year and reporting that the date cannot be in the future. (restates APPA-REQ-F-026)
- **APPA-C04-N-04**: The system shall accept a FICO score only between 300 and 850, otherwise showing ': should be between 300 and 850'. (restates APPA-REQ-F-027)
- **APPA-C04-N-05**: The system shall require Address Line 1, showing 'Address Line 1 must be supplied.' when it is empty and no earlier error is being shown. (restates APPA-REQ-F-028)
- **APPA-C04-N-06**: The system shall ask the operator to confirm the save with 'Changes validated.Press F5 to save' only when every check passes, and otherwise keep the details open for correction with 'Update account details presented above.' (restates APPA-REQ-F-025, APPA-REQ-F-029)

## Requirements

### Functional requirements

- **APPA-REQ-F-022** (business rule): The system shall check every account and customer field whenever the operator has changed any of them and the changes are not already validated or saved, mark each field that fails, show the message of the first failure, and skip the checks when nothing has changed or the changes are already validated or saved. *As built today:* When account details are shown and any entered value differs from the fetched values and the changes are not already validated or saved, the system shall mark the changes as not yet valid, apply its field check to every account and customer field, mark each failing field, and show the message of the first failure only. Rules: APPA-BR-041, APPA-BR-042.
- **APPA-REQ-F-023** (business rule): The system shall accept an account status only as Y or N, the open, expiry and reissue dates only as valid dates, and the credit limit, cash credit limit, current balance, cycle credit and cycle debit only as signed amounts. *As built today:* When changed account details are checked, the system shall check the account status as Y/N, the open, expiry and reissue dates as valid dates, and the credit limit, cash credit limit, current balance, cycle credit and cycle debit as signed amounts. Rules: APPA-BR-042.
- **APPA-REQ-F-024** (business rule): The system shall check every account and customer field whenever the operator has changed any of them and the changes are not already validated or saved, mark each field that fails, show the message of the first failure, and skip the checks when nothing has changed or the changes are already validated or saved. *As built today:* When no entered value differs from the fetched values, or the changes are already validated and awaiting confirmation or saved, the system shall skip the field checks. Rules: APPA-BR-043, APPA-BR-044.
- **APPA-REQ-F-025** (business rule): The system shall ask the operator to confirm the save with 'Changes validated.Press F5 to save' only when every check passes, and otherwise keep the details open for correction with 'Update account details presented above.' *As built today:* When every field check passes, the system shall mark the changes as validated and awaiting confirmation, prompting 'Changes validated.Press F5 to save'. Rules: APPA-BR-045.
- **APPA-REQ-F-026** (business rule): The system shall reject a customer date of birth that is today or later, flagging the birth day, month and year and reporting that the date cannot be in the future. *As built today:* If the customer's date of birth is today or later than today, then the system shall raise an input error, flag the birth day, month and year as invalid and report that the date cannot be in the future. Rules: APPA-BR-046, APPA-BR-047.
- **APPA-REQ-F-027** (business rule): The system shall accept a FICO score only between 300 and 850, otherwise showing ': should be between 300 and 850'. *As built today:* If the numeric FICO score is below 300 or above 850, then the system shall flag the FICO score invalid with the message ': should be between 300 and 850'. Rules: APPA-BR-048, APPA-BR-049.
- **APPA-REQ-F-028** (business rule): The system shall require Address Line 1, showing 'Address Line 1 must be supplied.' when it is empty and no earlier error is being shown. *As built today:* If the operator submits changes with Address Line 1 empty or only spaces, then the system shall mark the input in error and, if no earlier error message was set, show 'Address Line 1 must be supplied.' Rules: APPA-BR-050, APPA-BR-051.
- **APPA-REQ-F-029** (formatting): The system shall ask the operator to confirm the save with 'Changes validated.Press F5 to save' only when every check passes, and otherwise keep the details open for correction with 'Update account details presented above.' *As built today:* When the account update screen is shown after an account's details have been displayed for editing, or after the entered changes failed validation, the system shall show the information message 'Update account details presented above.' Rules: APPA-BR-052.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-041 | Validate each changed account and customer field | business rule | WHEN account details are shown and any entered value differs from the fetched values, THE account update SHALL apply its field check to every account and customer field, mark each failing field, and show the message of the first failure only. | medium | app/cbl/COACTUPC.cbl:1449-1469, app/cbl/COACTUPC.cbl:1471-1675, app/cbl/COACTUPC.cbl:470-473, app/cbl/COACTUPC.cbl:2955-2967 |
| APPA-BR-042 | Validate edited account fields | business rule | WHEN the entered values differ from the account's stored values and the changes are not already validated or saved, THE Account Update Input Validation SHALL mark the changes as not yet valid and check the account status as Y/N, the open, expiry and reissue dates as valid dates, and the credit limit, cash credit limit, current balance, cycle credit and cycle debit as signed amounts. | medium | app/cbl/COACTUPC.cbl:1460-1468, app/cbl/COACTUPC.cbl:1470-1527, app/cbl/COACTUPC.cbl:1681-1704 |
| APPA-BR-043 | Validate each changed account and customer field | business rule | WHEN no entered value differs from the fetched values, or the changes are already validated or saved, THE account update SHALL skip the field checks. | medium | app/cbl/COACTUPC.cbl:1449-1469, app/cbl/COACTUPC.cbl:1471-1675, app/cbl/COACTUPC.cbl:470-473, app/cbl/COACTUPC.cbl:2955-2967 |
| APPA-BR-044 | Validate edited account fields | business rule | WHEN the entered values match the stored values, or changes are already validated and awaiting confirmation or saved, THE Account Update Input Validation SHALL skip the field checks. | medium | app/cbl/COACTUPC.cbl:1460-1468, app/cbl/COACTUPC.cbl:1470-1527, app/cbl/COACTUPC.cbl:1681-1704 |
| APPA-BR-045 | Validate each changed account and customer field | business rule | WHEN every field check passes, THE account update SHALL mark the changes as validated and awaiting confirmation, prompting 'Changes validated.Press F5 to save'. | medium | app/cbl/COACTUPC.cbl:1449-1469, app/cbl/COACTUPC.cbl:1471-1675, app/cbl/COACTUPC.cbl:470-473, app/cbl/COACTUPC.cbl:2955-2967 |
| APPA-BR-046 | Reject future date of birth | business rule | IF the customer's date of birth is today or later than today, THEN THE Customer Date of Birth Validation SHALL flag an input error | medium | app/cpy/CSUTLDPY.cpy:341,343,345-348,350,354-356,367-368, app/cbl/COACTUPC.cbl:1533-1543 |
| APPA-BR-047 | Reject future date of birth | business rule | IF the date of birth is today or later than the current date, THEN THE Customer Date of Birth Validation SHALL raise an input error, flag the birth day, month and year as invalid and report that the date cannot be in the future | medium | app/cpy/CSUTLDPY.cpy:341,343,345-348,350,354-368, app/cbl/COACTUPC.cbl:1533-1543 |
| APPA-BR-048 | Validate FICO score range | business rule | IF the FICO score is outside 300 through 850, THEN THE Customer Credit Score Validation SHALL flag an input error | medium | app/cbl/COACTUPC.cbl:2514-2518,2528-2529, app/cbl/COACTUPC.cbl:2514-2533 |
| APPA-BR-049 | Validate FICO score range | business rule | IF the numeric FICO score is below 300 or above 850, THEN THE Account Update Input Validation SHALL flag the FICO score invalid with the message ': should be between 300 and 850' | medium | app/cbl/COACTUPC.cbl:2514-2529, app/cbl/COACTUPC.cbl:2514-2533 |
| APPA-BR-050 | Require a mandatory field value | business rule | WHEN the operator submits changes with Address Line 1 empty or only spaces, THE Account Update validation SHALL reject the input and, if no earlier error message was set, show 'Address Line 1 must be supplied.' | medium | app/cbl/COACTUPC.cbl:1824-1850, app/cbl/COACTUPC.cbl:1584-1590 |
| APPA-BR-051 | Require mandatory field to be supplied | business rule | WHEN changed account details are checked and Address Line 1 is empty or blank, THE Account Update Input Validation SHALL mark the input in error and, if no earlier error message is set, show 'Address Line 1 must be supplied.'. | medium | app/cbl/COACTUPC.cbl:1824-1851, app/cbl/COACTUPC.cbl:1584-1590 |
| APPA-BR-052 | Prompt operator to update shown details | formatting | WHEN the account update screen is shown after an account's details have been displayed for editing, or after the entered changes failed validation, THE Account Update screen SHALL show the information message 'Update account details presented above.' | medium | app/cbl/COACTUPC.cbl:2955-2965, app/cbl/COACTUPC.cbl:470-471, app/cbl/COACTUPC.cbl:659-663 |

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

- SME-062: When the account update screen cannot find the customer record for an account, should it stop retrieving details and block the operator from editing that account? (Business analyst, account servicing) On APPA-BR-052.
- SME-063: When an account update is saved, the account record is written first and then the customer record. If the customer write fails, must the account change be undone too, so that both are saved together or neither is? (Solution architect) On APPA-BR-052.
- SME-064: Which state and ZIP-code prefix combinations are valid (for example 'CA90', 'NY10'), what is the full list, and who maintains it? (Data governance) On APPA-BR-052.
- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-046, APPA-BR-048, APPA-BR-052, APPA-BR-050.
- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-052.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-052.
- SME-068: On the account update screen, the error message says the account number must be an 11-digit non-zero number, but only blank, non-numeric and zero values are rejected. Should exactly 11 digits be required? (Business analyst, account servicing) On APPA-BR-052.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-046, APPA-BR-048, APPA-BR-050.

### Decision table gaps

None.
