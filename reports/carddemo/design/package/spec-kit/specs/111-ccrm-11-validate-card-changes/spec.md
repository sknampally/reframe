# Feature specification: Validate card changes

**Feature:** CCRM-C11 · Credit Card Record Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C11)

As a staff member, I want my changes to a card's embossed name, active status and expiry date checked before saving, so that only valid card information can be saved.

Checks staff changes to a card's embossed name, active status and expiry month and year before they can be saved, and asks for confirmation once they pass. It must never accept a month outside 1 to 12, a year outside 1950 to 2099, or any change to the expiry day.

**Acceptance scenarios:**

1. **Given** Fetched name: JOHN SMITH; Entered name: john smith; Other fields: unchanged, **when** the card update screen processes these inputs, **then** 'No change detected with respect to values fetched.' and nothing is saved (CCRM-C11-AC-01)
2. **Given** Active status entered: X, **when** the card update screen processes these inputs, **then** 'Card Active Status must be Y or N' and state 'E' (CCRM-C11-AC-02)
3. **Given** Expiry month entered: 13, **when** the card update screen processes these inputs, **then** 'Card expiry month must be between 1 and 12' and state 'E' (CCRM-C11-AC-03)
4. **Given** Expiry month: (blank); Expiry year: 2030, **when** the card update screen processes these inputs, **then** Change rejected with 'Card expiry month must be between 1 and 12' (CCRM-C11-AC-04)
5. **Given** Expiry month: 00, **when** the card update screen processes these inputs, **then** Change rejected with 'Card expiry month must be between 1 and 12' (CCRM-C11-AC-05)
6. **Given** Expiry month: 13; Expiry year: 2030, **when** the card update screen processes these inputs, **then** Change rejected with 'Card expiry month must be between 1 and 12' (CCRM-C11-AC-06)
7. **Given** Expiry month: 06; Expiry year: 2030, **when** the card update screen processes these inputs, **then** Month accepted (CCRM-C11-AC-07)
8. **Given** Expiry month: 06; Expiry year: (blank), **when** the card update screen processes these inputs, **then** Change rejected with 'Invalid card expiry year' (CCRM-C11-AC-08)
9. **Given** Expiry month: 06; Expiry year: 1949, **when** the card update screen processes these inputs, **then** Change rejected with 'Invalid card expiry year' (CCRM-C11-AC-09)
10. **Given** Expiry month: 06; Expiry year: 2100, **when** the card update screen processes these inputs, **then** Change rejected with 'Invalid card expiry year' (CCRM-C11-AC-10)
11. **Given** Expiry month: 06; Expiry year: 2030, **when** the card update screen processes these inputs, **then** Month and year accepted (CCRM-C11-AC-11)
12. **Given** Expiry month: 13; Expiry year: 1949, **when** the card update screen processes these inputs, **then** Only 'Card expiry month must be between 1 and 12' is shown (CCRM-C11-AC-12)
13. **Given** Name changed to: JANE SMITH; Status: Y; Expiry: 12/2028, **when** the card update screen processes these inputs, **then** 'Changes validated.Press F5 to save'; nothing is written yet (CCRM-C11-AC-13)
14. **Given** Stored expiry date: 2030-06-15; New expiry month: 09; New expiry year: 2031, **when** the card update screen processes these inputs, **then** Card saved with expiry date 2031-09-15 (CCRM-C11-AC-14)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C11-N-01**: The system shall tell the user 'No change detected with respect to values fetched.' when the submitted values match those fetched apart from upper or lower case, and change nothing. (restates CCRM-REQ-F-111)
- **CCRM-C11-N-02**: The system shall check changed name, active status, expiry month and expiry year, show the first failure only in that order, and keep the details on screen for correction. (restates CCRM-REQ-F-112, CCRM-REQ-F-115)
- **CCRM-C11-N-03**: The system shall accept an expiry month only from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12', and an expiry year only from 1950 to 2099, otherwise showing 'Invalid card expiry year'. (restates CCRM-REQ-F-113, CCRM-REQ-F-114)
- **CCRM-C11-N-04**: The system shall, when all changes pass, ask the user to confirm with 'Changes validated.Press F5 to save'. (restates CCRM-REQ-F-116)
- **CCRM-C11-N-05**: The system shall not let the user change a card's expiry day. (restates CCRM-REQ-F-117)

## Requirements

### Functional requirements

- **CCRM-REQ-F-111** (business rule): The system shall tell the user 'No change detected with respect to values fetched.' when the submitted values match those fetched apart from upper or lower case, and change nothing. *As built today:* When details are shown and the user submits values that are the same as those fetched (ignoring upper/lower case), the system shall make no change, keep showing the details and give the message 'No change detected with respect to values fetched.' Rules: CCRM-BR-123.
- **CCRM-REQ-F-112** (business rule): The system shall check changed name, active status, expiry month and expiry year, show the first failure only in that order, and keep the details on screen for correction. *As built today:* When the user has changed the card details, the system shall check the name, active status, expiry month and expiry year, and if any check fails mark the changes as not OK (state 'E') and show the details again with the failing check's message. Rules: CCRM-BR-124.
- **CCRM-REQ-F-113** (business rule): The system shall accept an expiry month only from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12', and an expiry year only from 1950 to 2099, otherwise showing 'Invalid card expiry year'. *As built today:* If the user saves card changes and the expiry month is blank, '*', '00', or not a number from 1 to 12, then the system shall reject the change with 'Card expiry month must be between 1 and 12'. Rules: CCRM-BR-125, CCRM-BR-126.
- **CCRM-REQ-F-114** (business rule): The system shall accept an expiry month only from 1 to 12, otherwise showing 'Card expiry month must be between 1 and 12', and an expiry year only from 1950 to 2099, otherwise showing 'Invalid card expiry year'. *As built today:* If the user saves card changes and the expiry year is blank, '*', '0000', or not a number from 1950 to 2099, then the system shall reject the change with 'Invalid card expiry year'. Rules: CCRM-BR-127, CCRM-BR-128.
- **CCRM-REQ-F-115** (business rule): The system shall check changed name, active status, expiry month and expiry year, show the first failure only in that order, and keep the details on screen for correction. *As built today:* When several card fields fail their checks, the system shall show only the first failure's message, checking in the order name, active status, expiry month, expiry year. Rules: CCRM-BR-129.
- **CCRM-REQ-F-116** (business rule): The system shall, when all changes pass, ask the user to confirm with 'Changes validated.Press F5 to save'. *As built today:* When the changed card details pass every check, the system shall mark them as validated but not yet saved (state 'N') and prompt 'Changes validated.Press F5 to save'. Rules: CCRM-BR-130.
- **CCRM-REQ-F-117** (business rule): The system shall not let the user change a card's expiry day. *As built today:* The system shall not let the user change the card's expiry day, keeping the stored expiry day in a protected, hidden field. Rules: CCRM-BR-131.

### Business rules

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

### Key entities

- CSMSG02Y (file record)
- CVACT02Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVCRD01Y (working storage)
- CVCUS01Y (working storage)

### Needs clarification

- SME-111: On the card update screen, the 'could not lock record' and 'update failed' messages exist in two versions, one plain and one that includes the internal file name. Which exact wording should the new system show? (Business analyst) On CCRM-BR-130.
- SME-112: After a card update is saved, should the user see the saved card details again, or should a new search start? (Product owner) On CCRM-BR-130.
- SME-113: Should users be able to edit the card's expiry day on the card update screen, and if so, how should it be validated? Today the day entered is written to the card without any check, but the screen always shows the stored day again and treats it as not editable. (Card operations business owner) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130.
- SME-114: When a card is updated, should its existing CVV (verification value) be kept unchanged? Today the update writes a new value that the user does not enter, which appears to be empty. If a new value is intended, where should it come from? (Card operations business owner) On CCRM-BR-130.
- SME-115: On the card update screen, when the update reaches a state the program does not recognise, it ends with code '0001' and the message 'UNEXPECTED DATA SCENARIO'. Should this be a stated requirement, and how should the user see it in the new system? (Business analyst) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130.
- SME-116: A failed card update is recorded with two different codes, 'L' and 'F'. Is there any business difference between them? (Business analyst) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130.
- SME-117: When checking for card changes, the update screen ignores upper and lower case, so changing only the case of the name on the card counts as no change. Should the new system keep this? (Card operations business owner) On CCRM-BR-126, CCRM-BR-128, CCRM-BR-130.
- SME-119: Is the card update flow (fetch, edit, validate, confirm with PF5, save, and the check that no one else changed the record in the meantime) correctly described by its rule, and is it top priority (P0)? (Mainframe application SME) On CCRM-BR-130.
- DEF-059: Is this intended? In 9200 the lock-failure message and outcome are set only when no message is already pending. If the user changed the fields back to the fetched values while in state 'N' and pressed PF5 ('No change detected...' is pending) and the lock then fails, the outcome falls to the default and is reported as 'Changes committed to database'. The 'C' branch of 2000-DECIDE-ACTION is also dead code. (Subject-matter expert) On CCRM-BR-130.

### Decision table gaps

- Outcome of submitted card changes: The rules do not state what the name and active status checks require, nor the messages they show when they fail.
