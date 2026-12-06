# Enter and check the account to view (APPA-C21)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk low

## Introduction

Lets a staff user or cardholder enter an account number on the Account View screen and checks it before any lookup. The number must be given, and must be 11 digits and not all zeros. It must never look up an account from a missing or invalid number, and must keep what the user typed on screen with a clear message.

**User story:** As a staff user or cardholder, I want to enter an account number on the Account View screen and be told clearly when it is missing or invalid, so that I only look up real accounts.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C21-N-01**: The system shall treat a blank or '*' account number as not entered, reject it as an input error with 'No input received' and mark the account field, without looking up any account. (restates APPA-REQ-F-121, APPA-REQ-F-122)
- **APPA-C21-N-02**: The system shall accept only a non-zero 11-digit account number, rejecting others with 'Account Filter must be a non-zero 11 digit number', marking the field and not looking up the account. (restates APPA-REQ-F-123)
- **APPA-C21-N-03**: The system shall always prompt 'Enter or update id of account to display' on the Account View screen, show back the account number the user entered, and show any error message. (restates APPA-REQ-F-124, APPA-REQ-F-125)
- **APPA-C21-N-04**: The system shall check each account number the user submits, show the error if it is invalid, and otherwise look up and show the account. (restates APPA-REQ-F-126)

## Requirements

### Requirement 1: APPA-REQ-F-121 (business rule)

**Business need (APPA-C21-N-01):** The system shall treat a blank or '*' account number as not entered, reject it as an input error with 'No input received' and mark the account field, without looking up any account.

**As built today:** When the account number entered is '*' or spaces, the system shall treat it as no account number supplied, and otherwise take the entered value forward to the account number checks.

#### Acceptance criteria

1. When the account number entered is '*' or spaces, the system shall treat it as no account number supplied, and otherwise take the entered value forward to the account number checks. (rules APPA-BR-154)
2. GIVEN Account number: * WHEN the Account View processes these inputs THEN Treated as not supplied; message 'No input received'. (APPA-C21-AC-01; APPA-BR-154)
3. GIVEN Account number: 00000000001 WHEN the Account View processes these inputs THEN Passed on to the 11-digit check. (APPA-C21-AC-02; APPA-BR-154)

### Requirement 2: APPA-REQ-F-122 (business rule)

**Business need (APPA-C21-N-01):** The system shall treat a blank or '*' account number as not entered, reject it as an input error with 'No input received' and mark the account field, without looking up any account.

**As built today:** If no account number is entered (blank or '*'), then the system shall treat it as an input error, not look up any account, show '*' in red in the account field and show 'No input received'.

#### Acceptance criteria

1. If no account number is entered (blank or '*'), then the system shall treat it as an input error, not look up any account, show '*' in red in the account field and show 'No input received'. (rules APPA-BR-155, APPA-BR-156)
2. GIVEN Account number: (blank) WHEN the Account View processes these inputs THEN No lookup; the account field shows '*' in red with the message 'No input received'. (APPA-C21-AC-03; APPA-BR-155)
3. GIVEN Account number: * WHEN the Account View processes these inputs THEN Message 'No input received'. (APPA-C21-AC-04; APPA-BR-156)

### Requirement 3: APPA-REQ-F-123 (business rule)

**Business need (APPA-C21-N-02):** The system shall accept only a non-zero 11-digit account number, rejecting others with 'Account Filter must be a non-zero 11 digit number', marking the field and not looking up the account.

**As built today:** If the account number entered is not made up of 11 digits or is all zeros, then the system shall reject it with 'Account Filter must be a non-zero 11 digit number', highlight the account field in red and not look up the account.

#### Acceptance criteria

1. If the account number entered is not made up of 11 digits or is all zeros, then the system shall reject it with 'Account Filter must be a non-zero 11 digit number', highlight the account field in red and not look up the account. (rules APPA-BR-157)
2. GIVEN Account number: 1234ABC WHEN the Account View processes these inputs THEN Message 'Account Filter must be a non-zero 11 digit number'; no lookup. (APPA-C21-AC-05; APPA-BR-157)
3. GIVEN Account number: 00000000000 WHEN the Account View processes these inputs THEN Message 'Account Filter must be a non-zero 11 digit number'; no lookup. (APPA-C21-AC-06; APPA-BR-157)
4. GIVEN Account number: 00000000001 WHEN the Account View processes these inputs THEN The number is accepted and the account is looked up. (APPA-C21-AC-07; APPA-BR-157)

### Requirement 4: APPA-REQ-F-124 (formatting)

**Business need (APPA-C21-N-03):** The system shall always prompt 'Enter or update id of account to display' on the Account View screen, show back the account number the user entered, and show any error message.

**As built today:** The system shall show the prompt 'Enter or update id of account to display' every time the Account View screen is sent.

#### Acceptance criteria

1. The system shall show the prompt 'Enter or update id of account to display' every time the Account View screen is sent. (rules APPA-BR-158)
2. GIVEN Screen: first shown from the menu WHEN the Account View screen processes these inputs THEN Prompt 'Enter or update id of account to display'. (APPA-C21-AC-08; APPA-BR-158) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000001 found WHEN the Account View screen processes these inputs THEN The account is shown and the prompt 'Enter or update id of account to display' is still shown. (APPA-C21-AC-09; APPA-BR-158) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: APPA-REQ-F-125 (formatting)

**Business need (APPA-C21-N-03):** The system shall always prompt 'Enter or update id of account to display' on the Account View screen, show back the account number the user entered, and show any error message.

**As built today:** When the Account View screen is redisplayed after the user entered an account number, the system shall echo that account number in the account field, leave it empty if none was entered, and show any error message in the message line.

#### Acceptance criteria

1. When the Account View screen is redisplayed after the user entered an account number, the system shall echo that account number in the account field, leave it empty if none was entered, and show any error message in the message line. (rules APPA-BR-159)
2. GIVEN The user entered account number '1234' on the Account View screen WHEN The screen is shown again after validation THEN The account field still shows '1234' and the message line shows 'Account Filter must be a non-zero 11 digit number' (APPA-C21-AC-10; APPA-BR-159)
3. GIVEN The user submitted the Account View screen with no account number WHEN The screen is shown again THEN The account field is empty and the message line shows the error message (APPA-C21-AC-11; APPA-BR-159)

### Requirement 6: APPA-REQ-F-126 (legacy interaction)

**Business need (APPA-C21-N-04):** The system shall check each account number the user submits, show the error if it is invalid, and otherwise look up and show the account.

**As built today:** When PF3 was not pressed and this is a re-entry, the system shall validate the entered account number, show the screen again with the error if it is invalid, and otherwise run the account lookup and show the result.

#### Acceptance criteria

1. When PF3 was not pressed and this is a re-entry, the system shall validate the entered account number, show the screen again with the error if it is invalid, and otherwise run the account lookup and show the result. (rules APPA-BR-160)
2. GIVEN The Account View screen is already open and the user types account number '00000000000' WHEN The user selects Search (not Back) THEN The account number is validated, the screen stays open showing the validation error, and no lookup is run (APPA-C21-AC-12; APPA-BR-160)
3. GIVEN The Account View screen is already open and the user types a valid account number '00000000001' WHEN The user selects Search THEN The account lookup runs and its result is shown on the same screen (APPA-C21-AC-13; APPA-BR-160)

## Screens and components

### Account (S-ACCOUNT-VIEW)

Look up an account by number and see the account, its balances and its customer together, with the next actions (update, pay) one click away.

Prototype: `ui-reference/index.html#/S-ACCOUNT-VIEW`. Replaces the legacy screens CACTVWA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account number | search | 11-digit account number; kept in the address so a refresh or link reopens the same account | Blank: 'No input received'; not 11 digits or all zeros: 'Account Filter must be a non-zero 11 digit number' |  | APPA-REQ-F-121, APPA-REQ-F-122, APPA-REQ-F-123, APPA-REQ-F-125, APPA-REQ-F-126 |
| Show account | button | Looks up the cross-reference, account and customer; only Enter and the buttons act |  |  |  |
| Prompt | message | Information: 'Enter or update id of account to display' until an account is shown |  |  | APPA-REQ-F-124 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- APPA-BR-160 Process entered account on re-entry: session plumbing.

## Data models

#### CSMSG02Y

File record of COACTVWC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT01Y

File record of COACTVWC. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COACTVWC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COACTVWC. Source: `app/cpy/CVCUS01Y.cpy`.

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

- COCOM01Y (working storage of COACTVWC): see data-contracts.md.
- COTTL01Y (working storage of COACTVWC): see data-contracts.md.
- CSDAT01Y (working storage of COACTVWC): see data-contracts.md.
- CSMSG01Y (working storage of COACTVWC): see data-contracts.md.
- CSSTRPFY (working storage of COACTVWC): see data-contracts.md.
- CSUSR01Y (working storage of COACTVWC): see data-contracts.md.
- CVACT02Y (working storage of COACTVWC): see data-contracts.md.
- CVCRD01Y (working storage of COACTVWC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-154 | Treat asterisk or blank account as missing | business rule | WHEN the account number entered is '*' or spaces, THE Account View SHALL treat it as no account number supplied; otherwise it SHALL take the entered value forward to the account number checks. | medium | app/cbl/COACTVWC.cbl:627-633, app/cbl/COACTVWC.cbl:653-656 |
| APPA-BR-155 | Reject missing account number | business rule | WHEN no account number is entered (blank or '*'), THE Account View SHALL treat it as an input error, not look up any account, and show '*' in red in the account field. | medium | app/cbl/COACTVWC.cbl:653-661, app/cbl/COACTVWC.cbl:640-642, app/cbl/COACTVWC.cbl:364-367, app/cbl/COACTVWC.cbl:561-565 |
| APPA-BR-156 | Flag no search criteria received | business rule | WHEN the user submits the Account View screen with no account number, THE Account View SHALL show the message 'No input received'. | medium | app/cbl/COACTVWC.cbl:640-642, app/cbl/COACTVWC.cbl:123-124, app/cbl/COACTVWC.cbl:532 |
| APPA-BR-157 | Validate account number is non-zero numeric | business rule | WHEN the account number entered is not made up of 11 digits or is all zeros, THE Account View SHALL reject it with 'Account Filter must be a non-zero 11 digit number', highlight the account field in red and not look up the account. | medium | app/cbl/COACTVWC.cbl:666-680, app/cpy/CVCRD01Y.cpy:34-36, app/cbl/COACTVWC.cbl:364-367, app/cbl/COACTVWC.cbl:557-559 |
| APPA-BR-158 | Set prompt, echo account, show messages | formatting | THE Account View screen SHALL show the prompt 'Enter or update id of account to display' every time it is sent, because no other information message is ever set. | medium | app/cbl/COACTVWC.cbl:460-469, app/cbl/COACTVWC.cbl:528-534, app/cbl/COACTVWC.cbl:689, app/cbl/COACTVWC.cbl:110-116 |
| APPA-BR-159 | Set prompt, echo account, show messages | formatting | WHEN the screen is redisplayed after the user entered an account number, THE Account View screen SHALL echo that account number in the account field, leave it empty if none was entered, and show any error message in the message line. | medium | app/cbl/COACTVWC.cbl:460-469, app/cbl/COACTVWC.cbl:528-534, app/cbl/COACTVWC.cbl:689, app/cbl/COACTVWC.cbl:110-116 |
| APPA-BR-160 | Process entered account on re-entry | legacy interaction | WHEN PF3 was not pressed and this is a re-entry, THE Account View SHALL validate the entered account number, show the screen again with the error if it is invalid, and otherwise run the account lookup and show the result. | high | app/cbl/COACTVWC.cbl:282-293, app/cbl/COACTVWC.cbl:299-315, app/cbl/COACTVWC.cbl:353-383, app/cbl/COACTVWC.cbl:394-406 |

### Worked examples

- APPA-BR-154: Account number = * → Treated as not supplied; message 'No input received'.
- APPA-BR-154: Account number = 00000000001 → Passed on to the 11-digit check.
- APPA-BR-155: Account number = (blank) → No lookup; the account field shows '*' in red with the message 'No input received'.
- APPA-BR-156: Account number = * → Message 'No input received'.
- APPA-BR-157: Account number = 1234ABC → Message 'Account Filter must be a non-zero 11 digit number'; no lookup.
- APPA-BR-157: Account number = 00000000000 → Message 'Account Filter must be a non-zero 11 digit number'; no lookup.
- APPA-BR-157: Account number = 00000000001 → The number is accepted and the account is looked up.
- APPA-BR-158: Screen = first shown from the menu → Prompt 'Enter or update id of account to display'.
- APPA-BR-158: Account number = 00000000001 found → The account is shown and the prompt 'Enter or update id of account to display' is still shown.
- APPA-BR-160: Account number = (blank) → Screen shown again with 'Account number not provided'
- APPA-BR-160: Account number = 00000000001 → Lookup runs and the account details are shown

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-073: On the account view screen, if the account is not found, should the system stop and not go on to look up the customer? Because of a mismatched message, the legacy code may continue to the customer lookup. (Product owner, account servicing) On APPA-BR-157, APPA-BR-155, APPA-BR-156, APPA-BR-159, APPA-BR-154, APPA-BR-160.
- SME-074: On the account view screen, the error message says the account number must be a non-zero 11-digit number, but only numeric and non-zero are checked. Should exactly 11 digits be required, and should the message keep its current wording, including the double space? (Product owner, account servicing) On APPA-BR-157, APPA-BR-155, APPA-BR-156, APPA-BR-159, APPA-BR-154, APPA-BR-160.
- SME-075: On the account view screen, when no account number is entered, the system sets two different messages: 'Account number not provided' and 'No input received'. Which one should the operator see? (Business analyst) On APPA-BR-157, APPA-BR-155, APPA-BR-156, APPA-BR-159, APPA-BR-154, APPA-BR-160.
- SME-076: On the account view screen, should account details be shown only when the account record is found? Today they also show when only the customer record is found, and they show next to a 'customer not found' or customer-file error message. (Product owner, account servicing) On APPA-BR-157, APPA-BR-155, APPA-BR-156, APPA-BR-159, APPA-BR-154, APPA-BR-160.
- DEF-104: Is this intended? The message 'Account number not provided' is set for a missing account number but is always overwritten by 'No input received' before the screen is sent, so it is never shown. (Subject-matter expert) On APPA-BR-155.
- DEF-105: Is this intended? The success message 'Displaying details of given Account' is defined but never set, so the screen shows the entry prompt even after an account is displayed. (Subject-matter expert) On APPA-BR-159.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).
