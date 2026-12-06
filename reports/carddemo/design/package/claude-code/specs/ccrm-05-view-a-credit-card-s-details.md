# View a credit card's details (CCRM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Lets staff look up one credit card by account number and card number, or open it straight from the card list, and see its details. Both numbers are checked (11 and 16 digits) before any lookup; the card is found by card number. It must never look up a card on invalid input and must say clearly when nothing was entered, nothing was found or the lookup failed.

**User story:** As a staff user, I want to look up a card by account and card number, or open it from the card list, so that I can see that card's details.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C05-N-01**: The system shall show the details of a card chosen on the card list straight away, without asking for the numbers again. (restates CCRM-REQ-F-038)
- **CCRM-C05-N-02**: The system shall, when card details are opened from anywhere else, show empty account and card number fields with the prompt 'Please enter Account and Card Number', without marking any field as missing, and always show any pending error. (restates CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041, CCRM-REQ-F-042)
- **CCRM-C05-N-03**: The system shall check the entered numbers before any lookup, treating blank, '*' or all zeros as not supplied, and reject the search with 'Account number not provided', 'Card number not provided' or, when neither is given, 'No input received'. (restates CCRM-REQ-F-043, CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047)
- **CCRM-C05-N-04**: The system shall accept the account number only as 11 digits and the card number only as 16 digits, otherwise rejecting them with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' or 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' (the account message taking precedence). (restates CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051)
- **CCRM-C05-N-05**: The system shall highlight each missing or failing field, marking a missing one with '*', and put the cursor on the field the user must correct. (restates CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054)
- **CCRM-C05-N-06**: The system shall find the card by its card number (the account entered is not checked against the card) and show it with 'Displaying requested details', or say 'Did not find cards for this search condition' when it does not exist, or report the failure with its codes when the lookup cannot be done. (restates CCRM-REQ-F-055, CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058)

## Requirements

### Requirement 1: CCRM-REQ-F-038 (formatting)

**Business need (CCRM-C05-N-01):** The system shall show the details of a card chosen on the card list straight away, without asking for the numbers again.

**As built today:** When the card detail inquiry is first entered from the card list program (COCRDLIC), the system shall look up the card using the account and card number passed by the list and display its details.

#### Acceptance criteria

1. When the card detail inquiry is first entered from the card list program (COCRDLIC), the system shall look up the card using the account and card number passed by the list and display its details. (rules CCRM-BR-041)
2. GIVEN Came from: card list program 'COCRDLIC', first entry; Row selected with: 'S'; Account number: 00000000001; Card number: 4111111111111111 (on the card file) WHEN the Card Detail Inquiry processes these inputs THEN The card is read and its details (embossed name, expiry month and year, status) are shown with the message ' Displaying requested details' (CCRM-C05-AC-01; CCRM-BR-041)
3. GIVEN Came from: card list program 'COCRDLIC', first entry; Card number: 4222222222222222 (no longer on the card file) WHEN the Card Detail Inquiry processes these inputs THEN No details are shown, and the message is 'Did not find cards for this search condition' (CCRM-C05-AC-02; CCRM-BR-041)
4. GIVEN Came from: main menu option 4 'Credit Card View' (not the card list) WHEN the Card Detail Inquiry processes these inputs THEN Nothing is looked up. The screen is shown empty, waiting for an account and card number (CCRM-C05-AC-03; CCRM-BR-041)

### Requirement 2: CCRM-REQ-F-039 (formatting)

**Business need (CCRM-C05-N-02):** The system shall, when card details are opened from anywhere else, show empty account and card number fields with the prompt 'Please enter Account and Card Number', without marking any field as missing, and always show any pending error.

**As built today:** When the card detail inquiry is started directly or from the menu rather than from the card list, the system shall show the card detail screen with empty, editable account and card number fields, the cursor on the account field, and the prompt 'Please enter Account and Card Number'.

#### Acceptance criteria

1. When the card detail inquiry is started directly or from the menu rather than from the card list, the system shall show the card detail screen with empty, editable account and card number fields, the cursor on the account field, and the prompt 'Please enter Account and Card Number'. (rules CCRM-BR-042)
2. GIVEN Entry: Main menu option 4 'Credit Card View' WHEN the Card Detail Inquiry processes these inputs THEN The card detail screen appears with blank, editable Account and Card fields and the message 'Please enter Account and Card Number'. (CCRM-C05-AC-04; CCRM-BR-042) *Legacy interaction: cursor, enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Entry: Transaction CCDL typed on a clear screen WHEN the Card Detail Inquiry processes these inputs THEN The same empty search screen appears with 'Please enter Account and Card Number'. (CCRM-C05-AC-05; CCRM-BR-042) *Legacy interaction: cursor, enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CCRM-REQ-F-040 (formatting)

**Business need (CCRM-C05-N-02):** The system shall, when card details are opened from anywhere else, show empty account and card number fields with the prompt 'Please enter Account and Card Number', without marking any field as missing, and always show any pending error.

**As built today:** When the card detail screen is first shown, before any submission, the system shall not mark empty fields with '*'.

#### Acceptance criteria

1. When the card detail screen is first shown, before any submission, the system shall not mark empty fields with '*'. (rules CCRM-BR-043)
2. GIVEN Entry: Main menu option 4 WHEN the Card Detail Inquiry processes these inputs THEN Account and card fields are empty, with no '*' markers. (CCRM-C05-AC-06; CCRM-BR-043)

### Requirement 4: CCRM-REQ-F-041 (formatting)

**Business need (CCRM-C05-N-02):** The system shall, when card details are opened from anywhere else, show empty account and card number fields with the prompt 'Please enter Account and Card Number', without marking any field as missing, and always show any pending error.

**As built today:** When no information message has been set, the system shall show 'Please enter Account and Card Number' on the information line of the card detail screen.

#### Acceptance criteria

1. When no information message has been set, the system shall show 'Please enter Account and Card Number' on the information line of the card detail screen. (rules CCRM-BR-044)
2. GIVEN Entry: first entry from the main menu WHEN the card detail screen processes these inputs THEN Information line 'Please enter Account and Card Number'; error line empty. (CCRM-C05-AC-07; CCRM-BR-044) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000001; Card number: 9999999999999999 (no such card) WHEN the card detail screen processes these inputs THEN Information line 'Please enter Account and Card Number'; error line 'Did not find cards for this search condition'. (CCRM-C05-AC-08; CCRM-BR-044) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CCRM-REQ-F-042 (formatting)

**Business need (CCRM-C05-N-02):** The system shall, when card details are opened from anywhere else, show empty account and card number fields with the prompt 'Please enter Account and Card Number', without marking any field as missing, and always show any pending error.

**As built today:** The system shall always show any pending error message on the error line of the card detail screen.

#### Acceptance criteria

1. The system shall always show any pending error message on the error line of the card detail screen. (rules CCRM-BR-044)
2. GIVEN Account number: 00000000001; Card number: 9999999999999999 (no such card) WHEN the card detail screen processes these inputs THEN Information line 'Please enter Account and Card Number'; error line 'Did not find cards for this search condition'. (CCRM-C05-AC-08; CCRM-BR-044) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: CCRM-REQ-F-043 (legacy interaction)

**Business need (CCRM-C05-N-03):** The system shall check the entered numbers before any lookup, treating blank, '*' or all zeros as not supplied, and reject the search with 'Account number not provided', 'Card number not provided' or, when neither is given, 'No input received'.

**As built today:** When the operator submits the Credit Card View screen after it has already been shown, the system shall check the account number and card number entered and, if either check fails, show the screen again with the error message and without looking up the card.

#### Acceptance criteria

1. When the operator submits the Credit Card View screen after it has already been shown, the system shall check the account number and card number entered and, if either check fails, show the screen again with the error message and without looking up the card. (rules CCRM-BR-045)
2. GIVEN The card details search screen has been shown WHEN The user submits account number 'ABC' and card number 4111111111111111 THEN The screen is shown again with the error message and no card is looked up (CCRM-C05-AC-28; CCRM-BR-045)

### Requirement 7: CCRM-REQ-F-044 (business rule)

**Business need (CCRM-C05-N-03):** The system shall check the entered numbers before any lookup, treating blank, '*' or all zeros as not supplied, and reject the search with 'Account number not provided', 'Card number not provided' or, when neither is given, 'No input received'.

**As built today:** When the operator enters '*', leaves blank, or enters all zeros in the account or card field, the system shall treat that value as not supplied and pass any other entry on to the account or card checks.

#### Acceptance criteria

1. When the operator enters '*', leaves blank, or enters all zeros in the account or card field, the system shall treat that value as not supplied and pass any other entry on to the account or card checks. (rules CCRM-BR-046)
2. GIVEN Account: *; Card: 4111111111111111 WHEN the Card Detail Inquiry processes these inputs THEN The account is treated as not supplied. (CCRM-C05-AC-09; CCRM-BR-046)
3. GIVEN Card: 0000000000000000 WHEN the Card Detail Inquiry processes these inputs THEN The card is treated as not supplied. (CCRM-C05-AC-10; CCRM-BR-046)

### Requirement 8: CCRM-REQ-F-045 (business rule)

**Business need (CCRM-C05-N-03):** The system shall check the entered numbers before any lookup, treating blank, '*' or all zeros as not supplied, and reject the search with 'Account number not provided', 'Card number not provided' or, when neither is given, 'No input received'.

**As built today:** If the account number on the card detail search screen is left blank, entered as '*', or is all zeros, then the system shall treat the input as in error, show 'Account number not provided' if no other message is already set, and clear the account to zero.

#### Acceptance criteria

1. If the account number on the card detail search screen is left blank, entered as '*', or is all zeros, then the system shall treat the input as in error, show 'Account number not provided' if no other message is already set, and clear the account to zero. (rules CCRM-BR-047, CCRM-BR-048)
2. GIVEN Account number: (blank); Card number: 4111111111111111 WHEN the card detail screen processes these inputs THEN No card lookup is made; the screen is shown again with 'Account number not provided'. (CCRM-C05-AC-11; CCRM-BR-047) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000000; Card number: 4111111111111111 WHEN the card detail screen processes these inputs THEN Input is in error with 'Account number not provided'. (CCRM-C05-AC-12; CCRM-BR-047) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account: (blank); Card: 4111111111111111 WHEN the Card Detail Inquiry processes these inputs THEN 'Account number not provided' (CCRM-C05-AC-13; CCRM-BR-048)

### Requirement 9: CCRM-REQ-F-046 (business rule)

**Business need (CCRM-C05-N-03):** The system shall check the entered numbers before any lookup, treating blank, '*' or all zeros as not supplied, and reject the search with 'Account number not provided', 'Card number not provided' or, when neither is given, 'No input received'.

**As built today:** If only the card number on the card detail search screen is left blank, entered as '*', or is all zeros, then the system shall treat the input as in error, show 'Card number not provided' if no other message is already set, and clear the card number to zero.

#### Acceptance criteria

1. If only the card number on the card detail search screen is left blank, entered as '*', or is all zeros, then the system shall treat the input as in error, show 'Card number not provided' if no other message is already set, and clear the card number to zero. (rules CCRM-BR-049, CCRM-BR-048)
2. GIVEN Account: 00000000001; Card: * WHEN the Card Detail Inquiry processes these inputs THEN 'Card number not provided' (CCRM-C05-AC-14; CCRM-BR-048)
3. GIVEN Account number: 00000000001; Card number: (blank) WHEN the card detail screen processes these inputs THEN No lookup; message 'Card number not provided'. (CCRM-C05-AC-16; CCRM-BR-049) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account number: (blank); Card number: (blank) WHEN the card detail screen processes these inputs THEN The account message is set first, so 'Card number not provided' is not shown (the final message is 'No input received'). (CCRM-C05-AC-17; CCRM-BR-049) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: CCRM-REQ-F-047 (business rule)

**Business need (CCRM-C05-N-03):** The system shall check the entered numbers before any lookup, treating blank, '*' or all zeros as not supplied, and reject the search with 'Account number not provided', 'Card number not provided' or, when neither is given, 'No input received'.

**As built today:** If neither the account nor the card number is supplied, then the system shall reject the search and show 'No input received'.

#### Acceptance criteria

1. If neither the account nor the card number is supplied, then the system shall reject the search and show 'No input received'. (rules CCRM-BR-048)
2. GIVEN Account: (blank); Card: (blank) WHEN the Card Detail Inquiry processes these inputs THEN 'No input received' (CCRM-C05-AC-15; CCRM-BR-048)

### Requirement 11: CCRM-REQ-F-048 (business rule)

**Business need (CCRM-C05-N-04):** The system shall accept the account number only as 11 digits and the card number only as 16 digits, otherwise rejecting them with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' or 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' (the account message taking precedence).

**As built today:** If an account number is entered that is not entirely digits (including one shorter than 11 digits), then the system shall reject it, clear and highlight the account field in red with the cursor on it, and show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.

#### Acceptance criteria

1. If an account number is entered that is not entirely digits (including one shorter than 11 digits), then the system shall reject it, clear and highlight the account field in red with the cursor on it, and show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. (rules CCRM-BR-050)
2. GIVEN Account: 1234A678901; Card: 4111111111111111 WHEN the Card Detail Inquiry processes these inputs THEN The screen is redisplayed with the account field empty in red and 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. (CCRM-C05-AC-18; CCRM-BR-050) *Legacy interaction: clear, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: CCRM-REQ-F-049 (business rule)

**Business need (CCRM-C05-N-04):** The system shall accept the account number only as 11 digits and the card number only as 16 digits, otherwise rejecting them with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' or 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' (the account message taking precedence).

**As built today:** When the account number entered is all digits and not zero, the system shall accept it as the account searched for.

#### Acceptance criteria

1. When the account number entered is all digits and not zero, the system shall accept it as the account searched for. (rules CCRM-BR-051)
2. GIVEN Account: 00000000001 WHEN the Card Detail Inquiry processes these inputs THEN The account is accepted and kept on the screen. (CCRM-C05-AC-19; CCRM-BR-051)

### Requirement 13: CCRM-REQ-F-050 (business rule)

**Business need (CCRM-C05-N-04):** The system shall accept the account number only as 11 digits and the card number only as 16 digits, otherwise rejecting them with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' or 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' (the account message taking precedence).

**As built today:** If a card number is entered that is not entirely digits (including one shorter than 16 digits), then the system shall reject it, clear and highlight the card field in red, and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an account error message is already shown.

#### Acceptance criteria

1. If a card number is entered that is not entirely digits (including one shorter than 16 digits), then the system shall reject it, clear and highlight the card field in red, and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an account error message is already shown. (rules CCRM-BR-052)
2. GIVEN Account: 00000000001; Card: 41111111ABCD1111 WHEN the Card Detail Inquiry processes these inputs THEN The screen is redisplayed with the card field empty in red and 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. (CCRM-C05-AC-20; CCRM-BR-052) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account: 12AB; Card: 41111111ABCD1111 WHEN the Card Detail Inquiry processes these inputs THEN Only the account message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' is shown; the card field is still cleared and red. (CCRM-C05-AC-21; CCRM-BR-052) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 14: CCRM-REQ-F-051 (business rule)

**Business need (CCRM-C05-N-04):** The system shall accept the account number only as 11 digits and the card number only as 16 digits, otherwise rejecting them with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' or 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' (the account message taking precedence).

**As built today:** When the card number entered is all digits, the system shall accept it as the card to look up.

#### Acceptance criteria

1. When the card number entered is all digits, the system shall accept it as the card to look up. (rules CCRM-BR-053)
2. GIVEN Account: 00000000001; Card: 4111111111111111 WHEN the Card Detail Inquiry processes these inputs THEN The card number is accepted and used to look up the card. (CCRM-C05-AC-22; CCRM-BR-053)

### Requirement 15: CCRM-REQ-F-052 (formatting)

**Business need (CCRM-C05-N-05):** The system shall highlight each missing or failing field, marking a missing one with '*', and put the cursor on the field the user must correct.

**As built today:** When the operator submits the screen with a valid account and no card number, the system shall redisplay the card field as '*' in red and place the cursor on the card field.

#### Acceptance criteria

1. When the operator submits the screen with a valid account and no card number, the system shall redisplay the card field as '*' in red and place the cursor on the card field. (rules CCRM-BR-054)
2. GIVEN Account: 00000000001; Card: (blank) WHEN the Card Detail Inquiry processes these inputs THEN Card field shows '*' in red, cursor on the card field, message 'Card number not provided'. (CCRM-C05-AC-23; CCRM-BR-054) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 16: CCRM-REQ-F-053 (formatting)

**Business need (CCRM-C05-N-05):** The system shall highlight each missing or failing field, marking a missing one with '*', and put the cursor on the field the user must correct.

**As built today:** When the operator submits the screen with no account number, the system shall redisplay the account field as '*' in red with the cursor on it.

#### Acceptance criteria

1. When the operator submits the screen with no account number, the system shall redisplay the account field as '*' in red with the cursor on it. (rules CCRM-BR-055)
2. GIVEN Account: (blank); Card: 4111111111111111 WHEN the Card Detail Inquiry processes these inputs THEN Account field shows '*' in red with the cursor on it. (CCRM-C05-AC-24; CCRM-BR-055) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 17: CCRM-REQ-F-054 (formatting)

**Business need (CCRM-C05-N-05):** The system shall highlight each missing or failing field, marking a missing one with '*', and put the cursor on the field the user must correct.

**As built today:** When the account is invalid or the card is not found, the system shall place the cursor on the account field and show the failing field or fields in red.

#### Acceptance criteria

1. When the account is invalid or the card is not found, the system shall place the cursor on the account field and show the failing field or fields in red. (rules CCRM-BR-055)
2. GIVEN Account: 00000000001; Card: 9999999999999999; Card on file: no WHEN the Card Detail Inquiry processes these inputs THEN Both fields red, cursor on the account field. (CCRM-C05-AC-25; CCRM-BR-055) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 18: CCRM-REQ-F-055 (legacy interaction)

**Business need (CCRM-C05-N-06):** The system shall find the card by its card number (the account entered is not checked against the card) and show it with 'Displaying requested details', or say 'Did not find cards for this search condition' when it does not exist, or report the failure with its codes when the lookup cannot be done.

**As built today:** When the account number and card number entered both pass their checks, the system shall look up the card and show its details on the screen again.

#### Acceptance criteria

1. When the account number and card number entered both pass their checks, the system shall look up the card and show its details on the screen again. (rules CCRM-BR-056)
2. GIVEN The card details search screen has been shown and card 4111111111111111 is on file WHEN The user submits account number 00000000011 and card number 4111111111111111 THEN The card is looked up by card number 4111111111111111 and its details are shown on the screen (CCRM-C05-AC-29; CCRM-BR-056)

### Requirement 19: CCRM-REQ-F-056 (business rule)

**Business need (CCRM-C05-N-06):** The system shall find the card by its card number (the account entered is not checked against the card) and show it with 'Displaying requested details', or say 'Did not find cards for this search condition' when it does not exist, or report the failure with its codes when the lookup cannot be done.

**As built today:** When a card lookup runs, the system shall read the card file (CARDDAT) by card number only, without checking that the card belongs to the account entered, and on success show the card with the message 'Displaying requested details'.

#### Acceptance criteria

1. When a card lookup runs, the system shall read the card file (CARDDAT) by card number only, without checking that the card belongs to the account entered, and on success show the card with the message 'Displaying requested details'. (rules CCRM-BR-057, CCRM-BR-056)
2. GIVEN Account number: 00000000001; Card number: 4111111111111111 (belongs to account 00000000099) WHEN the card detail screen processes these inputs THEN The card is displayed with 'Displaying requested details'; no mismatch error. (CCRM-C05-AC-26; CCRM-BR-057)

### Requirement 20: CCRM-REQ-F-057 (business rule)

**Business need (CCRM-C05-N-06):** The system shall find the card by its card number (the account entered is not checked against the card) and show it with 'Displaying requested details', or say 'Did not find cards for this search condition' when it does not exist, or report the failure with its codes when the lookup cannot be done.

**As built today:** If no card exists for the card number entered, then the system shall treat the input as in error, show the screen again with both search fields in red, and give the message 'Did not find cards for this search condition'.

#### Acceptance criteria

1. If no card exists for the card number entered, then the system shall treat the input as in error, show the screen again with both search fields in red, and give the message 'Did not find cards for this search condition'. (rules CCRM-BR-058, CCRM-BR-059)
2. GIVEN Account number: 00000000001; Card number: 9999999999999999 (no such card) WHEN the card detail screen processes these inputs THEN Both fields red; message 'Did not find cards for this search condition'. (CCRM-C05-AC-27; CCRM-BR-059)

### Requirement 21: CCRM-REQ-F-058 (error handling)

**Business need (CCRM-C05-N-06):** The system shall find the card by its card number (the account entered is not checked against the card) and show it with 'Displaying requested details', or say 'Did not find cards for this search condition' when it does not exist, or report the failure with its codes when the lookup cannot be done.

**As built today:** If reading the card file fails for any reason other than the card not being found, then the system shall treat the input as in error, show the account field in red, and give the message 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <reason>'.

#### Acceptance criteria

1. If reading the card file fails for any reason other than the card not being found, then the system shall treat the input as in error, show the account field in red, and give the message 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <reason>'. (rules CCRM-BR-060)
2. GIVEN Valid account and card numbers are entered and reading the card fails for a reason other than the card not being found WHEN The lookup runs THEN The account field is shown in red and the message 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <reason>' is shown with the response codes filled in (CCRM-C05-AC-30; CCRM-BR-060)

## Screens and components

### Card details (S-CARD-VIEW)

Show one card's details; look up another card by account and card number.

Prototype: `ui-reference/index.html#/S-CARD-VIEW`. Replaces the legacy screens CCRDSLA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Card details | page |  |  |  | CCRM-REQ-F-038, CCRM-REQ-F-041 |
| Find a card | form |  |  |  | CCRM-REQ-F-043, CCRM-REQ-F-044 |
| Account number | text | 11 digits | Required: 'Account number not provided' ('No input received' when neither field is filled). Digits only: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field in error is outlined and focused. |  | CCRM-REQ-F-045, CCRM-REQ-F-047, CCRM-REQ-F-048 |
| Card number | text | 16 digits | Required: 'Card number not provided'. Digits only: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. |  | CCRM-REQ-F-046, CCRM-REQ-F-050 |
| Find card | button |  |  |  | CCRM-REQ-F-055 |
| No card found | message |  | 'Did not find cards for this search condition' — check both numbers and search again. |  | CCRM-REQ-F-057 |
| Page message | message | Information and errors; a field error names the field to fix |  |  | CCRM-REQ-F-042 |

Also in its journeys, with nothing of this capability: Cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-045 Process operator search on re-entry: session plumbing.
- CCRM-BR-056 Process operator search on re-entry: session plumbing.
- CCRM-BR-058 Process operator search on re-entry: session plumbing.

## Data models

#### CSMSG02Y

File record of COCRDSLC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT02Y

File record of COCRDSLC. Source: `app/cpy/CVACT02Y.cpy`.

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

- COCOM01Y (working storage of COCRDSLC): see data-contracts.md.
- COTTL01Y (working storage of COCRDSLC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDSLC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDSLC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDSLC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDSLC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDSLC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDSLC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-041 | Show card selected from card list | formatting | WHEN the inquiry is first entered from the card list program (`'COCRDLIC'`), THE Card Detail Inquiry SHALL look up the card using the account and card number passed by the list and display its details | medium | app/cbl/COCRDSLC.cbl:339-340,342-348, app/cbl/COCRDSLC.cbl:339-348 |
| CCRM-BR-042 | Prompt for search criteria on first entry | formatting | WHEN the card detail inquiry is started directly or from the menu rather than from the card list, THE Card Detail Inquiry SHALL show the card detail screen with empty, editable account and card number fields, the cursor on the account field, and the prompt 'Please enter Account and Card Number'. | medium | app/cbl/COCRDSLC.cbl:268-272, app/cbl/COCRDSLC.cbl:349-356, app/cbl/COCRDSLC.cbl:457-496, app/cbl/COCRDSLC.cbl:505-523 |
| CCRM-BR-043 | Field error highlighting and cursor placement | formatting | WHEN the screen is first shown, before any submission, THE Card Detail Inquiry SHALL NOT mark empty fields with '*'. | medium | app/cbl/COCRDSLC.cbl:514-551, app/cbl/COCRDSLC.cbl:755-758, app/cbl/COCRDSLC.cbl:563-567 |
| CCRM-BR-044 | Set informational and error messages | formatting | WHEN no information message has been set, THE card detail screen SHALL show 'Please enter Account and Card Number' on the information line, and SHALL always show any pending error message on the error line. | medium | app/cbl/COCRDSLC.cbl:489-497, app/cbl/COCRDSLC.cbl:126-132 |
| CCRM-BR-045 | Process operator search on re-entry | legacy interaction | WHEN the operator submits the Credit Card View screen after it has already been shown, THE Card Detail Inquiry SHALL check the account number and card number entered and, if either check fails, show the screen again with the error message and without looking up the card. | medium | app/cbl/COCRDSLC.cbl:357-371, app/cbl/COCRDSLC.cbl:582-591, app/cbl/COCRDSLC.cbl:608-720, app/cbl/COCRDSLC.cbl:726-773 |
| CCRM-BR-046 | Treat asterisk or blank criteria as absent | business rule | WHEN the operator enters '*', leaves blank, or enters all zeros in the account or card field, THE Card Detail Inquiry SHALL treat that value as not supplied; any other entry is passed on to the account or card checks. | medium | app/cbl/COCRDSLC.cbl:614-627, app/cbl/COCRDSLC.cbl:637-640, app/cbl/COCRDSLC.cbl:650-660, app/cbl/COCRDSLC.cbl:690-701 |
| CCRM-BR-047 | Reject missing account number | business rule | WHEN the account number on the Card Detail search screen is left blank, entered as '*', or is all zeros, THE card detail screen SHALL treat the input as in error, show 'Account number not provided' if no other message is already set, and clear the account to zero. | high | app/cbl/COCRDSLC.cbl:614-640, app/cbl/COCRDSLC.cbl:647-661, app/cbl/COCRDSLC.cbl:691-702, app/cbl/COCRDSLC.cbl:136-143 |
| CCRM-BR-048 | Treat asterisk or blank criteria as absent | business rule | WHEN the account is not supplied, THE Card Detail Inquiry SHALL reject the search and show 'Account number not provided'; WHEN only the card is not supplied, it SHALL show 'Card number not provided'; WHEN neither is supplied, it SHALL show 'No input received'. | medium | app/cbl/COCRDSLC.cbl:614-627, app/cbl/COCRDSLC.cbl:637-640, app/cbl/COCRDSLC.cbl:650-660, app/cbl/COCRDSLC.cbl:690-701 |
| CCRM-BR-049 | Reject missing card number | business rule | WHEN the card number on the Card Detail search screen is left blank, entered as '*', or is all zeros, THE card detail screen SHALL treat the input as in error, show 'Card number not provided' if no other message is already set, and clear the card number to zero. | medium | app/cbl/COCRDSLC.cbl:622-627, app/cbl/COCRDSLC.cbl:685-702, app/cbl/COCRDSLC.cbl:140-141 |
| CCRM-BR-050 | Validate account number is numeric | business rule | WHEN an account number is entered that is not entirely digits (including one shorter than 11 digits), THE Card Detail Inquiry SHALL reject it, clear and highlight the account field in red with the cursor on it, and show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. | medium | app/cbl/COCRDSLC.cbl:647-679, app/cbl/COCRDSLC.cbl:462-466, app/cbl/COCRDSLC.cbl:515-518, app/cbl/COCRDSLC.cbl:533-535 |
| CCRM-BR-051 | Validate account number is numeric | business rule | WHEN the account number entered is all digits and not zero, THE Card Detail Inquiry SHALL accept it as the account searched for. | medium | app/cbl/COCRDSLC.cbl:647-679, app/cbl/COCRDSLC.cbl:462-466, app/cbl/COCRDSLC.cbl:515-518, app/cbl/COCRDSLC.cbl:533-535 |
| CCRM-BR-052 | Validate card number is numeric | business rule | WHEN a card number is entered that is not entirely digits (including one shorter than 16 digits), THE Card Detail Inquiry SHALL reject it, clear and highlight the card field in red, and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless an account error message is already shown. | medium | app/cbl/COCRDSLC.cbl:685-719, app/cbl/COCRDSLC.cbl:468-472, app/cbl/COCRDSLC.cbl:537-539, app/cbl/COCRDSLC.cbl:630-634 |
| CCRM-BR-053 | Validate card number is numeric | business rule | WHEN the card number entered is all digits, THE Card Detail Inquiry SHALL accept it as the card to look up. | medium | app/cbl/COCRDSLC.cbl:685-719, app/cbl/COCRDSLC.cbl:468-472, app/cbl/COCRDSLC.cbl:537-539, app/cbl/COCRDSLC.cbl:630-634 |
| CCRM-BR-054 | Field error highlighting and cursor placement | formatting | WHEN the operator submits the screen with a valid account and no card number, THE Card Detail Inquiry SHALL redisplay the card field as '*' in red and place the cursor on the card field. | medium | app/cbl/COCRDSLC.cbl:514-551, app/cbl/COCRDSLC.cbl:755-758, app/cbl/COCRDSLC.cbl:563-567 |
| CCRM-BR-055 | Field error highlighting and cursor placement | formatting | WHEN the operator submits the screen with no account number, THE Card Detail Inquiry SHALL redisplay the account field as '*' in red with the cursor on it; WHEN the account is invalid or the card is not found, the cursor SHALL go to the account field and the failing field(s) SHALL be shown in red. | medium | app/cbl/COCRDSLC.cbl:514-551, app/cbl/COCRDSLC.cbl:755-758, app/cbl/COCRDSLC.cbl:563-567 |
| CCRM-BR-056 | Process operator search on re-entry | legacy interaction | WHEN the account number and card number entered both pass their checks, THE Card Detail Inquiry SHALL look up the card by card number only and show its details on the screen again. | medium | app/cbl/COCRDSLC.cbl:357-371, app/cbl/COCRDSLC.cbl:582-591, app/cbl/COCRDSLC.cbl:608-720, app/cbl/COCRDSLC.cbl:726-773 |
| CCRM-BR-057 | Look up card by card number | business rule | WHEN a card lookup runs, THE card detail screen SHALL read the card file (CARDDAT) by card number only, without checking that the card belongs to the account entered, and on success show the card with the message 'Displaying requested details'. | high | app/cbl/COCRDSLC.cbl:736-773, app/cbl/COCRDSLC.cbl:97-121, app/cbl/COCRDSLC.cbl:126-130, app/cbl/COCRDSLC.cbl:151-154 |
| CCRM-BR-058 | Process operator search on re-entry | legacy interaction | WHEN the card number entered is not on the card file, THE Card Detail Inquiry SHALL show the screen again with the message 'Did not find cards for this search condition'. | medium | app/cbl/COCRDSLC.cbl:357-371, app/cbl/COCRDSLC.cbl:582-591, app/cbl/COCRDSLC.cbl:608-720, app/cbl/COCRDSLC.cbl:726-773 |
| CCRM-BR-059 | Look up card by card number | business rule | WHEN no card exists for the card number, THE card detail screen SHALL treat the input as in error, show both search fields in red, and give the message 'Did not find cards for this search condition'. | high | app/cbl/COCRDSLC.cbl:736-773, app/cbl/COCRDSLC.cbl:97-121, app/cbl/COCRDSLC.cbl:126-130, app/cbl/COCRDSLC.cbl:151-154 |
| CCRM-BR-060 | Card detail is looked up by card number only; the entered account is not cross-checked | error handling | WHEN reading the card file fails for any other reason, THE card detail screen SHALL treat the input as in error, show the account field in red, and give the message 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <reason>'. | high | app/cbl/COCRDSLC.cbl:736-773, app/cbl/COCRDSLC.cbl:97-121, app/cbl/COCRDSLC.cbl:126-130, app/cbl/COCRDSLC.cbl:151-154 |

### Worked examples

- CCRM-BR-041: Came from = card list program 'COCRDLIC', first entry; Row selected with = 'S'; Account number = 00000000001; Card number = 4111111111111111 (on the card file) → The card is read and its details (embossed name, expiry month and year, status) are shown with the message ' Displaying requested details'
- CCRM-BR-041: Came from = card list program 'COCRDLIC', first entry; Card number = 4222222222222222 (no longer on the card file) → No details are shown, and the message is 'Did not find cards for this search condition'
- CCRM-BR-041: Came from = main menu option 4 'Credit Card View' (not the card list) → Nothing is looked up. The screen is shown empty, waiting for an account and card number
- CCRM-BR-042: Entry = Main menu option 4 'Credit Card View' → The card detail screen appears with blank, editable Account and Card fields and the message 'Please enter Account and Card Number'.
- CCRM-BR-042: Entry = Transaction CCDL typed on a clear screen → The same empty search screen appears with 'Please enter Account and Card Number'.
- CCRM-BR-043: Entry = Main menu option 4 → Account and card fields are empty, with no '*' markers.
- CCRM-BR-044: Entry = first entry from the main menu → Information line 'Please enter Account and Card Number'; error line empty.
- CCRM-BR-044: Account number = 00000000001; Card number = 9999999999999999 (no such card) → Information line 'Please enter Account and Card Number'; error line 'Did not find cards for this search condition'.
- CCRM-BR-045: Account number = (blank); Card number = 4111111111111111 → The screen is shown again with 'Account number not provided' and no card is looked up.
- CCRM-BR-045: Account number = ABC12345678; Card number = 4111111111111111 → The screen is shown again with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.
- CCRM-BR-045: Account number = (blank); Card number = (blank) → The screen is shown again with 'No input received'.
- CCRM-BR-046: Account = *; Card = 4111111111111111 → The account is treated as not supplied.
- CCRM-BR-046: Card = 0000000000000000 → The card is treated as not supplied.
- CCRM-BR-047: Account number = (blank); Card number = 4111111111111111 → No card lookup is made; the screen is shown again with 'Account number not provided'.
- CCRM-BR-047: Account number = 00000000000; Card number = 4111111111111111 → Input is in error with 'Account number not provided'.
- CCRM-BR-048: Account = (blank); Card = 4111111111111111 → 'Account number not provided'
- CCRM-BR-048: Account = 00000000001; Card = * → 'Card number not provided'
- CCRM-BR-048: Account = (blank); Card = (blank) → 'No input received'
- CCRM-BR-049: Account number = 00000000001; Card number = (blank) → No lookup; message 'Card number not provided'.
- CCRM-BR-049: Account number = (blank); Card number = (blank) → The account message is set first, so 'Card number not provided' is not shown (the final message is 'No input received').
- CCRM-BR-050: Account = 1234A678901; Card = 4111111111111111 → The screen is redisplayed with the account field empty in red and 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.
- CCRM-BR-051: Account = 00000000001 → The account is accepted and kept on the screen.
- CCRM-BR-052: Account = 00000000001; Card = 41111111ABCD1111 → The screen is redisplayed with the card field empty in red and 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'.
- CCRM-BR-052: Account = 12AB; Card = 41111111ABCD1111 → Only the account message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' is shown; the card field is still cleared and red.
- CCRM-BR-053: Account = 00000000001; Card = 4111111111111111 → The card number is accepted and used to look up the card.
- CCRM-BR-054: Account = 00000000001; Card = (blank) → Card field shows '*' in red, cursor on the card field, message 'Card number not provided'.
- CCRM-BR-055: Account = (blank); Card = 4111111111111111 → Account field shows '*' in red with the cursor on it.
- CCRM-BR-055: Account = 00000000001; Card = 9999999999999999; Card on file = no → Both fields red, cursor on the account field.
- CCRM-BR-056: Account number = 00000000001; Card number = 4111111111111111 (on file) → The details of card 4111111111111111 are shown.
- CCRM-BR-057: Account number = 00000000001; Card number = 4111111111111111 (belongs to account 00000000099) → The card is displayed with 'Displaying requested details'; no mismatch error.
- CCRM-BR-058: Account number = 00000000001; Card number = 9999999999999999 (not on file) → The screen is shown again with 'Did not find cards for this search condition'.
- CCRM-BR-059: Account number = 00000000001; Card number = 9999999999999999 (no such card) → Both fields red; message 'Did not find cards for this search condition'.

## Decision tables

#### Card detail search outcome

| Account entered | Card number entered | Card file read | Screen result | Rule |
|---|---|---|---|---|
| not supplied (blank, '*' or all zeros) | not supplied (blank, '*' or all zeros) | not done | Search rejected with 'No input received' | CCRM-BR-048 |
| not supplied (blank, '*' or all zeros) | supplied | not done | 'Account number not provided'; account shown as '*' in red with cursor; account cleared to zero | CCRM-BR-047 |
| all digits and not zero | not supplied (blank, '*' or all zeros) | not done | 'Card number not provided'; card shown as '*' in red with cursor on card field | CCRM-BR-054 |
| not entirely digits (including fewer than 11) | any | not done | Account cleared and in red with cursor; 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' | CCRM-BR-050 |
| all digits and not zero | not entirely digits (including fewer than 16) | not done | Card cleared and in red; 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' | CCRM-BR-052 |
| all digits and not zero | all digits | card found | Card shown with 'Displaying requested details' (account not cross-checked) | CCRM-BR-057 |
| all digits and not zero | all digits | card not found | Both fields in red, cursor on account; 'Did not find cards for this search condition' | CCRM-BR-059 |
| all digits and not zero | all digits | read failed for another reason | Account field in red; 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <reason>' | CCRM-BR-060 |
| not supplied (blank, '*' or all zeros) | not entirely digits (including fewer than 16) | not done | **Gap:** The rules do not settle which message wins: 'Account number not provided' (shown only if no other message is set) or the card number format message (shown unless an account error message is already shown). | |


## Design notes

None.

## Open questions

- SME-109: The card detail lookup uses only the card number, so a card is shown even when the entered account number does not match it. Should the lookup also check that the card belongs to the entered account? (Card management business owner) On CCRM-BR-041, CCRM-BR-049, CCRM-BR-044, CCRM-BR-042, CCRM-BR-053, CCRM-BR-051, CCRM-BR-048, CCRM-BR-058, CCRM-BR-059, CCRM-BR-047.
- SME-110: The messages say the account number must be 11 digits and the card number 16 digits, but the checks only test that they are numeric. Should the new system require exactly 11 and 16 digits? (Card management business owner) On CCRM-BR-041, CCRM-BR-049, CCRM-BR-044, CCRM-BR-042, CCRM-BR-053, CCRM-BR-051, CCRM-BR-048, CCRM-BR-058, CCRM-BR-059, CCRM-BR-047.
- DEF-015: Is this intended? The entered account number is validated but never used in the lookup, so a card that belongs to a different account is shown beside the entered account with no warning. (Subject-matter expert) On CCRM-BR-059, CCRM-BR-060.
- DEF-126: Is this intended? Because the prompt is always filled in before the screen attributes are set, the branch that dims the information line when it is empty can never apply. (Subject-matter expert) On CCRM-BR-044.
- DEF-129: Confirm this is deliberate: Both account and card are mandatory: '*' or blank is rejected as 'not provided', although the numeric-check messages say 'IF SUPPLIED', as if the fields were optional filters. (Subject-matter expert) On CCRM-BR-048.
- DEF-131: Is this intended? The card is read by card number alone (the account-key line is commented out), so a valid card number shows that card's details even when the account number entered does not match its account. (Subject-matter expert) On CCRM-BR-058.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (30 in all).
