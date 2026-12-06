# Requirements: Validate card changes (CCRM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Checks staff changes to a card's embossed name, active status and expiry month and year before they can be saved, and asks for confirmation once they pass. It must never accept a month outside 1 to 12, a year outside 1950 to 2099, or any change to the expiry day.

**User story:** As a staff member, I want my changes to a card's embossed name, active status and expiry date checked before saving, so that only valid card information can be saved.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C11-N-01**: The system shall tell the user 'No change detected with respect to values fetched.' when the submitted values match those fetched apart from upper or lower case, and change nothing. (restates CCRM-REQ-F-111)
- **CCRM-C11-N-02**: The system shall check changed name, active status, expiry month and expiry year, show the first failure only in that order, and keep the details on screen for correction. (restates CCRM-REQ-F-112, CCRM-REQ-F-115)
- **CCRM-C11-N-03**: The system shall accept an expiry month only from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12', and an expiry year only from 1950 to 2099, otherwise showing 'Invalid card expiry year'. (restates CCRM-REQ-F-113, CCRM-REQ-F-114)
- **CCRM-C11-N-04**: The system shall, when all changes pass, ask the user to confirm with 'Changes validated.Press F5 to save'. (restates CCRM-REQ-F-116)
- **CCRM-C11-N-05**: The system shall not let the user change a card's expiry day. (restates CCRM-REQ-F-117)

## Requirements

### Requirement 1: CCRM-REQ-F-111 (business rule)

**Business need (CCRM-C11-N-01):** The system shall tell the user 'No change detected with respect to values fetched.' when the submitted values match those fetched apart from upper or lower case, and change nothing.

**As built today:** When details are shown and the user submits values that are the same as those fetched (ignoring upper/lower case), the system shall make no change, keep showing the details and give the message 'No change detected with respect to values fetched.'

#### Acceptance criteria

1. When details are shown and the user submits values that are the same as those fetched (ignoring upper/lower case), the system shall make no change, keep showing the details and give the message 'No change detected with respect to values fetched.' (rules CCRM-BR-123)
2. GIVEN Fetched name: JOHN SMITH; Entered name: john smith; Other fields: unchanged WHEN the card update screen processes these inputs THEN 'No change detected with respect to values fetched.' and nothing is saved (CCRM-C11-AC-01; CCRM-BR-123)

### Requirement 2: CCRM-REQ-F-112 (business rule)

**Business need (CCRM-C11-N-02):** The system shall check changed name, active status, expiry month and expiry year, show the first failure only in that order, and keep the details on screen for correction.

**As built today:** When the user has changed the card details, the system shall check the name, active status, expiry month and expiry year, and if any check fails mark the changes as not OK (state 'E') and show the details again with the failing check's message.

#### Acceptance criteria

1. When the user has changed the card details, the system shall check the name, active status, expiry month and expiry year, and if any check fails mark the changes as not OK (state 'E') and show the details again with the failing check's message. (rules CCRM-BR-124)
2. GIVEN Active status entered: X WHEN the card update screen processes these inputs THEN 'Card Active Status must be Y or N' and state 'E' (CCRM-C11-AC-02; CCRM-BR-124)
3. GIVEN Expiry month entered: 13 WHEN the card update screen processes these inputs THEN 'Card expiry month must be between 1 and 12' and state 'E' (CCRM-C11-AC-03; CCRM-BR-124)

### Requirement 3: CCRM-REQ-F-113 (business rule)

**Business need (CCRM-C11-N-03):** The system shall accept an expiry month only from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12', and an expiry year only from 1950 to 2099, otherwise showing 'Invalid card expiry year'.

**As built today:** If the user saves card changes and the expiry month is blank, '*', '00', or not a number from 1 to 12, then the system shall reject the change with 'Card expiry month must be between 1 and 12'.

#### Acceptance criteria

1. If the user saves card changes and the expiry month is blank, '*', '00', or not a number from 1 to 12, then the system shall reject the change with 'Card expiry month must be between 1 and 12'. (rules CCRM-BR-125, CCRM-BR-126)
2. GIVEN Expiry month: (blank); Expiry year: 2030 WHEN the card update screen processes these inputs THEN Change rejected with 'Card expiry month must be between 1 and 12' (CCRM-C11-AC-04; CCRM-BR-125)
3. GIVEN Expiry month: 00 WHEN the card update screen processes these inputs THEN Change rejected with 'Card expiry month must be between 1 and 12' (CCRM-C11-AC-05; CCRM-BR-125)
4. GIVEN Expiry month: 13; Expiry year: 2030 WHEN the card update screen processes these inputs THEN Change rejected with 'Card expiry month must be between 1 and 12' (CCRM-C11-AC-06; CCRM-BR-126)
5. GIVEN Expiry month: 06; Expiry year: 2030 WHEN the card update screen processes these inputs THEN Month accepted (CCRM-C11-AC-07; CCRM-BR-126)

### Requirement 4: CCRM-REQ-F-114 (business rule)

**Business need (CCRM-C11-N-03):** The system shall accept an expiry month only from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12', and an expiry year only from 1950 to 2099, otherwise showing 'Invalid card expiry year'.

**As built today:** If the user saves card changes and the expiry year is blank, '*', '0000', or not a number from 1950 to 2099, then the system shall reject the change with 'Invalid card expiry year'.

#### Acceptance criteria

1. If the user saves card changes and the expiry year is blank, '*', '0000', or not a number from 1950 to 2099, then the system shall reject the change with 'Invalid card expiry year'. (rules CCRM-BR-127, CCRM-BR-128)
2. GIVEN Expiry month: 06; Expiry year: (blank) WHEN the card update screen processes these inputs THEN Change rejected with 'Invalid card expiry year' (CCRM-C11-AC-08; CCRM-BR-127)
3. GIVEN Expiry month: 06; Expiry year: 1949 WHEN the card update screen processes these inputs THEN Change rejected with 'Invalid card expiry year' (CCRM-C11-AC-09; CCRM-BR-128)
4. GIVEN Expiry month: 06; Expiry year: 2100 WHEN the card update screen processes these inputs THEN Change rejected with 'Invalid card expiry year' (CCRM-C11-AC-10; CCRM-BR-128)
5. GIVEN Expiry month: 06; Expiry year: 2030 WHEN the card update screen processes these inputs THEN Month and year accepted (CCRM-C11-AC-11; CCRM-BR-128)

### Requirement 5: CCRM-REQ-F-115 (business rule)

**Business need (CCRM-C11-N-02):** The system shall check changed name, active status, expiry month and expiry year, show the first failure only in that order, and keep the details on screen for correction.

**As built today:** When several card fields fail their checks, the system shall show only the first failure's message, checking in the order name, active status, expiry month, expiry year.

#### Acceptance criteria

1. When several card fields fail their checks, the system shall show only the first failure's message, checking in the order name, active status, expiry month, expiry year. (rules CCRM-BR-129)
2. GIVEN Expiry month: 13; Expiry year: 1949 WHEN the card update screen processes these inputs THEN Only 'Card expiry month must be between 1 and 12' is shown (CCRM-C11-AC-12; CCRM-BR-129)

### Requirement 6: CCRM-REQ-F-116 (business rule)

**Business need (CCRM-C11-N-04):** The system shall, when all changes pass, ask the user to confirm with 'Changes validated.Press F5 to save'.

**As built today:** When the changed card details pass every check, the system shall mark them as validated but not yet saved (state 'N') and prompt 'Changes validated.Press F5 to save'.

#### Acceptance criteria

1. When the changed card details pass every check, the system shall mark them as validated but not yet saved (state 'N') and prompt 'Changes validated.Press F5 to save'. (rules CCRM-BR-130)
2. GIVEN Name changed to: JANE SMITH; Status: Y; Expiry: 12/2028 WHEN the card update screen processes these inputs THEN 'Changes validated.Press F5 to save'; nothing is written yet (CCRM-C11-AC-13; CCRM-BR-130) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: CCRM-REQ-F-117 (business rule)

**Business need (CCRM-C11-N-05):** The system shall not let the user change a card's expiry day.

**As built today:** The system shall not let the user change the card's expiry day, keeping the stored expiry day in a protected, hidden field.

#### Acceptance criteria

1. The system shall not let the user change the card's expiry day, keeping the stored expiry day in a protected, hidden field. (rules CCRM-BR-131)
2. GIVEN Stored expiry date: 2030-06-15; New expiry month: 09; New expiry year: 2031 WHEN the card update screen processes these inputs THEN Card saved with expiry date 2031-09-15 (CCRM-C11-AC-14; CCRM-BR-131)
