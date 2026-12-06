# Requirements: Change card details (CCRM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Lets staff edit a fetched card's embossed name, active status and expiry month and year, with checks on what they enter, before the change is offered for confirmation. The account, card number and expiry day stay fixed. It must never pass on a blank or non-alphabetic name or a status other than 'Y' or 'N', and must keep the values originally fetched to detect real changes.

**User story:** As a staff user, I want to edit a fetched card's embossed name, active status and expiry month and year with checks on what I enter, so that only valid changes go forward for confirmation.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C08-N-01**: The system shall show a fetched card's stored embossed name, active status and expiry date with 'Details of selected card shown above', and keep those values (and the CVV) as the originals that changes are compared against. (restates CCRM-REQ-F-089, CCRM-REQ-F-090)
- **CCRM-C08-N-02**: The system shall let the user edit only the embossed name, active status and expiry month and year of a fetched card, never the account, card number or expiry day. (restates CCRM-REQ-F-091)
- **CCRM-C08-N-03**: The system shall treat a card field left blank or entered as '*' as not supplied, show the user's entries back as typed, and always keep the stored expiry day. (restates CCRM-REQ-F-092, CCRM-REQ-F-093)
- **CCRM-C08-N-04**: The system shall tell the user 'No change detected with respect to values fetched.' when the entries match the stored values apart from upper or lower case, and not ask for confirmation. (restates CCRM-REQ-F-094)
- **CCRM-C08-N-05**: The system shall require an embossed name of letters and spaces only, showing 'Card name not provided' or 'Card name can only contain alphabets and spaces', and an active status of 'Y' or 'N', showing 'Card Active Status must be Y or N' unless an earlier message is shown. (restates CCRM-REQ-F-095, CCRM-REQ-F-096, CCRM-REQ-F-097)
- **CCRM-C08-N-06**: The system shall show 'Update card details presented above.' when changes fail their checks, and not check again changes already validated or saved. (restates CCRM-REQ-F-098, CCRM-REQ-F-099)

## Requirements

### Requirement 1: CCRM-REQ-F-089 (design note)

**Business need (CCRM-C08-N-01):** The system shall show a fetched card's stored embossed name, active status and expiry date with 'Details of selected card shown above', and keep those values (and the CVV) as the originals that changes are compared against.

**As built today:** When the card is found, the system shall show 'Details of selected card shown above' and keep the card's embossed name (converted to upper case), expiry year, month and day, active status and CVV code as the original values that later changes are compared against.

#### Acceptance criteria

1. When the card is found, the system shall show 'Details of selected card shown above' and keep the card's embossed name (converted to upper case), expiry year, month and day, active status and CVV code as the original values that later changes are compared against. (rules CCRM-BR-097)
2. GIVEN Card 4111111111111111 is on file with embossed name 'john smith' WHEN The card is found for update THEN 'Details of selected card shown above' is shown and the original values kept are name 'JOHN SMITH' (upper case), the stored expiry year, month and day, active status and CVV code; a later submit is compared against these (CCRM-C08-AC-25; CCRM-BR-097)

### Requirement 2: CCRM-REQ-F-090 (formatting)

**Business need (CCRM-C08-N-01):** The system shall show a fetched card's stored embossed name, active status and expiry date with 'Details of selected card shown above', and keep those values (and the CVV) as the originals that changes are compared against.

**As built today:** When a card has just been fetched for update (update state 'S') and this is not a first entry, the system shall show the card's stored embossed name, active status, expiry day, expiry month and expiry year with the information message 'Details of selected card shown above'.

#### Acceptance criteria

1. When a card has just been fetched for update (update state 'S') and this is not a first entry, the system shall show the card's stored embossed name, active status, expiry day, expiry month and expiry year with the information message 'Details of selected card shown above'. (rules CCRM-BR-098, CCRM-BR-099)
2. GIVEN Stored card: JOHN SMITH, status Y, expiry 2025-03-15; Update state: 'S' WHEN the card update screen processes these inputs THEN The screen shows JOHN SMITH, Y, day 15, month 03, year 2025, with 'Details of selected card shown above'. (CCRM-C08-AC-01; CCRM-BR-098)
3. GIVEN account: 00000000001; card number: 4111111111111111; card on file: yes WHEN the card update screen processes these inputs THEN Card details shown with 'Details of selected card shown above' (CCRM-C08-AC-02; CCRM-BR-099)

### Requirement 3: CCRM-REQ-F-091 (formatting)

**Business need (CCRM-C08-N-02):** The system shall let the user edit only the embossed name, active status and expiry month and year of a fetched card, never the account, card number or expiry day.

**As built today:** When a card's details are shown for editing (state 'S') or the entered changes failed validation (state 'E'), the system shall protect the account and card number and let the user edit the name, status, expiry month and expiry year, and shall never make the expiry day editable.

#### Acceptance criteria

1. When a card's details are shown for editing (state 'S') or the entered changes failed validation (state 'E'), the system shall protect the account and card number and let the user edit the name, status, expiry month and expiry year, and shall never make the expiry day editable. (rules CCRM-BR-100)
2. GIVEN state: details shown WHEN the card update screen processes these inputs THEN Name, status, expiry month and expiry year are editable; account and card number are protected (CCRM-C08-AC-03; CCRM-BR-100)
3. GIVEN expiry month entered: 13 WHEN the card update screen processes these inputs THEN Same fields stay editable so the user can correct the value (CCRM-C08-AC-04; CCRM-BR-100)

### Requirement 4: CCRM-REQ-F-092 (design note)

**Business need (CCRM-C08-N-03):** The system shall treat a card field left blank or entered as '*' as not supplied, show the user's entries back as typed, and always keep the stored expiry day.

**As built today:** When the user enters the card name, active status, expiry month or expiry year as '*' or leaves it blank, the system shall treat that item as not supplied, take any other entry as the new value, and take the expiry day unchanged from the screen.

#### Acceptance criteria

1. When the user enters the card name, active status, expiry month or expiry year as '*' or leaves it blank, the system shall treat that item as not supplied, take any other entry as the new value, and take the expiry day unchanged from the screen. (rules CCRM-BR-101, CCRM-BR-102, CCRM-BR-103, CCRM-BR-104, CCRM-BR-105)
2. GIVEN expiry month entered: '*' WHEN the card update processes these inputs THEN The month counts as not supplied. (CCRM-C08-AC-05; CCRM-BR-101)
3. GIVEN expiry month entered: 07 WHEN the card update processes these inputs THEN The new expiry month is 07. (CCRM-C08-AC-06; CCRM-BR-101)
4. GIVEN card name entered: '*' WHEN the card update processes these inputs THEN The name counts as not supplied. (CCRM-C08-AC-07; CCRM-BR-102)
5. GIVEN active status entered: blank; expiry year entered: 2031 WHEN the card update processes these inputs THEN Status counts as not supplied; the new expiry year is 2031. (CCRM-C08-AC-08; CCRM-BR-103)
6. GIVEN Expiry year: * WHEN the card update program processes these inputs THEN The new expiry year is treated as not supplied. (CCRM-C08-AC-09; CCRM-BR-104)
7. GIVEN Expiry year: 2027 WHEN the card update program processes these inputs THEN 2027 is taken as the new expiry year. (CCRM-C08-AC-10; CCRM-BR-104)
8. GIVEN Card active status: (blank) WHEN the card update program processes these inputs THEN The new status is treated as not supplied. (CCRM-C08-AC-11; CCRM-BR-105)
9. GIVEN Card active status: N WHEN the card update program processes these inputs THEN 'N' is taken as the new card status. (CCRM-C08-AC-12; CCRM-BR-105)

### Requirement 5: CCRM-REQ-F-093 (formatting)

**Business need (CCRM-C08-N-03):** The system shall treat a card field left blank or entered as '*' as not supplied, show the user's entries back as typed, and always keep the stored expiry day.

**As built today:** When the user has entered changes to a fetched card (update state 'E', 'N', 'C', 'L' or 'F') and this is not a first entry, the system shall show the name, active status, expiry month and expiry year as the user entered them, and the expiry day as stored on the card.

#### Acceptance criteria

1. When the user has entered changes to a fetched card (update state 'E', 'N', 'C', 'L' or 'F') and this is not a first entry, the system shall show the name, active status, expiry month and expiry year as the user entered them, and the expiry day as stored on the card. (rules CCRM-BR-106)
2. GIVEN Stored expiry: 2025-03-15; Entered expiry month / year / day: 07 / 2027 / 30; Update state: 'N' (changes validated) WHEN the card update screen processes these inputs THEN The screen shows month 07, year 2027 and day 15 (the stored day, not 30). (CCRM-C08-AC-13; CCRM-BR-106)

### Requirement 6: CCRM-REQ-F-094 (business rule)

**Business need (CCRM-C08-N-04):** The system shall tell the user 'No change detected with respect to values fetched.' when the entries match the stored values apart from upper or lower case, and not ask for confirmation.

**As built today:** When card details have been shown and the entered name, expiry date and active status match the stored values apart from upper or lower case, the system shall show 'No change detected with respect to values fetched.', skip the field checks and not ask for confirmation.

#### Acceptance criteria

1. When card details have been shown and the entered name, expiry date and active status match the stored values apart from upper or lower case, the system shall show 'No change detected with respect to values fetched.', skip the field checks and not ask for confirmation. (rules CCRM-BR-107)
2. GIVEN Stored name: JOHN SMITH; Entered name: john smith; Expiry and status: unchanged (2030-06, Y) WHEN the card update screen processes these inputs THEN 'No change detected with respect to values fetched.' is shown; nothing to confirm (CCRM-C08-AC-14; CCRM-BR-107)
3. GIVEN Stored name: JOHN SMITH; Entered name: JOHN SMYTH WHEN the card update screen processes these inputs THEN Fields are checked and, if valid, confirmation is requested (CCRM-C08-AC-15; CCRM-BR-107)

### Requirement 7: CCRM-REQ-F-095 (business rule)

**Business need (CCRM-C08-N-05):** The system shall require an embossed name of letters and spaces only, showing 'Card name not provided' or 'Card name can only contain alphabets and spaces', and an active status of 'Y' or 'N', showing 'Card Active Status must be Y or N' unless an earlier message is shown.

**As built today:** When card details are shown and the user has changed at least one field (ignoring upper/lower case) without yet confirming, and the embossed name is blank, '*' or all zeros, the system shall raise an input error and show 'Card name not provided'.

#### Acceptance criteria

1. When card details are shown and the user has changed at least one field (ignoring upper/lower case) without yet confirming, and the embossed name is blank, '*' or all zeros, the system shall raise an input error and show 'Card name not provided'. (rules CCRM-BR-108)
2. GIVEN Card name: (blank); Card status: N (changed from Y) WHEN the Card Update screen processes these inputs THEN Input error; message 'Card name not provided'. (CCRM-C08-AC-16; CCRM-BR-108)

### Requirement 8: CCRM-REQ-F-096 (business rule)

**Business need (CCRM-C08-N-05):** The system shall require an embossed name of letters and spaces only, showing 'Card name not provided' or 'Card name can only contain alphabets and spaces', and an active status of 'Y' or 'N', showing 'Card Active Status must be Y or N' unless an earlier message is shown.

**As built today:** When the changed embossed name contains anything other than the letters A-Z or a-z and spaces, the system shall raise an input error and show 'Card name can only contain alphabets and spaces', and otherwise shall accept the name.

#### Acceptance criteria

1. When the changed embossed name contains anything other than the letters A-Z or a-z and spaces, the system shall raise an input error and show 'Card name can only contain alphabets and spaces', and otherwise shall accept the name. (rules CCRM-BR-109)
2. GIVEN Card name: JOHN O'NEIL WHEN the Card Update screen processes these inputs THEN Input error; message 'Card name can only contain alphabets and spaces'. (CCRM-C08-AC-17; CCRM-BR-109)
3. GIVEN Card name: JANE DOE 2 WHEN the Card Update screen processes these inputs THEN Input error; message 'Card name can only contain alphabets and spaces'. (CCRM-C08-AC-18; CCRM-BR-109)
4. GIVEN Card name: John Smith WHEN the Card Update screen processes these inputs THEN Name accepted. (CCRM-C08-AC-19; CCRM-BR-109)

### Requirement 9: CCRM-REQ-F-097 (business rule)

**Business need (CCRM-C08-N-05):** The system shall require an embossed name of letters and spaces only, showing 'Card name not provided' or 'Card name can only contain alphabets and spaces', and an active status of 'Y' or 'N', showing 'Card Active Status must be Y or N' unless an earlier message is shown.

**As built today:** When card details are shown and the user has changed at least one field (ignoring upper/lower case) without yet confirming, and the card active status is blank, '*', '0' or anything other than upper-case 'Y' or 'N', the system shall raise an input error and show 'Card Active Status must be Y or N' unless an earlier message (such as for the name) is already set.

#### Acceptance criteria

1. When card details are shown and the user has changed at least one field (ignoring upper/lower case) without yet confirming, and the card active status is blank, '*', '0' or anything other than upper-case 'Y' or 'N', the system shall raise an input error and show 'Card Active Status must be Y or N' unless an earlier message (such as for the name) is already set. (rules CCRM-BR-110)
2. GIVEN Card status: X; Card name: JOHN SMITH WHEN the Card Update screen processes these inputs THEN Input error; message 'Card Active Status must be Y or N'. (CCRM-C08-AC-20; CCRM-BR-110) *Legacy interaction: Y or N. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Card status: y; Card name: JOHN SMYTH (changed) WHEN the Card Update screen processes these inputs THEN Input error; message 'Card Active Status must be Y or N'. (CCRM-C08-AC-21; CCRM-BR-110) *Legacy interaction: Y or N. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Card status: N WHEN the Card Update screen processes these inputs THEN Status accepted. (CCRM-C08-AC-22; CCRM-BR-110) *Legacy interaction: Y or N. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: CCRM-REQ-F-098 (formatting)

**Business need (CCRM-C08-N-06):** The system shall show 'Update card details presented above.' when changes fail their checks, and not check again changes already validated or saved.

**As built today:** When the entered changes fail validation, the system shall show the message 'Update card details presented above.'

#### Acceptance criteria

1. When the entered changes fail validation, the system shall show the message 'Update card details presented above.' (rules CCRM-BR-111)
2. GIVEN expiry month entered: 13 WHEN the card update processes these inputs THEN The screen shows 'Update card details presented above.' together with the validation error. (CCRM-C08-AC-23; CCRM-BR-111)

### Requirement 11: CCRM-REQ-F-099 (design note)

**Business need (CCRM-C08-N-06):** The system shall show 'Update card details presented above.' when changes fail their checks, and not check again changes already validated or saved.

**As built today:** While changes have already been validated and are awaiting confirmation (state 'N') or have already been saved (state 'C'), the system shall treat name, status, expiry month and year as valid without checking them again.

#### Acceptance criteria

1. While changes have already been validated and are awaiting confirmation (state 'N') or have already been saved (state 'C'), the system shall treat name, status, expiry month and year as valid without checking them again. (rules CCRM-BR-112)
2. GIVEN Update state: 'N' (awaiting F5 confirmation); Key pressed: Enter WHEN the card update screen processes these inputs THEN Fields are not checked again; the screen still waits for confirmation (CCRM-C08-AC-24; CCRM-BR-112)
