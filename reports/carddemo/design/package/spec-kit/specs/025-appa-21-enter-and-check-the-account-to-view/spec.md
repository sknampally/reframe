# Feature specification: Enter and check the account to view

**Feature:** APPA-C21 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C21)

As a staff user or cardholder, I want to enter an account number on the Account View screen and be told clearly when it is missing or invalid, so that I only look up real accounts.

Lets a staff user or cardholder enter an account number on the Account View screen and checks it before any lookup. The number must be given, and must be 11 digits and not all zeros. It must never look up an account from a missing or invalid number, and must keep what the user typed on screen with a clear message.

**Acceptance scenarios:**

1. **Given** Account number: *, **when** the Account View processes these inputs, **then** Treated as not supplied; message 'No input received'. (APPA-C21-AC-01)
2. **Given** Account number: 00000000001, **when** the Account View processes these inputs, **then** Passed on to the 11-digit check. (APPA-C21-AC-02)
3. **Given** Account number: (blank), **when** the Account View processes these inputs, **then** No lookup; the account field shows '*' in red with the message 'No input received'. (APPA-C21-AC-03)
4. **Given** Account number: *, **when** the Account View processes these inputs, **then** Message 'No input received'. (APPA-C21-AC-04)
5. **Given** Account number: 1234ABC, **when** the Account View processes these inputs, **then** Message 'Account Filter must be a non-zero 11 digit number'; no lookup. (APPA-C21-AC-05)
6. **Given** Account number: 00000000000, **when** the Account View processes these inputs, **then** Message 'Account Filter must be a non-zero 11 digit number'; no lookup. (APPA-C21-AC-06)
7. **Given** Account number: 00000000001, **when** the Account View processes these inputs, **then** The number is accepted and the account is looked up. (APPA-C21-AC-07)
8. **Given** Screen: first shown from the menu, **when** the Account View screen processes these inputs, **then** Prompt 'Enter or update id of account to display'. (APPA-C21-AC-08)
9. **Given** Account number: 00000000001 found, **when** the Account View screen processes these inputs, **then** The account is shown and the prompt 'Enter or update id of account to display' is still shown. (APPA-C21-AC-09)
10. **Given** The user entered account number '1234' on the Account View screen, **when** The screen is shown again after validation, **then** The account field still shows '1234' and the message line shows 'Account Filter must be a non-zero 11 digit number' (APPA-C21-AC-10)
11. **Given** The user submitted the Account View screen with no account number, **when** The screen is shown again, **then** The account field is empty and the message line shows the error message (APPA-C21-AC-11)
12. **Given** The Account View screen is already open and the user types account number '00000000000', **when** The user selects Search (not Back), **then** The account number is validated, the screen stays open showing the validation error, and no lookup is run (APPA-C21-AC-12)
13. **Given** The Account View screen is already open and the user types a valid account number '00000000001', **when** The user selects Search, **then** The account lookup runs and its result is shown on the same screen (APPA-C21-AC-13)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C21-N-01**: The system shall treat a blank or '*' account number as not entered, reject it as an input error with 'No input received' and mark the account field, without looking up any account. (restates APPA-REQ-F-121, APPA-REQ-F-122)
- **APPA-C21-N-02**: The system shall accept only a non-zero 11-digit account number, rejecting others with 'Account Filter must be a non-zero 11 digit number', marking the field and not looking up the account. (restates APPA-REQ-F-123)
- **APPA-C21-N-03**: The system shall always prompt 'Enter or update id of account to display' on the Account View screen, show back the account number the user entered, and show any error message. (restates APPA-REQ-F-124, APPA-REQ-F-125)
- **APPA-C21-N-04**: The system shall check each account number the user submits, show the error if it is invalid, and otherwise look up and show the account. (restates APPA-REQ-F-126)

## Requirements

### Functional requirements

- **APPA-REQ-F-121** (business rule): The system shall treat a blank or '*' account number as not entered, reject it as an input error with 'No input received' and mark the account field, without looking up any account. *As built today:* When the account number entered is '*' or spaces, the system shall treat it as no account number supplied, and otherwise take the entered value forward to the account number checks. Rules: APPA-BR-154.
- **APPA-REQ-F-122** (business rule): The system shall treat a blank or '*' account number as not entered, reject it as an input error with 'No input received' and mark the account field, without looking up any account. *As built today:* If no account number is entered (blank or '*'), then the system shall treat it as an input error, not look up any account, show '*' in red in the account field and show 'No input received'. Rules: APPA-BR-155, APPA-BR-156.
- **APPA-REQ-F-123** (business rule): The system shall accept only a non-zero 11-digit account number, rejecting others with 'Account Filter must be a non-zero 11 digit number', marking the field and not looking up the account. *As built today:* If the account number entered is not made up of 11 digits or is all zeros, then the system shall reject it with 'Account Filter must be a non-zero 11 digit number', highlight the account field in red and not look up the account. Rules: APPA-BR-157.
- **APPA-REQ-F-124** (formatting): The system shall always prompt 'Enter or update id of account to display' on the Account View screen, show back the account number the user entered, and show any error message. *As built today:* The system shall show the prompt 'Enter or update id of account to display' every time the Account View screen is sent. Rules: APPA-BR-158.
- **APPA-REQ-F-125** (formatting): The system shall always prompt 'Enter or update id of account to display' on the Account View screen, show back the account number the user entered, and show any error message. *As built today:* When the Account View screen is redisplayed after the user entered an account number, the system shall echo that account number in the account field, leave it empty if none was entered, and show any error message in the message line. Rules: APPA-BR-159.
- **APPA-REQ-F-126** (legacy interaction): The system shall check each account number the user submits, show the error if it is invalid, and otherwise look up and show the account. *As built today:* When PF3 was not pressed and this is a re-entry, the system shall validate the entered account number, show the screen again with the error if it is invalid, and otherwise run the account lookup and show the result. Rules: APPA-BR-160.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-154 | Treat asterisk or blank account as missing | business rule | WHEN the account number entered is '*' or spaces, THE Account View SHALL treat it as no account number supplied; otherwise it SHALL take the entered value forward to the account number checks. | medium | app/cbl/COACTVWC.cbl:627-633, app/cbl/COACTVWC.cbl:653-656 |
| APPA-BR-155 | Reject missing account number | business rule | WHEN no account number is entered (blank or '*'), THE Account View SHALL treat it as an input error, not look up any account, and show '*' in red in the account field. | medium | app/cbl/COACTVWC.cbl:653-661, app/cbl/COACTVWC.cbl:640-642, app/cbl/COACTVWC.cbl:364-367, app/cbl/COACTVWC.cbl:561-565 |
| APPA-BR-156 | Flag no search criteria received | business rule | WHEN the user submits the Account View screen with no account number, THE Account View SHALL show the message 'No input received'. | medium | app/cbl/COACTVWC.cbl:640-642, app/cbl/COACTVWC.cbl:123-124, app/cbl/COACTVWC.cbl:532 |
| APPA-BR-157 | Validate account number is non-zero numeric | business rule | WHEN the account number entered is not made up of 11 digits or is all zeros, THE Account View SHALL reject it with 'Account Filter must be a non-zero 11 digit number', highlight the account field in red and not look up the account. | medium | app/cbl/COACTVWC.cbl:666-680, app/cpy/CVCRD01Y.cpy:34-36, app/cbl/COACTVWC.cbl:364-367, app/cbl/COACTVWC.cbl:557-559 |
| APPA-BR-158 | Set prompt, echo account, show messages | formatting | THE Account View screen SHALL show the prompt 'Enter or update id of account to display' every time it is sent, because no other information message is ever set. | medium | app/cbl/COACTVWC.cbl:460-469, app/cbl/COACTVWC.cbl:528-534, app/cbl/COACTVWC.cbl:689, app/cbl/COACTVWC.cbl:110-116 |
| APPA-BR-159 | Set prompt, echo account, show messages | formatting | WHEN the screen is redisplayed after the user entered an account number, THE Account View screen SHALL echo that account number in the account field, leave it empty if none was entered, and show any error message in the message line. | medium | app/cbl/COACTVWC.cbl:460-469, app/cbl/COACTVWC.cbl:528-534, app/cbl/COACTVWC.cbl:689, app/cbl/COACTVWC.cbl:110-116 |
| APPA-BR-160 | Process entered account on re-entry | legacy interaction | WHEN PF3 was not pressed and this is a re-entry, THE Account View SHALL validate the entered account number, show the screen again with the error if it is invalid, and otherwise run the account lookup and show the result. | high | app/cbl/COACTVWC.cbl:282-293, app/cbl/COACTVWC.cbl:299-315, app/cbl/COACTVWC.cbl:353-383, app/cbl/COACTVWC.cbl:394-406 |

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVACT02Y (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-073: On the account view screen, if the account is not found, should the system stop and not go on to look up the customer? Because of a mismatched message, the legacy code may continue to the customer lookup. (Product owner, account servicing) On APPA-BR-157, APPA-BR-155, APPA-BR-156, APPA-BR-159, APPA-BR-154, APPA-BR-160.
- SME-074: On the account view screen, the error message says the account number must be a non-zero 11-digit number, but only numeric and non-zero are checked. Should exactly 11 digits be required, and should the message keep its current wording, including the double space? (Product owner, account servicing) On APPA-BR-157, APPA-BR-155, APPA-BR-156, APPA-BR-159, APPA-BR-154, APPA-BR-160.
- SME-075: On the account view screen, when no account number is entered, the system sets two different messages: 'Account number not provided' and 'No input received'. Which one should the operator see? (Business analyst) On APPA-BR-157, APPA-BR-155, APPA-BR-156, APPA-BR-159, APPA-BR-154, APPA-BR-160.
- SME-076: On the account view screen, should account details be shown only when the account record is found? Today they also show when only the customer record is found, and they show next to a 'customer not found' or customer-file error message. (Product owner, account servicing) On APPA-BR-157, APPA-BR-155, APPA-BR-156, APPA-BR-159, APPA-BR-154, APPA-BR-160.
- DEF-104: Is this intended? The message 'Account number not provided' is set for a missing account number but is always overwritten by 'No input received' before the screen is sent, so it is never shown. (Subject-matter expert) On APPA-BR-155.
- DEF-105: Is this intended? The success message 'Displaying details of given Account' is defined but never set, so the screen shows the entry prompt even after an account is displayed. (Subject-matter expert) On APPA-BR-159.

### Decision table gaps

None.
