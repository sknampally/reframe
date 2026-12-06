# Requirements: Find a card to update (CCRM-C07)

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
