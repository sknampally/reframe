# Feature specification: Save confirmed card changes

**Feature:** CCRM-C12 · Credit Card Record Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C12)

As a staff member, I want to confirm validated changes with PF5 and have them saved only if nobody else changed the card meanwhile, so that card records are updated safely and I know whether the save worked.

Saves validated card changes only when staff confirm them and only if nobody else changed the card meanwhile, and tells them whether the save worked. It must never save unconfirmed or invalid changes, never overwrite someone else's change, and must keep the card number, account, CVV and stored expiry day.

**Acceptance scenarios:**

1. **Given** Screen state: N; Key: PF5; Card record: held by another user, **when** the card update screen processes these inputs, **then** 'Could not lock record for update' and 'Changes unsuccessful. Please try again' (CCRM-C12-AC-01)
2. **Given** New name: JANE SMITH; New expiry: 2028-12-31; New status: Y, **when** the card update screen processes these inputs, **then** The card record holds JANE SMITH, 2028-12-31, Y (CCRM-C12-AC-02)
3. **Given** Stored expiry date: 2030-06-15; New expiry month: 09; New expiry year: 2031, **when** the card update screen processes these inputs, **then** Card saved with expiry date 2031-09-15 (CCRM-C12-AC-03)
4. **Given** Rewrite result: normal, **when** the card update screen processes these inputs, **then** 'Changes committed to database' (CCRM-C12-AC-04)
5. **Given** Rewrite result: error, **when** the card update screen processes these inputs, **then** 'Update of record failed' and 'Changes unsuccessful. Please try again' (CCRM-C12-AC-05)
6. **Given** Card 4111111111111111 was fetched with status 'Y', the user's changes were validated, and another user has since changed the stored status to 'N', **when** The user confirms the changes with Save, **then** Nothing is saved, the shown values are refreshed from the stored card (status 'N'), the card is shown for editing again (state 'S') and 'Record changed by some one else. Please review' is shown (CCRM-C12-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C12-N-01**: The system shall save nothing until validated changes are explicitly confirmed. (restates CCRM-REQ-F-118)
- **CCRM-C12-N-02**: The system shall, when the card cannot be locked for the save, save nothing and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'. (restates CCRM-REQ-F-119)
- **CCRM-C12-N-03**: The system shall, when the stored card's CVV, name, expiry date or status changed since it was fetched, save nothing, show the stored values and 'Record changed by some one else. Please review'. (restates CCRM-REQ-F-120)
- **CCRM-C12-N-04**: The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'. (restates CCRM-REQ-F-121, CCRM-REQ-F-122, CCRM-REQ-F-123)
- **CCRM-C12-N-05**: The system shall, when the save fails, show 'Update of record failed' with 'Changes unsuccessful. Please try again'. (restates CCRM-REQ-F-124)

## Requirements

### Functional requirements

- **CCRM-REQ-F-118** (legacy interaction): The system shall save nothing until validated changes are explicitly confirmed. *As built today:* While the changes have errors (state 'E'), or are validated (state 'N') and the user presses any key other than PF5, the system shall save nothing and show the details again. Rules: CCRM-BR-132.
- **CCRM-REQ-F-119** (error handling): The system shall, when the card cannot be locked for the save, save nothing and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'. *As built today:* If validated changes (state 'N') are confirmed with PF5 and the card record cannot be read and locked for update by card number, then the system shall save nothing, set state 'L' and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'. Rules: CCRM-BR-133.
- **CCRM-REQ-F-120** (legacy interaction): The system shall, when the stored card's CVV, name, expiry date or status changed since it was fetched, save nothing, show the stored values and 'Record changed by some one else. Please review'. *As built today:* If validated changes are confirmed with PF5 but the stored card's CVV, name, expiry date or status no longer match the values originally fetched, then the system shall save nothing, refresh the shown values from the file, return to state 'S' and show 'Record changed by some one else. Please review'. Rules: CCRM-BR-134.
- **CCRM-REQ-F-121** (business rule): The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'. *As built today:* When validated changes are confirmed with PF5 and the stored record is unchanged, the system shall rewrite the card with the new name, active status and expiry date (year-month-day), keeping the card number, account and CVV. Rules: CCRM-BR-135.
- **CCRM-REQ-F-122** (business rule): The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'. *As built today:* When the card is rewritten, the system shall save the expiry day returned by the screen, which is the stored expiry day. Rules: CCRM-BR-131.
- **CCRM-REQ-F-123** (formatting): The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'. *As built today:* When the card rewrite succeeds, the system shall set state 'C' and show the details with the message 'Changes committed to database'. Rules: CCRM-BR-136.
- **CCRM-REQ-F-124** (error handling): The system shall, when the save fails, show 'Update of record failed' with 'Changes unsuccessful. Please try again'. *As built today:* If the card rewrite fails, then the system shall set state 'F' and show 'Update of record failed' with 'Changes unsuccessful. Please try again'. Rules: CCRM-BR-137.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-132 | Keep state when errors or unconfirmed | legacy interaction | WHEN the changes have errors (state 'E'), or are validated (state 'N') and the user presses any key other than PF5, THE card update screen SHALL save nothing and show the details again; PF5 is accepted only in state 'N' and is otherwise treated as Enter. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-133 | Save confirmed changes and record outcome | error handling | WHEN validated changes (state 'N') are confirmed with PF5 and the card record cannot be read and locked for update by card number, THE card update screen SHALL save nothing, set state 'L' and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-134 | Save confirmed changes and record outcome | legacy interaction | WHEN validated changes are confirmed with PF5 but the stored card's CVV, name, expiry date or status no longer match the values originally fetched, THE card update screen SHALL save nothing, refresh the shown values from the file, return to state 'S' and show 'Record changed by some one else. Please review'. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-135 | Save confirmed changes and record outcome | business rule | WHEN validated changes are confirmed with PF5 and the stored record is unchanged, THE card update screen SHALL rewrite the card with the new name, active status and expiry date (year-month-day), keeping the card number, account and CVV. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-131 | Stage entered expiry day verbatim | business rule | THE card update screen SHALL not let the user change the expiry day: it sends the stored day in a protected, hidden field and saves the day the screen returns, which is the stored day. | high | app/cbl/COCRDUPC.cbl:877-947, app/cbl/COCRDUPC.cbl:92-99, app/cbl/COCRDUPC.cbl:197-200, app/cbl/COCRDUPC.cbl:621-635 |
| CCRM-BR-136 | Save confirmed changes and record outcome | formatting | WHEN the card rewrite succeeds, THE card update screen SHALL set state 'C' and show the details with the message 'Changes committed to database'. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-137 | Save confirmed changes and record outcome | error handling | WHEN the card rewrite fails, THE card update screen SHALL set state 'F' and show 'Update of record failed' with 'Changes unsuccessful. Please try again'. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |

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

- SME-111: On the card update screen, the 'could not lock record' and 'update failed' messages exist in two versions, one plain and one that includes the internal file name. Which exact wording should the new system show? (Business analyst) On CCRM-BR-136.
- SME-112: After a card update is saved, should the user see the saved card details again, or should a new search start? (Product owner) On CCRM-BR-136.
- SME-113: Should users be able to edit the card's expiry day on the card update screen, and if so, how should it be validated? Today the day entered is written to the card without any check, but the screen always shows the stored day again and treats it as not editable. (Card operations business owner) On CCRM-BR-136, CCRM-BR-132.
- SME-114: When a card is updated, should its existing CVV (verification value) be kept unchanged? Today the update writes a new value that the user does not enter, which appears to be empty. If a new value is intended, where should it come from? (Card operations business owner) On CCRM-BR-136.
- SME-115: On the card update screen, when the update reaches a state the program does not recognise, it ends with code '0001' and the message 'UNEXPECTED DATA SCENARIO'. Should this be a stated requirement, and how should the user see it in the new system? (Business analyst) On CCRM-BR-132.
- SME-116: A failed card update is recorded with two different codes, 'L' and 'F'. Is there any business difference between them? (Business analyst) On CCRM-BR-132.
- SME-117: When checking for card changes, the update screen ignores upper and lower case, so changing only the case of the name on the card counts as no change. Should the new system keep this? (Card operations business owner) On CCRM-BR-132.
- SME-119: Is the card update flow (fetch, edit, validate, confirm with PF5, save, and the check that no one else changed the record in the meantime) correctly described by its rule, and is it top priority (P0)? (Mainframe application SME) On CCRM-BR-137.
- DEF-059: Is this intended? In 9200 the lock-failure message and outcome are set only when no message is already pending. If the user changed the fields back to the fetched values while in state 'N' and pressed PF5 ('No change detected...' is pending) and the lock then fails, the outcome falls to the default and is reported as 'Changes committed to database'. The 'C' branch of 2000-DECIDE-ACTION is also dead code. (Subject-matter expert) On CCRM-BR-136, CCRM-BR-132, CCRM-BR-133, CCRM-BR-137.

### Decision table gaps

None.
