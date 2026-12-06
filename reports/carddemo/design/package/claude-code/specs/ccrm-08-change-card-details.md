# Change card details (CCRM-C08)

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

## Screens and components

### Edit card (S-CARD-EDIT)

Change a card's name, active status and expiry; the card comes from the card list or is found here by account and card number.

Prototype: `ui-reference/index.html#/S-CARD-EDIT`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find card | button |  |  |  | CCRM-REQ-F-089 |
| Card details | form |  |  |  |  |
| Name on card | text |  | Required: 'Card name not provided'. Letters and spaces only: 'Card name can only contain alphabets and spaces'. |  | CCRM-REQ-F-095, CCRM-REQ-F-096 |
| Card active | radio | Yes / No | Choose Yes or No ('Card Active Status must be Y or N'). |  | CCRM-REQ-F-097 |
| Errors to fix | message | Field errors listed together, each linked to its field, in the order name, active, month, year | 'No change detected with respect to values fetched.' when nothing changed; the first failing field's message is shown first. |  | CCRM-REQ-F-098 |

Also in its journeys, with nothing of this capability: Cards (S-CARD-LIST).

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
| CCRM-BR-097 | Retrieve card and capture original details | design note | WHEN the card is found, THE Card Update screen SHALL show 'Details of selected card shown above' and keep the card's embossed name (converted to upper case), expiry year, month and day, active status and CVV code as the original values that later changes are compared against. | high | app/cbl/COCRDUPC.cbl:1343-1372, app/cbl/COCRDUPC.cbl:1376-1413, app/cbl/COCRDUPC.cbl:130-149, app/cbl/COCRDUPC.cbl:160-161 |
| CCRM-BR-098 | Show stored card details for editing | formatting | WHEN a card has just been fetched for update (update state 'S') and this is not a first entry, THE card update screen SHALL show the card's stored embossed name, active status, expiry day, expiry month and expiry year. | medium | app/cbl/COCRDUPC.cbl:1084-1086, app/cbl/COCRDUPC.cbl:1107-1112, app/cbl/COCRDUPC.cbl:1512-1517 |
| CCRM-BR-099 | Confirm selected card details are shown | formatting | WHEN the card update screen is redisplayed (not on first entry) with a card's details shown for editing (state 'S'), THE card update screen SHALL show the information message 'Details of selected card shown above'. | medium | app/cbl/COCRDUPC.cbl:1143-1146, app/cbl/COCRDUPC.cbl:160-161, app/cbl/COCRDUPC.cbl:482-497, app/cbl/COCRDUPC.cbl:963-965 |
| CCRM-BR-100 | Field editability by update stage | formatting | WHEN a card's details are shown for editing (state 'S') or the entered changes failed validation (state 'E'), THE card update screen SHALL protect the account and card number and SHALL let the user edit the name, status, expiry month and expiry year; the expiry day is never made editable. | medium | app/cbl/COCRDUPC.cbl:1168-1208, app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:988-1001 |
| CCRM-BR-101 | Interpret entered expiry month | design note | WHEN the user enters the expiry month as '*' or leaves it blank, THE card update SHALL treat the month as not supplied; otherwise it SHALL take the entered month as the new expiry month. | medium | app/cbl/COCRDUPC.cbl:623-628 |
| CCRM-BR-102 | Interpret entered embossed name | design note | WHEN the user enters the card name as '*' or leaves it blank, THE card update SHALL treat the name as not supplied; otherwise it SHALL take the entered name as the new embossed name. | medium | app/cbl/COCRDUPC.cbl:607-612 |
| CCRM-BR-103 | Interpret placeholder entries as not supplied | design note | WHEN the user enters the card name, active status, expiry month or expiry year as '*' or leaves it blank, THE card update SHALL treat that item as not supplied, take any other entry as the new value, and take the expiry day unchanged from the screen. | medium | app/cbl/COCRDUPC.cbl:607-635 |
| CCRM-BR-104 | Interpret entered expiry year | design note | WHEN the expiry year entered on the card update screen is '*' or blank, THE card update program SHALL treat the new expiry year as not supplied; otherwise it SHALL take the entered value as the new expiry year. | medium | app/cbl/COCRDUPC.cbl:630-635 |
| CCRM-BR-105 | Interpret entered card active status | design note | WHEN the card active status entered on the card update screen is '*' or blank, THE card update program SHALL treat the new status as not supplied; otherwise it SHALL take the entered value as the new card status. | medium | app/cbl/COCRDUPC.cbl:614-619 |
| CCRM-BR-106 | Show user-entered changes with original day | formatting | WHEN the user has entered changes to a fetched card (update state 'E', 'N', 'C', 'L' or 'F') and this is not a first entry, THE card update screen SHALL show the name, active status, expiry month and expiry year as the user entered them, and the expiry day as stored on the card. | medium | app/cbl/COCRDUPC.cbl:1084-1086, app/cbl/COCRDUPC.cbl:1113-1123, app/cbl/COCRDUPC.cbl:282-284 |
| CCRM-BR-107 | Detect unchanged card details | business rule | WHEN card details have been shown and the entered name, expiry date and active status match the stored values apart from upper or lower case, THE card update screen SHALL show 'No change detected with respect to values fetched.', skip the field checks and not ask for confirmation. | high | app/cbl/COCRDUPC.cbl:667-693, app/cbl/COCRDUPC.cbl:187-188, app/cbl/COCRDUPC.cbl:278-287, app/cbl/COCRDUPC.cbl:295-313 |
| CCRM-BR-108 | Validate embossed card name | business rule | WHEN card details are shown and the user has changed at least one field (ignoring upper/lower case) without yet confirming, and the embossed name is blank, '*' or all zeros, THE Card Update screen SHALL raise an input error and show 'Card name not provided'. | high | app/cbl/COCRDUPC.cbl:607-612, app/cbl/COCRDUPC.cbl:679-698, app/cbl/COCRDUPC.cbl:806-843, app/cbl/COCRDUPC.cbl:180-184 |
| CCRM-BR-109 | Validate embossed card name | business rule | WHEN the changed embossed name contains anything other than the letters A-Z or a-z and spaces, THE Card Update screen SHALL raise an input error and show 'Card name can only contain alphabets and spaces'; otherwise the name is accepted. | high | app/cbl/COCRDUPC.cbl:607-612, app/cbl/COCRDUPC.cbl:679-698, app/cbl/COCRDUPC.cbl:806-843, app/cbl/COCRDUPC.cbl:180-184 |
| CCRM-BR-110 | Validate card active status | business rule | WHEN card details are shown and the user has changed at least one field (ignoring upper/lower case) without yet confirming, and the card active status is blank, '*', '0' or anything other than upper-case 'Y' or 'N', THE Card Update screen SHALL raise an input error and show 'Card Active Status must be Y or N' unless an earlier message (such as for the name) is already set. | high | app/cbl/COCRDUPC.cbl:614-619, app/cbl/COCRDUPC.cbl:679-702, app/cbl/COCRDUPC.cbl:845-876, app/cbl/COCRDUPC.cbl:89-91 |
| CCRM-BR-111 | Prompt user to correct card changes | formatting | WHEN the entered changes fail validation, THE card update SHALL show the message 'Update card details presented above.' | medium | app/cbl/COCRDUPC.cbl:1140-1148, app/cbl/COCRDUPC.cbl:195-196, app/cbl/COCRDUPC.cbl:696-711 |
| CCRM-BR-112 | Skip field edits when nothing to validate | design note | WHEN changes have already been validated and are awaiting confirmation (state 'N'), or have already been saved (state 'C'), THE card update screen SHALL treat name, status, expiry month and year as valid without checking them again. | high | app/cbl/COCRDUPC.cbl:667-693, app/cbl/COCRDUPC.cbl:187-188, app/cbl/COCRDUPC.cbl:278-287, app/cbl/COCRDUPC.cbl:295-313 |

### Worked examples

- CCRM-BR-098: Stored card = JOHN SMITH, status Y, expiry 2025-03-15; Update state = 'S' → The screen shows JOHN SMITH, Y, day 15, month 03, year 2025, with 'Details of selected card shown above'.
- CCRM-BR-099: account = 00000000001; card number = 4111111111111111; card on file = yes → Card details shown with 'Details of selected card shown above'
- CCRM-BR-100: state = details shown → Name, status, expiry month and expiry year are editable; account and card number are protected
- CCRM-BR-100: expiry month entered = 13 → Same fields stay editable so the user can correct the value
- CCRM-BR-101: expiry month entered = '*' → The month counts as not supplied.
- CCRM-BR-101: expiry month entered = 07 → The new expiry month is 07.
- CCRM-BR-102: card name entered = '*' → The name counts as not supplied.
- CCRM-BR-103: active status entered = blank; expiry year entered = 2031 → Status counts as not supplied; the new expiry year is 2031.
- CCRM-BR-104: Expiry year = * → The new expiry year is treated as not supplied.
- CCRM-BR-104: Expiry year = 2027 → 2027 is taken as the new expiry year.
- CCRM-BR-105: Card active status = (blank) → The new status is treated as not supplied.
- CCRM-BR-105: Card active status = N → 'N' is taken as the new card status.
- CCRM-BR-106: Stored expiry = 2025-03-15; Entered expiry month / year / day = 07 / 2027 / 30; Update state = 'N' (changes validated) → The screen shows month 07, year 2027 and day 15 (the stored day, not 30).
- CCRM-BR-107: Stored name = JOHN SMITH; Entered name = john smith; Expiry and status = unchanged (2030-06, Y) → 'No change detected with respect to values fetched.' is shown; nothing to confirm
- CCRM-BR-107: Stored name = JOHN SMITH; Entered name = JOHN SMYTH → Fields are checked and, if valid, confirmation is requested
- CCRM-BR-108: Card name = (blank); Card status = N (changed from Y) → Input error; message 'Card name not provided'.
- CCRM-BR-109: Card name = JOHN O'NEIL → Input error; message 'Card name can only contain alphabets and spaces'.
- CCRM-BR-109: Card name = JANE DOE 2 → Input error; message 'Card name can only contain alphabets and spaces'.
- CCRM-BR-109: Card name = John Smith → Name accepted.
- CCRM-BR-110: Card status = X; Card name = JOHN SMITH → Input error; message 'Card Active Status must be Y or N'.
- CCRM-BR-110: Card status = y; Card name = JOHN SMYTH (changed) → Input error; message 'Card Active Status must be Y or N'.
- CCRM-BR-110: Card status = N → Status accepted.
- CCRM-BR-111: expiry month entered = 13 → The screen shows 'Update card details presented above.' together with the validation error.
- CCRM-BR-112: Update state = 'N' (awaiting F5 confirmation); Key pressed = Enter → Fields are not checked again; the screen still waits for confirmation

## Decision tables

#### Checks on entered card changes

| Entered values vs stored (ignoring case) | Embossed name | Active status | Result of the checks | Rule |
|---|---|---|---|---|
| match | any | any | Show 'No change detected with respect to values fetched.'; skip checks; no confirmation asked | CCRM-BR-107 |
| changed | blank, '*' or all zeros | any | Input error; show 'Card name not provided' | CCRM-BR-108 |
| changed | contains other than A-Z, a-z and spaces | any | Input error; show 'Card name can only contain alphabets and spaces' | CCRM-BR-109 |
| changed | only letters and spaces | blank, '*', '0' or other than upper-case 'Y' or 'N' | Input error; show 'Card Active Status must be Y or N' | CCRM-BR-110 |
| changed | name in error | blank, '*', '0' or other than upper-case 'Y' or 'N' | Input error; the earlier name message is kept | CCRM-BR-110 |
| changed | only letters and spaces | 'Y' or 'N' | **Gap:** No rule gives the checks on the entered expiry month and expiry year, nor states the outcome when all entered changes pass (moving to await F5 confirmation is implied by state 'N' only). | |

#### Field editability by update stage

| Update stage | Which fields the user may type in | Rule |
|---|---|---|
| no card details fetched yet | Account and card number editable; name, status, expiry month and year protected |  |
| details shown (state 'S') or changes failed validation (state 'E') | Account and card number protected; name, status, expiry month and year editable; expiry day never editable | CCRM-BR-100 |
| awaiting F5 confirmation (state 'N') or just saved (state 'C') | All account, card and card-detail fields protected |  |
| lock failed (state 'L') or rewrite failed (state 'F') | Account and card number editable; card-detail fields protected |  |


## Design notes

- CCRM-BR-097: At fetch, capture a snapshot of the card's name (upper-cased), expiry date, status and CVV (or a version number) in the update's state, for change detection and the optimistic concurrency check at save.
- CCRM-BR-101: Normalise expiry month input: blank or '*' becomes null before validation; otherwise take the entered month.
- CCRM-BR-102: Normalise embossed name input: blank or '*' becomes null before validation; otherwise take the entered name.
- CCRM-BR-103: One form-binding step maps blank or '*' to null for name, status, month and year, and carries the expiry day from the stored card, never from user input.
- CCRM-BR-104: Normalise expiry year input: blank or '*' becomes null before validation; otherwise take the entered year.
- CCRM-BR-105: Normalise active status input: blank or '*' becomes null before validation; otherwise take the entered value.
- CCRM-BR-112: In the validated-awaiting-confirmation and saved states the form is read-only, so skip field validation and treat the held values as valid.

## Open questions

- SME-111: On the card update screen, the 'could not lock record' and 'update failed' messages exist in two versions, one plain and one that includes the internal file name. Which exact wording should the new system show? (Business analyst) On CCRM-BR-111, CCRM-BR-106, CCRM-BR-098, CCRM-BR-099.
- SME-112: After a card update is saved, should the user see the saved card details again, or should a new search start? (Product owner) On CCRM-BR-111, CCRM-BR-106, CCRM-BR-098, CCRM-BR-099.
- SME-113: Should users be able to edit the card's expiry day on the card update screen, and if so, how should it be validated? Today the day entered is written to the card without any check, but the screen always shows the stored day again and treats it as not editable. (Card operations business owner) On CCRM-BR-103, CCRM-BR-111, CCRM-BR-106, CCRM-BR-098, CCRM-BR-099, CCRM-BR-112, CCRM-BR-109, CCRM-BR-110.
- SME-114: When a card is updated, should its existing CVV (verification value) be kept unchanged? Today the update writes a new value that the user does not enter, which appears to be empty. If a new value is intended, where should it come from? (Card operations business owner) On CCRM-BR-111, CCRM-BR-106, CCRM-BR-098, CCRM-BR-099.
- SME-115: On the card update screen, when the update reaches a state the program does not recognise, it ends with code '0001' and the message 'UNEXPECTED DATA SCENARIO'. Should this be a stated requirement, and how should the user see it in the new system? (Business analyst) On CCRM-BR-103, CCRM-BR-112, CCRM-BR-109, CCRM-BR-110.
- SME-116: A failed card update is recorded with two different codes, 'L' and 'F'. Is there any business difference between them? (Business analyst) On CCRM-BR-103, CCRM-BR-112, CCRM-BR-109, CCRM-BR-110.
- SME-117: When checking for card changes, the update screen ignores upper and lower case, so changing only the case of the name on the card counts as no change. Should the new system keep this? (Card operations business owner) On CCRM-BR-103, CCRM-BR-112, CCRM-BR-109, CCRM-BR-110.
- SME-118: Before a card can be updated, must the card's stored account match the account number the user entered? Should an update ever be allowed to move a card to a different account? (Card operations business owner) On CCRM-BR-097.
- DEF-042: Confirm this is deliberate: The card is looked up by card number only, so a card can be shown and updated under any valid account number the user types; the account entered is never checked against the card's account, despite the paragraph name and the 'search condition' message implying an account-and-card match. (Subject-matter expert) On CCRM-BR-097.
- DEF-043: Confirm this is deliberate: Because the comparison ignores case, a change that only alters the case of the embossed name (for example 'JOHN SMITH' to 'John Smith') is reported as 'no change' and cannot be saved. (Subject-matter expert) On CCRM-BR-107, CCRM-BR-112.
- DEF-128: Confirm this is deliberate: The expiry day the user types is captured but never shown or used; the stored day is always shown instead. (Subject-matter expert) On CCRM-BR-106.
- DEF-130: Is this intended? On arrival from the card list, the state is set to 'details shown' whether or not the card read succeeded. If the card is not found, the screen shows 'Details of selected card shown above' alongside the not-found error, with blank details. (Subject-matter expert) On CCRM-BR-099.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (25 in all).
