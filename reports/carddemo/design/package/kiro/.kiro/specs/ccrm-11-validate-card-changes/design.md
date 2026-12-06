# Design: Validate card changes (CCRM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Checks staff changes to a card's embossed name, active status and expiry month and year before they can be saved, and asks for confirmation once they pass. It must never accept a month outside 1 to 12, a year outside 1950 to 2099, or any change to the expiry day.

Runs as online. Journeys: J13.

## Screens and components

### Edit card (S-CARD-EDIT)

Change a card's name, active status and expiry; the card comes from the card list or is found here by account and card number.

Prototype: `ui-reference/index.html#/S-CARD-EDIT`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Card details | form |  |  |  | CCRM-REQ-F-112, CCRM-REQ-F-116 |
| Expiry month | select | 01–12 | 'Card expiry month must be between 1 and 12'. |  | CCRM-REQ-F-113 |
| Expiry year | number | 4 digits | 1950 to 2099: 'Invalid card expiry year'. |  | CCRM-REQ-F-114 |
| Errors to fix | message | Field errors listed together, each linked to its field, in the order name, active, month, year | 'No change detected with respect to values fetched.' when nothing changed; the first failing field's message is shown first. |  | CCRM-REQ-F-111, CCRM-REQ-F-115 |
| Save changes | button | Checks the changes then asks to confirm; saves only if nobody changed the card meanwhile |  |  | CCRM-REQ-F-117 |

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
| CCRM-BR-123 | Request confirmation for valid changes | business rule | WHEN details are shown and the user submits values that are the same as those fetched (ignoring upper/lower case), THE card update screen SHALL make no change, keep showing the details and give the message 'No change detected with respect to values fetched.' | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-124 | Determine edit outcome of card changes | business rule | WHEN the user has changed the card details, THE card update screen SHALL check the name, active status, expiry month and expiry year, and if any check fails mark the changes as not OK (state 'E') and show the details again with the failing check's message. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-125 | Validate card expiry month | business rule | WHEN the user saves card changes and the expiry month is blank, '*', or '00', THE card update screen SHALL reject the change with 'Card expiry month must be between 1 and 12'. | high | app/cbl/COCRDUPC.cbl:877-947, app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:621-635 |
| CCRM-BR-126 | Validate card expiry month | business rule | WHEN the user saves card changes and the expiry month is not a number from 1 to 12, THE card update screen SHALL reject the change with 'Card expiry month must be between 1 and 12'. | high | app/cbl/COCRDUPC.cbl:877-947, app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:621-635 |
| CCRM-BR-127 | Validate card expiry year | business rule | WHEN the user saves card changes and the expiry year is blank, '*', or '0000', THE card update screen SHALL reject the change with 'Invalid card expiry year'. | high | app/cbl/COCRDUPC.cbl:877-947, app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:621-635 |
| CCRM-BR-128 | Validate card expiry year | business rule | WHEN the user saves card changes and the expiry year is not a number from 1950 to 2099, THE card update screen SHALL reject the change with 'Invalid card expiry year'. | high | app/cbl/COCRDUPC.cbl:877-947, app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:621-635 |
| CCRM-BR-129 | Validate card expiry month | business rule | WHEN several card fields fail their checks, THE card update screen SHALL show only the first failure's message, checking in order: name, active status, expiry month, expiry year. | high | app/cbl/COCRDUPC.cbl:877-947, app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:621-635 |
| CCRM-BR-130 | Determine edit outcome of card changes | business rule | WHEN the changed card details pass every check, THE card update screen SHALL mark them as validated but not yet saved (state 'N') and prompt 'Changes validated.Press F5 to save'. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-131 | Stage entered expiry day verbatim | business rule | THE card update screen SHALL not let the user change the expiry day: it sends the stored day in a protected, hidden field and saves the day the screen returns, which is the stored day. | high | app/cbl/COCRDUPC.cbl:877-947, app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:621-635 |

### Worked examples

- CCRM-BR-123: Fetched name = JOHN SMITH; Entered name = john smith; Other fields = unchanged → 'No change detected with respect to values fetched.' and nothing is saved
- CCRM-BR-124: Active status entered = X → 'Card Active Status must be Y or N' and state 'E'
- CCRM-BR-124: Expiry month entered = 13 → 'Card expiry month must be between 1 and 12' and state 'E'
- CCRM-BR-125: Expiry month = (blank); Expiry year = 2030 → Change rejected with 'Card expiry month must be between 1 and 12'
- CCRM-BR-125: Expiry month = 00 → Change rejected with 'Card expiry month must be between 1 and 12'
- CCRM-BR-126: Expiry month = 13; Expiry year = 2030 → Change rejected with 'Card expiry month must be between 1 and 12'
- CCRM-BR-126: Expiry month = 06; Expiry year = 2030 → Month accepted
- CCRM-BR-127: Expiry month = 06; Expiry year = (blank) → Change rejected with 'Invalid card expiry year'
- CCRM-BR-128: Expiry month = 06; Expiry year = 1949 → Change rejected with 'Invalid card expiry year'
- CCRM-BR-128: Expiry month = 06; Expiry year = 2100 → Change rejected with 'Invalid card expiry year'
- CCRM-BR-128: Expiry month = 06; Expiry year = 2030 → Month and year accepted
- CCRM-BR-129: Expiry month = 13; Expiry year = 1949 → Only 'Card expiry month must be between 1 and 12' is shown
- CCRM-BR-130: Name changed to = JANE SMITH; Status = Y; Expiry = 12/2028 → 'Changes validated.Press F5 to save'; nothing is written yet
- CCRM-BR-131: Stored expiry date = 2030-06-15; New expiry month = 09; New expiry year = 2031 → Card saved with expiry date 2031-09-15

## Decision tables

#### Outcome of submitted card changes

| Values differ from those fetched | Name and active status checks | Expiry month | Expiry year | Result shown on the card update screen | Rule |
|---|---|---|---|---|---|
| No (same, ignoring case) | - | - | - | No change; keep showing details with 'No change detected with respect to values fetched.' | CCRM-BR-123 |
| Yes | Fail | - | - | State 'E'; details shown again with the failing check's message (first failure only, name checked before active status) | CCRM-BR-124 |
| Yes | Pass | Blank, '*' or '00' | - | State 'E'; 'Card expiry month must be between 1 and 12' | CCRM-BR-125 |
| Yes | Pass | Not a number from 1 to 12 | - | State 'E'; 'Card expiry month must be between 1 and 12' | CCRM-BR-126 |
| Yes | Pass | Number from 1 to 12 | Blank, '*' or '0000' | State 'E'; 'Invalid card expiry year' | CCRM-BR-127 |
| Yes | Pass | Number from 1 to 12 | Not a number from 1950 to 2099 | State 'E'; 'Invalid card expiry year' | CCRM-BR-128 |
| Yes | Pass | Number from 1 to 12 | Number from 1950 to 2099 | State 'N'; 'Changes validated.Press F5 to save' | CCRM-BR-130 |
| Yes | Fail | - | - | **Gap:** The rules do not state what the name and active status checks require, nor the messages they show when they fail. | |


## Design notes

None.

## Open questions

- SME-111: On the card update screen, the 'could not lock record' and 'update failed' messages exist in two versions, one plain and one that includes the internal file name. Which exact wording should the new system show? (Business analyst) On CCRM-BR-130.
- SME-112: After a card update is saved, should the user see the saved card details again, or should a new search start? (Product owner) On CCRM-BR-130.
- SME-113: Should users be able to edit the card's expiry day on the card update screen, and if so, how should it be validated? Today the day entered is written to the card without any check, but the screen always shows the stored day again and treats it as not editable. (Card operations business owner) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130.
- SME-114: When a card is updated, should its existing CVV (verification value) be kept unchanged? Today the update writes a new value that the user does not enter, which appears to be empty. If a new value is intended, where should it come from? (Card operations business owner) On CCRM-BR-130.
- SME-115: On the card update screen, when the update reaches a state the program does not recognise, it ends with code '0001' and the message 'UNEXPECTED DATA SCENARIO'. Should this be a stated requirement, and how should the user see it in the new system? (Business analyst) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130.
- SME-116: A failed card update is recorded with two different codes, 'L' and 'F'. Is there any business difference between them? (Business analyst) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130.
- SME-117: When checking for card changes, the update screen ignores upper and lower case, so changing only the case of the name on the card counts as no change. Should the new system keep this? (Card operations business owner) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130.
- SME-119: Is the card update flow (fetch, edit, validate, confirm with PF5, save, and the check that no one else changed the record in the meantime) correctly described by its rule, and is it top priority (P0)? (Mainframe application SME) On CCRM-BR-130.
- DEF-059: Is this intended? In 9200 the lock-failure message and outcome are set only when no message is already pending. If the user changed the fields back to the fetched values while in state 'N' and pressed PF5 ('No change detected...' is pending) and the lock then fails, the outcome falls to the default and is reported as 'Changes committed to database'. The 'C' branch of 2000-DECIDE-ACTION is also dead code. (Subject-matter expert) On CCRM-BR-130.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (14 in all).