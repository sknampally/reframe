# Find a card to update (CCRM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Lets staff fetch the card they want to change, by entering an account and card number or by arriving from the card list, before any edits are allowed. Both numbers are checked (11 and 16 digits) and the card is read by card number only. It must never read a card on invalid keys, and must say clearly when nothing was entered, nothing was found or the read failed.

**User story:** As a staff user, I want to enter an account and card number, or arrive from the card list, and have the card fetched for update, so that I can change the right card.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C07-N-01**: The system shall start a card update with an empty search, prompting 'Please enter Account and Card Number', with only the account and card number open for entry and the card's details empty, and show the searched numbers back (empty when zero). (restates CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075)
- **CCRM-C07-N-02**: The system shall show the current details of a card chosen on the card list for editing straight away, and read them again when the user asks to reload. (restates CCRM-REQ-F-071)
- **CCRM-C07-N-03**: The system shall check what the user entered on each submit and show the resulting step of the update. (restates CCRM-REQ-F-072)
- **CCRM-C07-N-04**: The system shall, before a card is fetched, check only the account and then the card number, treating blank or '*' as not supplied and ignoring any card details typed. (restates CCRM-REQ-F-076, CCRM-REQ-F-077)
- **CCRM-C07-N-05**: The system shall accept the account number only as a non-zero 11-digit number, otherwise showing 'Account number not provided' or 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. (restates CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080)
- **CCRM-C07-N-06**: The system shall accept the card number only as a non-zero 16-digit number and keep it for the rest of the update, otherwise showing 'Card number not provided' or 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an earlier message is shown, and 'No input received' when neither number is given. (restates CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084)
- **CCRM-C07-N-07**: The system shall read the card, by card number alone and without checking the account against it, only when both numbers are valid, showing 'Did not find cards for this search condition' when it does not exist and reporting the failure with its codes when the read cannot be done. (restates CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088)

## Requirements

### Requirement 1: CCRM-REQ-F-069 (formatting)

**Business need (CCRM-C07-N-01):** The system shall start a card update with an empty search, prompting 'Please enter Account and Card Number', with only the account and card number open for entry and the card's details empty, and show the searched numbers back (empty when zero).

**As built today:** When the card update screen is entered fresh (no card details fetched yet on a first entry, or arriving from the main menu for the first time) and no exit or card-list case applies, the system shall clear its update work area, show the empty search screen with the prompt 'Please enter Account and Card Number', and wait for the user's search keys.

#### Acceptance criteria

1. When the card update screen is entered fresh (no card details fetched yet on a first entry, or arriving from the main menu for the first time) and no exit or card-list case applies, the system shall clear its update work area, show the empty search screen with the prompt 'Please enter Account and Card Number', and wait for the user's search keys. (rules CCRM-BR-072)
2. GIVEN Arrived from: main menu option 5 'Credit Card Update' (COMEN01C); Key pressed: ENTER WHEN the card update program processes these inputs THEN The empty card update screen is shown with 'Please enter Account and Card Number'; no card data is read. (CCRM-C07-AC-01; CCRM-BR-072) *Legacy interaction: clear, enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Started by: transaction CCUP with no prior data WHEN the card update program processes these inputs THEN The empty search screen is shown and the program waits for account and card number. (CCRM-C07-AC-02; CCRM-BR-072) *Legacy interaction: clear, enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CCRM-REQ-F-070 (formatting)

**Business need (CCRM-C07-N-01):** The system shall start a card update with an empty search, prompting 'Please enter Account and Card Number', with only the account and card number open for entry and the card's details empty, and show the searched numbers back (empty when zero).

**As built today:** When the card update screen is shown on a first entry (including the fresh search screen after an update has finished or failed), or no card details have been fetched yet, the system shall show the information message 'Please enter Account and Card Number'.

#### Acceptance criteria

1. When the card update screen is shown on a first entry (including the fresh search screen after an update has finished or failed), or no card details have been fetched yet, the system shall show the information message 'Please enter Account and Card Number'. (rules CCRM-BR-073, CCRM-BR-074)
2. GIVEN Arrived from: main menu; Entry: first entry WHEN the card update screen processes these inputs THEN The message 'Please enter Account and Card Number' is shown. (CCRM-C07-AC-03; CCRM-BR-073) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Previous update result: 'Changes committed to database'; Key pressed: ENTER WHEN the card update screen processes these inputs THEN The search keys are cleared and 'Please enter Account and Card Number' is shown. (CCRM-C07-AC-04; CCRM-BR-073) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN entry: from main menu WHEN the card update screen processes these inputs THEN Screen shows 'Please enter Account and Card Number' (CCRM-C07-AC-05; CCRM-BR-074) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
5. GIVEN account: blank; key pressed: Enter WHEN the card update screen processes these inputs THEN Screen shows 'Please enter Account and Card Number' with the error for the missing account (CCRM-C07-AC-06; CCRM-BR-074) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CCRM-REQ-F-071 (legacy interaction)

**Business need (CCRM-C07-N-02):** The system shall show the current details of a card chosen on the card list for editing straight away, and read them again when the user asks to reload.

**As built today:** When the user first arrives from the card list, or presses F12 when the card list was the caller, the system shall read the card for the passed card number and display its current details for editing.

#### Acceptance criteria

1. When the user first arrives from the card list, or presses F12 when the card list was the caller, the system shall read the card for the passed card number and display its current details for editing. (rules CCRM-BR-075)
2. GIVEN On the card list the user marked card 4111111111111111 with 'U' WHEN The Edit card screen opens THEN Card 4111111111111111 is read and its current details are shown for editing (CCRM-C07-AC-32; CCRM-BR-075)
3. GIVEN The Edit card screen was opened from the card list and shows unsaved edits WHEN The user chooses Reload THEN The card is read again for the passed card number and its current stored details are shown for editing (CCRM-C07-AC-33; CCRM-BR-075)

### Requirement 4: CCRM-REQ-F-072 (design note)

**Business need (CCRM-C07-N-03):** The system shall check what the user entered on each submit and show the resulting step of the update.

**As built today:** When the user submits the card update screen and it is not F3/exit, a completed or failed update, a first entry from the card list or menu, F12 from the card list, or a fresh entry with no card fetched, the system shall read and check the entered values, decide the next step of the update and show the resulting screen.

#### Acceptance criteria

1. When the user submits the card update screen and it is not F3/exit, a completed or failed update, a first entry from the card list or menu, F12 from the card list, or a fresh entry with no card fetched, the system shall read and check the entered values, decide the next step of the update and show the resulting screen. (rules CCRM-BR-076, CCRM-BR-077)
2. GIVEN update state: details shown ('S'); key: Enter WHEN the card update processes these inputs THEN The input is read and validated, and the screen is shown again with the outcome. (CCRM-C07-AC-07; CCRM-BR-076) *Legacy interaction: F3, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Card details: shown; Entered name: JOHN Q SMITH; Key pressed: ENTER WHEN the card update program processes these inputs THEN The input is checked, and with no errors the screen shows 'Changes validated.Press F5 to save'. (CCRM-C07-AC-08; CCRM-BR-077)

### Requirement 5: CCRM-REQ-F-073 (formatting)

**Business need (CCRM-C07-N-01):** The system shall start a card update with an empty search, prompting 'Please enter Account and Card Number', with only the account and card number open for entry and the card's details empty, and show the searched numbers back (empty when zero).

**As built today:** When the card update screen is redisplayed and no card has been fetched yet, the system shall show the card name, active status and expiry day, month and year as empty.

#### Acceptance criteria

1. When the card update screen is redisplayed and no card has been fetched yet, the system shall show the card name, active status and expiry day, month and year as empty. (rules CCRM-BR-078)
2. GIVEN update state: no card fetched; account entered: abc (invalid) WHEN the card update processes these inputs THEN The screen comes back with the name, status and expiry fields empty. (CCRM-C07-AC-09; CCRM-BR-078)

### Requirement 6: CCRM-REQ-F-074 (formatting)

**Business need (CCRM-C07-N-01):** The system shall start a card update with an empty search, prompting 'Please enter Account and Card Number', with only the account and card number open for entry and the card's details empty, and show the searched numbers back (empty when zero).

**As built today:** When the card update screen is redisplayed after the first entry, the system shall show the account number and card number searched for, leaving each empty when it is zero.

#### Acceptance criteria

1. When the card update screen is redisplayed after the first entry, the system shall show the account number and card number searched for, leaving each empty when it is zero. (rules CCRM-BR-079)
2. GIVEN account: 00000000011; card number: 0 WHEN the card update processes these inputs THEN The account shows 00000000011 and the card number field is empty. (CCRM-C07-AC-10; CCRM-BR-079)

### Requirement 7: CCRM-REQ-F-075 (formatting)

**Business need (CCRM-C07-N-01):** The system shall start a card update with an empty search, prompting 'Please enter Account and Card Number', with only the account and card number open for entry and the card's details empty, and show the searched numbers back (empty when zero).

**As built today:** When no card details have been fetched yet, the system shall let the user type the account and card number and shall protect the name, status, expiry month and expiry year fields.

#### Acceptance criteria

1. When no card details have been fetched yet, the system shall let the user type the account and card number and shall protect the name, status, expiry month and expiry year fields. (rules CCRM-BR-080)
2. GIVEN entry: from main menu WHEN the card update screen processes these inputs THEN Account and card number are editable; card fields are protected (CCRM-C07-AC-11; CCRM-BR-080)

### Requirement 8: CCRM-REQ-F-076 (design note)

**Business need (CCRM-C07-N-04):** The system shall, before a card is fetched, check only the account and then the card number, treating blank or '*' as not supplied and ignoring any card details typed.

**As built today:** When the account number or card number entered on the card update screen is '*' or blank, the system shall treat it as not supplied, and otherwise shall take the entered value as the account or card number to search for.

#### Acceptance criteria

1. When the account number or card number entered on the card update screen is '*' or blank, the system shall treat it as not supplied, and otherwise shall take the entered value as the account or card number to search for. (rules CCRM-BR-081, CCRM-BR-082)
2. GIVEN Card number: * WHEN the card update program processes these inputs THEN The card number is treated as not supplied, and the later card number check reports 'Card number not provided'. (CCRM-C07-AC-12; CCRM-BR-081)
3. GIVEN Card number: 4111111111111111 WHEN the card update program processes these inputs THEN 4111111111111111 is used as the card number. (CCRM-C07-AC-13; CCRM-BR-081)
4. GIVEN Account number: * WHEN the card update program processes these inputs THEN The account is treated as not supplied, and the later check reports 'Account number not provided'. (CCRM-C07-AC-14; CCRM-BR-082)
5. GIVEN Account number: 00000000001 WHEN the card update program processes these inputs THEN 00000000001 is used as the account number. (CCRM-C07-AC-15; CCRM-BR-082)

### Requirement 9: CCRM-REQ-F-077 (business rule)

**Business need (CCRM-C07-N-04):** The system shall, before a card is fetched, check only the account and then the card number, treating blank or '*' as not supplied and ignoring any card details typed.

**As built today:** When the user submits the screen before any card details have been fetched, the system shall check the account number and then the card number, discard any card name, status or expiry entered, and skip the checks on those card fields.

#### Acceptance criteria

1. When the user submits the screen before any card details have been fetched, the system shall check the account number and then the card number, discard any card name, status or expiry entered, and skip the checks on those card fields. (rules CCRM-BR-083, CCRM-BR-084)
2. GIVEN Card details fetched: no; Account number: 00000000001; Card number: 4111111111111111; Card name: J0HN WHEN the card update program processes these inputs THEN Only the account and card numbers are checked; the card name is ignored and not checked. (CCRM-C07-AC-16; CCRM-BR-083)
3. GIVEN Account number: 00000012345; Card number: 4111111111111111; Card name typed: JANE DOE WHEN the Card Update screen processes these inputs THEN Only the two search keys are checked; the typed name is discarded. (CCRM-C07-AC-17; CCRM-BR-084)

### Requirement 10: CCRM-REQ-F-078 (business rule)

**Business need (CCRM-C07-N-05):** The system shall accept the account number only as a non-zero 11-digit number, otherwise showing 'Account number not provided' or 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.

**As built today:** When no card details have been fetched yet and the account number entered is blank, '*' or all zeros, the system shall treat the input as in error and show 'Account number not provided'.

#### Acceptance criteria

1. When no card details have been fetched yet and the account number entered is blank, '*' or all zeros, the system shall treat the input as in error and show 'Account number not provided'. (rules CCRM-BR-085)
2. GIVEN Account number: 00000000000; Card number: 4111111111111111 WHEN the card update program processes these inputs THEN Input error; message 'Account number not provided'. (CCRM-C07-AC-18; CCRM-BR-085)
3. GIVEN Account number: (blank); Card number: 4111111111111111 WHEN the card update program processes these inputs THEN Input error; message 'Account number not provided'. (CCRM-C07-AC-19; CCRM-BR-085)

### Requirement 11: CCRM-REQ-F-079 (business rule)

**Business need (CCRM-C07-N-05):** The system shall accept the account number only as a non-zero 11-digit number, otherwise showing 'Account number not provided' or 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.

**As built today:** When no card details have been fetched yet and the account number entered is not all digits, the system shall treat the input as in error and show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.

#### Acceptance criteria

1. When no card details have been fetched yet and the account number entered is not all digits, the system shall treat the input as in error and show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. (rules CCRM-BR-086)
2. GIVEN Account number: 1234ABC8901 WHEN the card update program processes these inputs THEN Input error; message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. (CCRM-C07-AC-20; CCRM-BR-086)

### Requirement 12: CCRM-REQ-F-080 (business rule)

**Business need (CCRM-C07-N-05):** The system shall accept the account number only as a non-zero 11-digit number, otherwise showing 'Account number not provided' or 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.

**As built today:** When the account number entered is an 11-digit non-zero number, the system shall accept it as the account to search for.

#### Acceptance criteria

1. When the account number entered is an 11-digit non-zero number, the system shall accept it as the account to search for. (rules CCRM-BR-087)
2. GIVEN Account number: 00000000001 WHEN the card update program processes these inputs THEN The account number is accepted and used for the card lookup. (CCRM-C07-AC-21; CCRM-BR-087)

### Requirement 13: CCRM-REQ-F-081 (business rule)

**Business need (CCRM-C07-N-06):** The system shall accept the card number only as a non-zero 16-digit number and keep it for the rest of the update, otherwise showing 'Card number not provided' or 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an earlier message is shown, and 'No input received' when neither number is given.

**As built today:** When the card number is blank, '*' or all zeros, the system shall raise an input error and show 'Card number not provided' unless an earlier message (such as for the account number) is already set.

#### Acceptance criteria

1. When the card number is blank, '*' or all zeros, the system shall raise an input error and show 'Card number not provided' unless an earlier message (such as for the account number) is already set. (rules CCRM-BR-088)
2. GIVEN Account number: 00000012345; Card number: 0000000000000000 WHEN the Card Update screen processes these inputs THEN Input error; message 'Card number not provided'. (CCRM-C07-AC-22; CCRM-BR-088)
3. GIVEN Account number: (blank); Card number: * WHEN the Card Update screen processes these inputs THEN Input error; the card message is not shown because the account message was set first. (CCRM-C07-AC-23; CCRM-BR-088)

### Requirement 14: CCRM-REQ-F-082 (business rule)

**Business need (CCRM-C07-N-06):** The system shall accept the card number only as a non-zero 16-digit number and keep it for the rest of the update, otherwise showing 'Card number not provided' or 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an earlier message is shown, and 'No input received' when neither number is given.

**As built today:** When the card number is not made up of exactly 16 digits, the system shall raise an input error and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an earlier message is already set.

#### Acceptance criteria

1. When the card number is not made up of exactly 16 digits, the system shall raise an input error and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an earlier message is already set. (rules CCRM-BR-089)
2. GIVEN Account number: 00000012345; Card number: 41111111111111X1 WHEN the Card Update screen processes these inputs THEN Input error; message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. (CCRM-C07-AC-24; CCRM-BR-089)
3. GIVEN Account number: 00000012345; Card number: 4111 WHEN the Card Update screen processes these inputs THEN Input error; same message, because the short entry is padded with spaces and is not numeric. (CCRM-C07-AC-25; CCRM-BR-089)

### Requirement 15: CCRM-REQ-F-083 (design note)

**Business need (CCRM-C07-N-06):** The system shall accept the card number only as a non-zero 16-digit number and keep it for the rest of the update, otherwise showing 'Card number not provided' or 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an earlier message is shown, and 'No input received' when neither number is given.

**As built today:** When the card number is 16 digits and not all zeros, the system shall mark it valid and carry it in the session for later screens.

#### Acceptance criteria

1. When the card number is 16 digits and not all zeros, the system shall mark it valid and carry it in the session for later screens. (rules CCRM-BR-090)
2. GIVEN Card number: 4111111111111111 WHEN the Card Update screen processes these inputs THEN Card number accepted and kept for the session. (CCRM-C07-AC-26; CCRM-BR-090)

### Requirement 16: CCRM-REQ-F-084 (business rule)

**Business need (CCRM-C07-N-06):** The system shall accept the card number only as a non-zero 16-digit number and keep it for the rest of the update, otherwise showing 'Card number not provided' or 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an earlier message is shown, and 'No input received' when neither number is given.

**As built today:** When the user submits the screen before any card details have been fetched and both the account number and the card number are left blank, the system shall show 'No input received' in place of any other message.

#### Acceptance criteria

1. When the user submits the screen before any card details have been fetched and both the account number and the card number are left blank, the system shall show 'No input received' in place of any other message. (rules CCRM-BR-091, CCRM-BR-092)
2. GIVEN Account number: (blank); Card number: (blank) WHEN the card update program processes these inputs THEN Input error; message 'No input received'. (CCRM-C07-AC-27; CCRM-BR-091)
3. GIVEN Account number: (blank); Card number: (blank) WHEN the Card Update screen processes these inputs THEN Message 'No input received'. (CCRM-C07-AC-28; CCRM-BR-092)

### Requirement 17: CCRM-REQ-F-085 (business rule)

**Business need (CCRM-C07-N-07):** The system shall read the card, by card number alone and without checking the account against it, only when both numbers are valid, showing 'Did not find cards for this search condition' when it does not exist and reporting the failure with its codes when the read cannot be done.

**As built today:** When the search keys are checked, the system shall read the card only if both the account number and the card number passed their checks.

#### Acceptance criteria

1. When the search keys are checked, the system shall read the card only if both the account number and the card number passed their checks. (rules CCRM-BR-093)
2. GIVEN Account number: 00000012345; Card number: 41111111111111X1 WHEN the Card Update screen processes these inputs THEN No card file read; the error message is shown. (CCRM-C07-AC-29; CCRM-BR-093)

### Requirement 18: CCRM-REQ-F-086 (business rule)

**Business need (CCRM-C07-N-07):** The system shall read the card, by card number alone and without checking the account against it, only when both numbers are valid, showing 'Did not find cards for this search condition' when it does not exist and reporting the failure with its codes when the read cannot be done.

**As built today:** When both search keys are valid and the card details have not yet been fetched (or the user arrives from the card list), the system shall read the card file (CARDDAT) by the 16-digit card number alone, without using the account number in the read or checking it against the card.

#### Acceptance criteria

1. When both search keys are valid and the card details have not yet been fetched (or the user arrives from the card list), the system shall read the card file (CARDDAT) by the 16-digit card number alone, without using the account number in the read or checking it against the card. (rules CCRM-BR-094)
2. GIVEN Account number: 00000099999; Card number: 4111111111111111 (belongs to account 00000012345) WHEN the Card Update screen processes these inputs THEN The card is found and its details are shown for update; the mismatched account is not reported. (CCRM-C07-AC-30; CCRM-BR-094)

### Requirement 19: CCRM-REQ-F-087 (business rule)

**Business need (CCRM-C07-N-07):** The system shall read the card, by card number alone and without checking the account against it, only when both numbers are valid, showing 'Did not find cards for this search condition' when it does not exist and reporting the failure with its codes when the read cannot be done.

**As built today:** If no card exists for the searched card number, then the system shall treat it as an input error, mark both the account and card search keys invalid, and show 'Did not find cards for this search condition' unless an earlier message is already set.

#### Acceptance criteria

1. If no card exists for the searched card number, then the system shall treat it as an input error, mark both the account and card search keys invalid, and show 'Did not find cards for this search condition' unless an earlier message is already set. (rules CCRM-BR-095)
2. GIVEN Account number: 00000012345; Card number: 4999999999999999 (not on file) WHEN the Card Update screen processes these inputs THEN Input error; both search fields flagged; message 'Did not find cards for this search condition'. (CCRM-C07-AC-31; CCRM-BR-095)

### Requirement 20: CCRM-REQ-F-088 (error handling)

**Business need (CCRM-C07-N-07):** The system shall read the card, by card number alone and without checking the account against it, only when both numbers are valid, showing 'Did not find cards for this search condition' when it does not exist and reporting the failure with its codes when the read cannot be done.

**As built today:** If reading the card file fails for any reason other than not found, then the system shall treat it as an input error and show 'File Error: READ on CARDDAT returned RESP n,RESP2 m' with the file's response codes.

#### Acceptance criteria

1. If reading the card file fails for any reason other than not found, then the system shall treat it as an input error and show 'File Error: READ on CARDDAT returned RESP n,RESP2 m' with the file's response codes. (rules CCRM-BR-096)
2. GIVEN Valid account and card numbers are entered and reading the card fails for a reason other than not found WHEN The card read runs THEN The input is treated as in error and 'File Error: READ on CARDDAT returned RESP n,RESP2 m' is shown with the response codes filled in (CCRM-C07-AC-34; CCRM-BR-096)

## Screens and components

### Edit card (S-CARD-EDIT)

Change a card's name, active status and expiry; the card comes from the card list or is found here by account and card number.

Prototype: `ui-reference/index.html#/S-CARD-EDIT`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Edit card | page |  |  |  | CCRM-REQ-F-069, CCRM-REQ-F-071 |
| Find the card | form | Shown only when the page opens without a card; entered card details are ignored until a card is loaded |  |  | CCRM-REQ-F-077, CCRM-REQ-F-084 |
| Account number | text | 11 digits; read-only once the card is loaded | Required: 'Account number not provided' ('No input received' when both are blank). Digits only: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. |  | CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080 |
| Card number | text | 16 digits; read-only once the card is loaded | Required: 'Card number not provided'. Exactly 16 digits: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. |  | CCRM-REQ-F-081, CCRM-REQ-F-082 |
| Find card | button |  |  |  | CCRM-REQ-F-086 |
| No card found | message |  | 'Did not find cards for this search condition' — check both numbers. |  | CCRM-REQ-F-087 |

Also in its journeys, with nothing of this capability: Cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-075 Show selected card from card list: session plumbing.

## Data models

#### CSMSG02Y

File record of COCRDUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT02Y

File record of COCRDUPC. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(59) | text, 59 characters | string | VARCHAR(59) |  |

- COCOM01Y (working storage of COCRDUPC): see data-contracts.md.
- COTTL01Y (working storage of COCRDUPC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDUPC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDUPC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDUPC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-072 | Present empty search screen on fresh entry | formatting | WHEN the card update screen is entered fresh (no card details fetched yet on a first entry, or arriving from the main menu for the first time) and no exit or card-list case applies, THE card update program SHALL clear its update work area, show the empty search screen with the prompt 'Please enter Account and Card Number', and wait for the user's search keys. | medium | app/cbl/COCRDUPC.cbl:388-394, app/cbl/COCRDUPC.cbl:502-511, app/cbl/COCRDUPC.cbl:1084-1085, app/cbl/COCRDUPC.cbl:1140-1142 |
| CCRM-BR-073 | Prompt for search keys on first entry | formatting | WHEN the card update screen is shown on a first entry (including the fresh search screen after an update has finished or failed), THE card update screen SHALL show the message 'Please enter Account and Card Number'. | medium | app/cbl/COCRDUPC.cbl:1138-1142, app/cbl/COCRDUPC.cbl:162-163, app/cbl/COCRDUPC.cbl:517-525 |
| CCRM-BR-074 | Prompt for search keys when details not fetched | formatting | WHEN the card update screen is shown on first entry, or no card details have been fetched yet, THE card update screen SHALL show the information message 'Please enter Account and Card Number'. | medium | app/cbl/COCRDUPC.cbl:1139-1144, app/cbl/COCRDUPC.cbl:162-163, app/cbl/COCRDUPC.cbl:278-280, app/cbl/COCRDUPC.cbl:502-527 |
| CCRM-BR-075 | Show selected card from card list | legacy interaction | WHEN the user first arrives from the card list, or presses F12 when the card list was the caller, THE card update SHALL read the card for the passed card number and display its current details for editing. | medium | app/cbl/COCRDUPC.cbl:482-497, app/cbl/COCRDUPC.cbl:1343-1370, app/cbl/COCRDUPC.cbl:1376-1390, app/cbl/COCRDLIC.cbl:559-569 |
| CCRM-BR-076 | Route update request to input processing | design note | WHEN none of these applies: F3, a completed or failed update, a first entry from the card list or menu, F12 from the card list, or a first entry with no card fetched, THE card update SHALL read and check the screen input, decide the next step of the update and redisplay the screen. | medium | app/cbl/COCRDUPC.cbl:429-543 |
| CCRM-BR-077 | Process operator input and respond | design note | WHEN the user submits the card update screen and it is not an exit, an arrival from the card list, a fresh entry, or the screen after a finished or failed update, THE card update program SHALL read and check the entered values, decide the next step of the update, and show the resulting screen. | medium | app/cbl/COCRDUPC.cbl:535-542, app/cbl/COCRDUPC.cbl:564-573 |
| CCRM-BR-078 | Blank card details before fetch | formatting | WHEN the screen is redisplayed and no card has been fetched yet, THE card update SHALL show the card name, active status and expiry day, month and year as empty. | medium | app/cbl/COCRDUPC.cbl:1084-1086, app/cbl/COCRDUPC.cbl:1099-1106 |
| CCRM-BR-079 | Show search keys on screen redisplay | formatting | WHEN the screen is redisplayed after the first entry, THE card update SHALL show the account number and card number searched for, leaving each empty when it is zero. | medium | app/cbl/COCRDUPC.cbl:1084-1097 |
| CCRM-BR-080 | Field editability by update stage | formatting | WHEN no card details have been fetched yet, THE card update screen SHALL let the user type the account and card number and SHALL protect the name, status, expiry month and expiry year fields. | medium | app/cbl/COCRDUPC.cbl:1168-1208, app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:988-1001 |
| CCRM-BR-081 | Interpret entered card number | design note | WHEN the card number entered on the card update screen is '*' or blank, THE card update program SHALL treat the card number as not supplied; otherwise it SHALL take the entered value as the card number to search for and update. | medium | app/cbl/COCRDUPC.cbl:598-605, app/cbl/COCRDUPC.cbl:768-779 |
| CCRM-BR-082 | Interpret entered account number | design note | WHEN the account number entered on the card update screen is '*' or blank, THE card update program SHALL treat the account number as not supplied; otherwise it SHALL take the entered value as the account to search for. | medium | app/cbl/COCRDUPC.cbl:589-596, app/cbl/COCRDUPC.cbl:725-735 |
| CCRM-BR-083 | Skip edits when details not fetched | business rule | WHEN the user submits the screen before any card details have been fetched, THE card update program SHALL check only the account and card numbers, discard any card name, status or expiry entered, and skip the checks on those card fields. | medium | app/cbl/COCRDUPC.cbl:641-665, app/cbl/COCRDUPC.cbl:185-186 |
| CCRM-BR-084 | Validate search keys before fetch | business rule | WHEN the user submits the search screen before card details have been fetched, THE Card Update screen SHALL check the account number and then the card number, discard any card detail fields entered, and skip the card detail checks. | high | app/cbl/COCRDUPC.cbl:598-605, app/cbl/COCRDUPC.cbl:641-665, app/cbl/COCRDUPC.cbl:762-800, app/cbl/COCRDUPC.cbl:178-186 |
| CCRM-BR-085 | Validate account number search key | business rule | WHEN no card details have been fetched yet and the account number entered is blank, '*' or all zeros, THE card update program SHALL treat the input as in error and show 'Account number not provided'. | medium | app/cbl/COCRDUPC.cbl:645-651, app/cbl/COCRDUPC.cbl:721-756, app/cbl/COCRDUPC.cbl:177-178, app/cbl/COCRDUPC.cbl:589-596 |
| CCRM-BR-086 | Validate account number search key | business rule | WHEN no card details have been fetched yet and the account number entered is not all digits, THE card update program SHALL treat the input as in error and show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. | medium | app/cbl/COCRDUPC.cbl:645-651, app/cbl/COCRDUPC.cbl:721-756, app/cbl/COCRDUPC.cbl:177-178, app/cbl/COCRDUPC.cbl:589-596 |
| CCRM-BR-087 | Validate account number search key | business rule | WHEN the account number entered is an 11-digit non-zero number, THE card update program SHALL accept it as the account to search for. | medium | app/cbl/COCRDUPC.cbl:645-651, app/cbl/COCRDUPC.cbl:721-756, app/cbl/COCRDUPC.cbl:177-178, app/cbl/COCRDUPC.cbl:589-596 |
| CCRM-BR-088 | Validate card number search key | business rule | WHEN the card number is blank, '*' or all zeros, THE Card Update screen SHALL raise an input error and show 'Card number not provided' unless an earlier message (such as for the account number) is already set. | high | app/cbl/COCRDUPC.cbl:598-605, app/cbl/COCRDUPC.cbl:641-665, app/cbl/COCRDUPC.cbl:762-800, app/cbl/COCRDUPC.cbl:178-186 |
| CCRM-BR-089 | Validate card number search key | business rule | WHEN the card number is not made up of exactly 16 digits, THE Card Update screen SHALL raise an input error and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an earlier message is already set. | high | app/cbl/COCRDUPC.cbl:598-605, app/cbl/COCRDUPC.cbl:641-665, app/cbl/COCRDUPC.cbl:762-800, app/cbl/COCRDUPC.cbl:178-186 |
| CCRM-BR-090 | Validate card number search key | design note | WHEN the card number is 16 digits and not all zeros, THE Card Update screen SHALL mark it valid and carry it in the session for later screens. | high | app/cbl/COCRDUPC.cbl:598-605, app/cbl/COCRDUPC.cbl:641-665, app/cbl/COCRDUPC.cbl:762-800, app/cbl/COCRDUPC.cbl:178-186 |
| CCRM-BR-091 | Skip edits when details not fetched | business rule | WHEN the user submits the screen before any card details have been fetched and both the account number and the card number are blank, THE card update program SHALL show 'No input received'. | medium | app/cbl/COCRDUPC.cbl:641-665, app/cbl/COCRDUPC.cbl:185-186 |
| CCRM-BR-092 | Validate search keys before fetch | business rule | WHEN both the account number and card number are left blank, THE Card Update screen SHALL show 'No input received' in place of any other message. | high | app/cbl/COCRDUPC.cbl:598-605, app/cbl/COCRDUPC.cbl:641-665, app/cbl/COCRDUPC.cbl:762-800, app/cbl/COCRDUPC.cbl:178-186 |
| CCRM-BR-093 | Card number search key must be a non-zero 16-digit number | business rule | WHEN the search keys are checked, THE Card Update screen SHALL read the card only if both the account number and the card number passed their checks. | high | app/cbl/COCRDUPC.cbl:598-605, app/cbl/COCRDUPC.cbl:641-665, app/cbl/COCRDUPC.cbl:762-800, app/cbl/COCRDUPC.cbl:178-186 |
| CCRM-BR-094 | Retrieve card and capture original details | business rule | WHEN both search keys are valid and the card details have not yet been fetched (or the user arrives from the card list), THE Card Update screen SHALL read the card file (CARDDAT) by the 16-digit card number alone; the account number entered is not used in the read and is not checked against the card. | high | app/cbl/COCRDUPC.cbl:1343-1372, app/cbl/COCRDUPC.cbl:1376-1413, app/cbl/COCRDUPC.cbl:130-149, app/cbl/COCRDUPC.cbl:160-161 |
| CCRM-BR-095 | Report card not found | business rule | WHEN no card exists for the searched card number, THE Card Update screen SHALL treat it as an input error, mark both the account and card search keys invalid, and show 'Did not find cards for this search condition' unless an earlier message is already set. | high | app/cbl/COCRDUPC.cbl:1343-1372, app/cbl/COCRDUPC.cbl:1376-1413, app/cbl/COCRDUPC.cbl:130-149, app/cbl/COCRDUPC.cbl:160-161 |
| CCRM-BR-096 | Card lookup is by card number only; account is not verified against the card | error handling | WHEN reading the card file fails for any reason other than not found, THE Card Update screen SHALL treat it as an input error and show 'File Error: READ on CARDDAT returned RESP n,RESP2 m' with the file's response codes. | high | app/cbl/COCRDUPC.cbl:1343-1372, app/cbl/COCRDUPC.cbl:1376-1413, app/cbl/COCRDUPC.cbl:130-149, app/cbl/COCRDUPC.cbl:160-161 |

### Worked examples

- CCRM-BR-072: Arrived from = main menu option 5 'Credit Card Update' (COMEN01C); Key pressed = ENTER → The empty card update screen is shown with 'Please enter Account and Card Number'; no card data is read.
- CCRM-BR-072: Started by = transaction CCUP with no prior data → The empty search screen is shown and the program waits for account and card number.
- CCRM-BR-073: Arrived from = main menu; Entry = first entry → The message 'Please enter Account and Card Number' is shown.
- CCRM-BR-073: Previous update result = 'Changes committed to database'; Key pressed = ENTER → The search keys are cleared and 'Please enter Account and Card Number' is shown.
- CCRM-BR-074: entry = from main menu → Screen shows 'Please enter Account and Card Number'
- CCRM-BR-074: account = blank; key pressed = Enter → Screen shows 'Please enter Account and Card Number' with the error for the missing account
- CCRM-BR-075: caller = COCRDLIC; key = F12; unsaved edits = name changed → The edits are discarded and the stored details are shown again.
- CCRM-BR-076: update state = details shown ('S'); key = Enter → The input is read and validated, and the screen is shown again with the outcome.
- CCRM-BR-077: Card details = shown; Entered name = JOHN Q SMITH; Key pressed = ENTER → The input is checked, and with no errors the screen shows 'Changes validated.Press F5 to save'.
- CCRM-BR-078: update state = no card fetched; account entered = abc (invalid) → The screen comes back with the name, status and expiry fields empty.
- CCRM-BR-079: account = 00000000011; card number = 0 → The account shows 00000000011 and the card number field is empty.
- CCRM-BR-080: entry = from main menu → Account and card number are editable; card fields are protected
- CCRM-BR-081: Card number = * → The card number is treated as not supplied, and the later card number check reports 'Card number not provided'.
- CCRM-BR-081: Card number = 4111111111111111 → 4111111111111111 is used as the card number.
- CCRM-BR-082: Account number = * → The account is treated as not supplied, and the later check reports 'Account number not provided'.
- CCRM-BR-082: Account number = 00000000001 → 00000000001 is used as the account number.
- CCRM-BR-083: Card details fetched = no; Account number = 00000000001; Card number = 4111111111111111; Card name = J0HN → Only the account and card numbers are checked; the card name is ignored and not checked.
- CCRM-BR-084: Account number = 00000012345; Card number = 4111111111111111; Card name typed = JANE DOE → Only the two search keys are checked; the typed name is discarded.
- CCRM-BR-085: Account number = 00000000000; Card number = 4111111111111111 → Input error; message 'Account number not provided'.
- CCRM-BR-085: Account number = (blank); Card number = 4111111111111111 → Input error; message 'Account number not provided'.
- CCRM-BR-086: Account number = 1234ABC8901 → Input error; message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.
- CCRM-BR-087: Account number = 00000000001 → The account number is accepted and used for the card lookup.
- CCRM-BR-088: Account number = 00000012345; Card number = 0000000000000000 → Input error; message 'Card number not provided'.
- CCRM-BR-088: Account number = (blank); Card number = * → Input error; the card message is not shown because the account message was set first.
- CCRM-BR-089: Account number = 00000012345; Card number = 41111111111111X1 → Input error; message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'.
- CCRM-BR-089: Account number = 00000012345; Card number = 4111 → Input error; same message, because the short entry is padded with spaces and is not numeric.
- CCRM-BR-090: Card number = 4111111111111111 → Card number accepted and kept for the session.
- CCRM-BR-091: Account number = (blank); Card number = (blank) → Input error; message 'No input received'.
- CCRM-BR-092: Account number = (blank); Card number = (blank) → Message 'No input received'.
- CCRM-BR-093: Account number = 00000012345; Card number = 41111111111111X1 → No card file read; the error message is shown.
- CCRM-BR-094: Account number = 00000099999; Card number = 4111111111111111 (belongs to account 00000012345) → The card is found and its details are shown for update; the mismatched account is not reported.
- CCRM-BR-095: Account number = 00000012345; Card number = 4999999999999999 (not on file) → Input error; both search fields flagged; message 'Did not find cards for this search condition'.

## Decision tables

#### Search key checks before a card is fetched

| Account number entered | Card number entered | Message shown and whether the card is read | Rule |
|---|---|---|---|
| blank | blank | Show 'No input received' in place of any other message | CCRM-BR-092 |
| blank, '*' or all zeros | any | Input error; show 'Account number not provided' | CCRM-BR-085 |
| not all digits | any | Input error; show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' | CCRM-BR-086 |
| 11-digit non-zero number | blank, '*' or all zeros | Input error; show 'Card number not provided' | CCRM-BR-088 |
| 11-digit non-zero number | not exactly 16 digits | Input error; show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' | CCRM-BR-089 |
| 11-digit non-zero number | 16 digits, not all zeros | Both keys valid; read the card by card number | CCRM-BR-093 |
| '*' or all zeros | '*' or all zeros | **Gap:** On the card update screen 'No input received' is given only when both keys are blank; no rule says whether it also applies when both are '*' or zeros (the card detail screen does so, R1). | |

#### Card file read outcome

| Both search keys valid | Card read result | What the screen shows | Rule |
|---|---|---|---|
| yes | found | Show 'Details of selected card shown above' and keep the original values |  |
| yes | not found | Input error; mark both keys invalid; show 'Did not find cards for this search condition' | CCRM-BR-095 |
| yes | other failure | Input error; show 'File Error: READ on CARDDAT returned RESP n,RESP2 m' | CCRM-BR-096 |


## Design notes

- CCRM-BR-076: Model the card update as an explicit state machine (search, details shown, errors, validated, saved, lock failed, save failed); a submit that is not exit, reload or a fresh entry is routed to input validation, which picks the next state.
- CCRM-BR-077: Same routing as above: one submit handler that validates the form for the current state and returns the next state and screen; no separate entry point is needed.
- CCRM-BR-081: Normalise the card number input: blank or '*' becomes 'not supplied' (null) before validation; any other value is passed to the 16-digit check.
- CCRM-BR-082: Normalise the account number input: blank or '*' becomes 'not supplied' (null) before validation; any other value is passed to the 11-digit check.
- CCRM-BR-090: Once validated, keep the card number in the update's server-side or form state so the later fetch, edit and save steps use the same card.

## Open questions

- SME-111: On the card update screen, the 'could not lock record' and 'update failed' messages exist in two versions, one plain and one that includes the internal file name. Which exact wording should the new system show? (Business analyst) On CCRM-BR-078, CCRM-BR-079, CCRM-BR-073, CCRM-BR-074.
- SME-112: After a card update is saved, should the user see the saved card details again, or should a new search start? (Product owner) On CCRM-BR-078, CCRM-BR-079, CCRM-BR-073, CCRM-BR-074.
- SME-113: Should users be able to edit the card's expiry day on the card update screen, and if so, how should it be validated? Today the day entered is written to the card without any check, but the screen always shows the stored day again and treats it as not editable. (Card operations business owner) On CCRM-BR-078, CCRM-BR-076, CCRM-BR-079, CCRM-BR-091, CCRM-BR-073, CCRM-BR-074.
- SME-114: When a card is updated, should its existing CVV (verification value) be kept unchanged? Today the update writes a new value that the user does not enter, which appears to be empty. If a new value is intended, where should it come from? (Card operations business owner) On CCRM-BR-078, CCRM-BR-079, CCRM-BR-073, CCRM-BR-074.
- SME-115: On the card update screen, when the update reaches a state the program does not recognise, it ends with code '0001' and the message 'UNEXPECTED DATA SCENARIO'. Should this be a stated requirement, and how should the user see it in the new system? (Business analyst) On CCRM-BR-076, CCRM-BR-091.
- SME-116: A failed card update is recorded with two different codes, 'L' and 'F'. Is there any business difference between them? (Business analyst) On CCRM-BR-076, CCRM-BR-091.
- SME-117: When checking for card changes, the update screen ignores upper and lower case, so changing only the case of the name on the card counts as no change. Should the new system keep this? (Card operations business owner) On CCRM-BR-076, CCRM-BR-091.
- SME-118: Before a card can be updated, must the card's stored account match the account number the user entered? Should an update ever be allowed to move a card to a different account? (Card operations business owner) On CCRM-BR-096.
- DEF-042: Confirm this is deliberate: The card is looked up by card number only, so a card can be shown and updated under any valid account number the user types; the account entered is never checked against the card's account, despite the paragraph name and the 'search condition' message implying an account-and-card match. (Subject-matter expert) On CCRM-BR-094, CCRM-BR-095, CCRM-BR-096.
- DEF-127: Is this intended? This path sets the show-details state even when the card read fails. 2000-DECIDE-ACTION sets that state only when the card was found, so after a failed read the screen offers empty details for editing. (Subject-matter expert) On CCRM-BR-075.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (34 in all).
