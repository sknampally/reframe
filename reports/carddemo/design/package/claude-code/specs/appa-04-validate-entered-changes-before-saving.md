# Validate entered changes before saving (APPA-C04)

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

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Status | message | Information: 'Enter or update id of account to display' before fetch, then 'Update account details presented above.' |  |  | APPA-REQ-F-029 |
| Fix these before saving | message | After Review: every failing field listed with its message, each a link that moves focus to the field (the legacy showed only the first) |  |  |  |
| Date of Birth | date | Date of Birth as one date (picker or typed YYYY-MM-DD) | 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future ' |  | APPA-REQ-F-026 |
| FICO score | number | 3 digits | 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.'; outside 300-850: 'FICO Score: should be between 300 and 850' |  | APPA-REQ-F-027 |
| Address line 1 | text |  | 'Address Line 1 must be supplied.' |  | APPA-REQ-F-028 |
| Review changes | button | Runs every field and cross-field check; when all pass opens the confirm dialog (the dialog replaces 'Changes validated.Press F5 to save') | Nothing changed: 'No change detected with respect to values fetched.' |  | APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025 |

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

### Worked examples

- APPA-BR-041: Credit limit = changed to 'ABC'; Zip = changed to blank → Both fields are marked as in error; only the credit limit's message is shown
- APPA-BR-042: Account status = X; Other fields = unchanged → Account status check fails and changes stay not valid
- APPA-BR-042: Credit limit = unchanged; Current balance = -120.50 → Change detected; all account fields are checked and the balance passes as a signed amount
- APPA-BR-043: Entered values = identical to fetched values → No field checks run
- APPA-BR-044: All fields = unchanged → No field checks are run
- APPA-BR-045: Credit limit = changed from 5000.00 to 6000.00; Other fields = valid → Prompt 'Changes validated.Press F5 to save'
- APPA-BR-046: Today's date = 2026-12-05; Date of Birth = 1980-04-12 → Accepted
- APPA-BR-047: Today's date = 2026-12-05; Date of Birth = 2026-12-04 → Accepted
- APPA-BR-048: FICO Score = 300 → Accepted
- APPA-BR-048: FICO Score = 851 → Input error; the FICO score is flagged
- APPA-BR-049: FICO Score = 850 → Accepted
- APPA-BR-049: FICO Score = 900; Earlier field already in error = yes (message already set) → FICO score is flagged invalid but the earlier message stays on screen
- APPA-BR-051: Address line 1 = 12 Main St → Address line 1 is accepted
- APPA-BR-052: Account = found and details shown → Message 'Update account details presented above.' is shown
- APPA-BR-052: Entered changes = failed validation → Message 'Update account details presented above.' is shown with the error message

## Decision tables

#### Whether and how entered changes are checked

| Entered values differ from fetched values | Changes already validated or saved | Every field check passes | Validation result | Rule |
|---|---|---|---|---|
| No | Any | Not checked | Skip the field checks | APPA-BR-043 |
| Yes | Yes | Not checked | Skip the field checks | APPA-BR-044 |
| Yes | No | No | Mark each failing field and show the message of the first failure only | APPA-BR-041 |
| Yes | No | Yes | Mark changes validated and awaiting confirmation; prompt 'Changes validated.Press F5 to save' | APPA-BR-045 |


## Design notes

None.

## Open questions

- SME-062: When the account update screen cannot find the customer record for an account, should it stop retrieving details and block the operator from editing that account? (Business analyst, account servicing) On APPA-BR-052.
- SME-063: When an account update is saved, the account record is written first and then the customer record. If the customer write fails, must the account change be undone too, so that both are saved together or neither is? (Solution architect) On APPA-BR-052.
- SME-064: Which state and ZIP-code prefix combinations are valid (for example 'CA90', 'NY10'), what is the full list, and who maintains it? (Data governance) On APPA-BR-052.
- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-046, APPA-BR-048, APPA-BR-052, APPA-BR-050.
- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-052.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-052.
- SME-068: On the account update screen, the error message says the account number must be an 11-digit non-zero number, but only blank, non-numeric and zero values are rejected. Should exactly 11 digits be required? (Business analyst, account servicing) On APPA-BR-052.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-046, APPA-BR-048, APPA-BR-050.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (15 in all).
