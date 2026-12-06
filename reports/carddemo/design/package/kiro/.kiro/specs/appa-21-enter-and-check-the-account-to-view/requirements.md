# Requirements: Enter and check the account to view (APPA-C21)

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
