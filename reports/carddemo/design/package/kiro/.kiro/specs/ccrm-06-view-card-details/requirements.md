# Requirements: View card details (CCRM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Shows staff a credit card's embossed name, expiry month and year and active status, either straight from the card list or after a search, and returns them to where they came from. It must never reveal the card's CVV code or expiry day.

**User story:** As a staff user, I want to look up a credit card by account and card number and see its details, so that I can check the card's name, expiry and active status.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C06-N-01**: The system shall show the card chosen on the card list without asking for input, show an empty search when opened from anywhere else, and on each search either show the error or the card. (restates CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061)
- **CCRM-C06-N-02**: The system shall show 'No input received' when neither account nor card number is given, mark each missing field with '*' in red with the cursor on the account field when it is missing, and show the entered numbers back, leaving zero values empty. (restates CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064)
- **CCRM-C06-N-03**: The system shall show a found card's embossed name, expiry month, expiry year and active status, and never its CVV code or expiry day. (restates CCRM-REQ-F-065)
- **CCRM-C06-N-04**: The system shall offer only search and exit on the card details screen, and on exit return the user to the screen that opened it, or to the main menu when there is none. (restates CCRM-REQ-F-066, CCRM-REQ-F-067)
- **CCRM-C06-N-05**: The system shall keep the card details screen ready for the user's next search after each response, and stop with 'UNEXPECTED DATA SCENARIO' (code '0001') if it is reached in a state it does not recognise. (restates CCRM-REQ-N-001, CCRM-REQ-F-068)

## Requirements

### Requirement 1: CCRM-REQ-F-059 (business rule)

**Business need (CCRM-C06-N-01):** The system shall show the card chosen on the card list without asking for input, show an empty search when opened from anywhere else, and on each search either show the error or the card.

**As built today:** When the card detail screen is first entered from the card list ('COCRDLIC'), the system shall take the account and card chosen on the list as already validated, look the card up and display it without asking for input.

#### Acceptance criteria

1. When the card detail screen is first entered from the card list ('COCRDLIC'), the system shall take the account and card chosen on the list as already validated, look the card up and display it without asking for input. (rules CCRM-BR-061)
2. GIVEN Caller: COCRDLIC; Selected card: 4111111111111111 WHEN the card detail screen processes these inputs THEN The card's details are shown straight away. (CCRM-C06-AC-01; CCRM-BR-061)

### Requirement 2: CCRM-REQ-F-060 (business rule)

**Business need (CCRM-C06-N-01):** The system shall show the card chosen on the card list without asking for input, show an empty search when opened from anywhere else, and on each search either show the error or the card.

**As built today:** When the card detail screen is first entered from any other program, such as the main menu, the system shall show an empty search screen for the user to enter account and card number.

#### Acceptance criteria

1. When the card detail screen is first entered from any other program, such as the main menu, the system shall show an empty search screen for the user to enter account and card number. (rules CCRM-BR-062)
2. GIVEN Caller: COMEN01C (menu option 4) WHEN the card detail screen processes these inputs THEN Blank search screen with 'Please enter Account and Card Number'. (CCRM-C06-AC-02; CCRM-BR-062) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CCRM-REQ-F-061 (business rule)

**Business need (CCRM-C06-N-01):** The system shall show the card chosen on the card list without asking for input, show an empty search when opened from anywhere else, and on each search either show the error or the card.

**As built today:** When the user submits the search screen, the system shall check the entries and either show the screen again with the error, or look the card up and show it.

#### Acceptance criteria

1. When the user submits the search screen, the system shall check the entries and either show the screen again with the error, or look the card up and show it. (rules CCRM-BR-063)
2. GIVEN Account number: (blank) WHEN the card detail screen processes these inputs THEN Screen shown again with the error; no lookup. (CCRM-C06-AC-03; CCRM-BR-063)
3. GIVEN Account number: 00000000001; Card number: 4111111111111111 WHEN the card detail screen processes these inputs THEN Card is looked up and shown. (CCRM-C06-AC-04; CCRM-BR-063)

### Requirement 4: CCRM-REQ-F-062 (business rule)

**Business need (CCRM-C06-N-02):** The system shall show 'No input received' when neither account nor card number is given, mark each missing field with '*' in red with the cursor on the account field when it is missing, and show the entered numbers back, leaving zero values empty.

**As built today:** If both the account number and the card number are blank, '*' or zero, then the system shall show the message 'No input received' in place of 'Account number not provided'.

#### Acceptance criteria

1. If both the account number and the card number are blank, '*' or zero, then the system shall show the message 'No input received' in place of 'Account number not provided'. (rules CCRM-BR-064)
2. GIVEN Account number: (blank); Card number: (blank) WHEN the card detail screen processes these inputs THEN Message 'No input received'; no card lookup. (CCRM-C06-AC-05; CCRM-BR-064)
3. GIVEN Account number: *; Card number: * WHEN the card detail screen processes these inputs THEN Message 'No input received'. (CCRM-C06-AC-06; CCRM-BR-064)

### Requirement 5: CCRM-REQ-F-063 (formatting)

**Business need (CCRM-C06-N-02):** The system shall show 'No input received' when neither account nor card number is given, mark each missing field with '*' in red with the cursor on the account field when it is missing, and show the entered numbers back, leaving zero values empty.

**As built today:** When the user resubmits the screen with a search field blank, '*' or zero, the system shall show '*' in red in that field, and place the cursor on the account field when the account is missing.

#### Acceptance criteria

1. When the user resubmits the screen with a search field blank, '*' or zero, the system shall show '*' in red in that field, and place the cursor on the account field when the account is missing. (rules CCRM-BR-065)
2. GIVEN Account number: (blank); Card number: (blank) WHEN the card detail screen processes these inputs THEN Both fields show '*' in red; cursor on the account field; message 'No input received'. (CCRM-C06-AC-07; CCRM-BR-065) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: CCRM-REQ-F-064 (formatting)

**Business need (CCRM-C06-N-02):** The system shall show 'No input received' when neither account nor card number is given, mark each missing field with '*' in red with the cursor on the account field when it is missing, and show the entered numbers back, leaving zero values empty.

**As built today:** The system shall show the entered account number and card number in the search fields when they are not zero, and leave them empty when they are zero.

#### Acceptance criteria

1. The system shall show the entered account number and card number in the search fields when they are not zero, and leave them empty when they are zero. (rules CCRM-BR-066)
2. GIVEN Account number: 00000000001; Card number: 4111111111111111 WHEN the card detail screen processes these inputs THEN Both values appear in the search fields. (CCRM-C06-AC-08; CCRM-BR-066)

### Requirement 7: CCRM-REQ-F-065 (formatting)

**Business need (CCRM-C06-N-03):** The system shall show a found card's embossed name, expiry month, expiry year and active status, and never its CVV code or expiry day.

**As built today:** When a card is found, the system shall show its embossed name, expiry month, expiry year and active status, and shall not show its CVV code or expiry day.

#### Acceptance criteria

1. When a card is found, the system shall show its embossed name, expiry month, expiry year and active status, and shall not show its CVV code or expiry day. (rules CCRM-BR-067)
2. GIVEN Card 4111111111111111 is on file with an embossed name, expiry date, active status and CVV code WHEN The card is found and shown THEN Its embossed name, expiry month, expiry year and active status are shown; its CVV code and expiry day are not shown (CCRM-C06-AC-12; CCRM-BR-067)

### Requirement 8: CCRM-REQ-F-066 (business rule)

**Business need (CCRM-C06-N-04):** The system shall offer only search and exit on the card details screen, and on exit return the user to the screen that opened it, or to the main menu when there is none.

**As built today:** The system shall accept only Enter and PF3 (PF15 counts as PF3) on the card detail screen, and shall treat any other key as Enter.

#### Acceptance criteria

1. The system shall accept only Enter and PF3 (PF15 counts as PF3) on the card detail screen, and shall treat any other key as Enter. (rules CCRM-BR-068)
2. GIVEN Key pressed: PF15 WHEN the card detail screen processes these inputs THEN Handled as PF3: the user leaves the screen. (CCRM-C06-AC-09; CCRM-BR-068) *Legacy interaction: Enter, PF3, PF15. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: PF7 WHEN the card detail screen processes these inputs THEN Handled as Enter: the entered search is processed. (CCRM-C06-AC-10; CCRM-BR-068) *Legacy interaction: Enter, PF3, PF15. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: CCRM-REQ-F-067 (legacy interaction)

**Business need (CCRM-C06-N-04):** The system shall offer only search and exit on the card details screen, and on exit return the user to the screen that opened it, or to the main menu when there is none.

**As built today:** When the user presses PF3 on the card detail screen, the system shall transfer control to the program and transaction that called it, or to the main menu 'COMEN01C' (transaction 'CM00') when no caller is recorded, passing 'COCRDSLC'/'CCDL' as the caller, user type 'U', state first entry, and screen 'COCRDSL'/'CCRDSLA' as the last map.

#### Acceptance criteria

1. When the user presses PF3 on the card detail screen, the system shall transfer control to the program and transaction that called it, or to the main menu 'COMEN01C' (transaction 'CM00') when no caller is recorded, passing 'COCRDSLC'/'CCDL' as the caller, user type 'U', state first entry, and screen 'COCRDSL'/'CCRDSLA' as the last map. (rules CCRM-BR-069)
2. GIVEN The card details screen was opened from the card list WHEN The user chooses Exit THEN The card list is shown, with card details recorded as the screen the user came from (CCRM-C06-AC-13; CCRM-BR-069)
3. GIVEN The card details screen was opened with no calling screen recorded WHEN The user chooses Exit THEN The main menu is shown (CCRM-C06-AC-14; CCRM-BR-069)

### Requirement 10: CCRM-REQ-N-001 (design note)

**Business need (CCRM-C06-N-05):** The system shall keep the card details screen ready for the user's next search after each response, and stop with 'UNEXPECTED DATA SCENARIO' (code '0001') if it is reached in a state it does not recognise.

**As built today:** The system shall, after each card detail screen it sends, mark the conversation as re-entry and wait for the user's next input under transaction 'CCDL'.

#### Acceptance criteria

1. The system shall, after each card detail screen it sends, mark the conversation as re-entry and wait for the user's next input under transaction 'CCDL'. (rules CCRM-BR-070)
2. GIVEN Screen sent: search screen WHEN the card detail screen processes these inputs THEN The next key the user presses returns to COCRDSLC under 'CCDL' as a re-entry. (CCRM-C06-AC-11; CCRM-BR-070)

### Requirement 11: CCRM-REQ-F-068 (legacy interaction)

**Business need (CCRM-C06-N-05):** The system shall keep the card details screen ready for the user's next search after each response, and stop with 'UNEXPECTED DATA SCENARIO' (code '0001') if it is reached in a state it does not recognise.

**As built today:** If the passed conversation state is neither first entry nor re-entry, then the system shall send the plain text 'UNEXPECTED DATA SCENARIO' (abend code '0001').

#### Acceptance criteria

1. If the passed conversation state is neither first entry nor re-entry, then the system shall send the plain text 'UNEXPECTED DATA SCENARIO' (abend code '0001'). (rules CCRM-BR-071)
2. GIVEN The card details screen receives a request whose state is neither first entry nor re-entry WHEN It processes the request THEN It stops and shows 'UNEXPECTED DATA SCENARIO' with code '0001' (CCRM-C06-AC-15; CCRM-BR-071)
