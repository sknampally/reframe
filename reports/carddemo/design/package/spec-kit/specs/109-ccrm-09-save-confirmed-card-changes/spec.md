# Feature specification: Save confirmed card changes

**Feature:** CCRM-C09 · Credit Card Record Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C09)

As a staff user, I want to confirm validated card changes with F5 and have the card record rewritten safely, so that the card master data reflects the change without overwriting someone else's update.

Saves a card's validated changes to embossed name, active status and expiry month and year when staff confirm them, keeping the stored expiry day. It must never overwrite a change someone else made since the card was shown, must not lose the card's CVV, and must tell the user plainly when the save did not happen.

**Acceptance scenarios:**

1. **Given** state: changes validated, **when** the card update screen processes these inputs, **then** All fields protected; message 'Changes validated.Press F5 to save' (CCRM-C09-AC-01)
2. **Given** stored CVV: 123; change made: name only, **when** the card update processes these inputs, **then** The rewritten record does not carry CVV 123; the CVV comes from an empty field. (CCRM-C09-AC-02)
3. **Given** Embossed name when the card was fetched: JOHN SMITH; Embossed name stored on the card now (changed by another user): JOHN Q SMITH; Key pressed after 'Changes validated.Press F5 to save': F5, **when** the Card Update Save processes these inputs, **then** The card is not updated. The message 'Record changed by some one else. Please review' is shown, and the stored values become the original details again (CCRM-C09-AC-03)
4. **Given** Card status when fetched: Y; Card status stored now: N; Key pressed: F5, **when** the Card Update Save processes these inputs, **then** The card is not rewritten, and the details are shown again with the message 'Record changed by some one else. Please review' (CCRM-C09-AC-04)
5. **Given** Stored CVV, name, expiry date and status: same as when fetched; New embossed name: JANE SMITH; Key pressed: F5, **when** the Card Update Save processes these inputs, **then** The card is rewritten with the new values, and the message is 'Changes committed to database' (CCRM-C09-AC-05)
6. **Given** key pressed: F5; card record lock: fails, **when** the card update screen processes these inputs, **then** Screen shows 'Changes unsuccessful. Please try again' (CCRM-C09-AC-06)
7. **Given** key pressed: F5; card rewrite: fails after lock, **when** the card update screen processes these inputs, **then** Screen shows 'Changes unsuccessful. Please try again' (CCRM-C09-AC-07)
8. **Given** card file rewrite response: not NORMAL, **when** the card update processes these inputs, **then** The user sees 'Update of record failed' and 'Changes unsuccessful. Please try again'. (CCRM-C09-AC-08)
9. **Given** key pressed: F5; card record lock: fails, **when** the card update screen processes these inputs, **then** Account and card number editable; card fields protected; 'Changes unsuccessful. Please try again' (CCRM-C09-AC-09)
10. **Given** Validated changes for card 4111111111111111 (account 00000000011) are awaiting confirmation: name 'JANE DOE', status 'N', expiry month 05, year 2027; the card can be locked and nobody changed it since it was shown, **when** The user chooses Save, **then** The card is rewritten with card number 4111111111111111, account 00000000011, name 'JANE DOE', status 'N' and expiry date 2027-05-<stored day> (CCRM-C09-AC-10)
11. **Given** The stored expiry date is 2025-03-15 and the user changed the expiry month to 05 and year to 2027, **when** The confirmed changes are saved, **then** The stored expiry date becomes 2027-05-15 (CCRM-C09-AC-11)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C09-N-01**: The system shall lock the card's fields once changes are validated and after they are saved. (restates CCRM-REQ-F-100)
- **CCRM-C09-N-02**: The system shall save confirmed changes only if nobody else has changed the card since it was shown, storing the entered name, active status and expiry month and year with the stored expiry day. (restates CCRM-REQ-F-101, CCRM-REQ-F-102)
- **CCRM-C09-N-03**: The system shall keep the card's verification code unchanged when card changes are saved. (restates CCRM-REQ-F-103)
- **CCRM-C09-N-04**: The system shall, when the card changed since it was shown, save nothing, show the current stored values and tell the user 'Record changed by some one else. Please review'. (restates CCRM-REQ-F-104)
- **CCRM-C09-N-05**: The system shall, when the card cannot be locked or saved, tell the user 'Changes unsuccessful. Please try again' (with 'Update of record failed' when the save itself failed) and let them search for a card again. (restates CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107)

## Requirements

### Functional requirements

- **CCRM-REQ-F-100** (formatting): The system shall lock the card's fields once changes are validated and after they are saved. *As built today:* When validated changes await F5 confirmation (state 'N') or the changes have just been saved (state 'C'), the system shall protect all the account, card and card-detail fields. Rules: CCRM-BR-113.
- **CCRM-REQ-F-101** (business rule): The system shall save confirmed changes only if nobody else has changed the card since it was shown, storing the entered name, active status and expiry month and year with the stored expiry day. *As built today:* When the user confirms validated changes with F5, the card record could be locked, and nobody else changed it since it was shown, the system shall rewrite the card record with the card number and account number from the screen, the embossed name and active status as entered, and the expiry date as year-month-day. Rules: CCRM-BR-114.
- **CCRM-REQ-F-102** (business rule): The system shall save confirmed changes only if nobody else has changed the card since it was shown, storing the entered name, active status and expiry month and year with the stored expiry day. *As built today:* The system shall keep the stored expiry day when it builds the new expiry date, because the day is a hidden field that the user cannot change. Rules: CCRM-BR-115.
- **CCRM-REQ-F-103** (historical artifact): The system shall keep the card's verification code unchanged when card changes are saved. *As built today:* The system shall write the card verification code (CVV) from a working field that is never filled from the stored card, so the rewrite does not keep the card's existing CVV. Rules: CCRM-BR-116.
- **CCRM-REQ-F-104** (error handling): The system shall, when the card changed since it was shown, save nothing, show the current stored values and tell the user 'Record changed by some one else. Please review'. *As built today:* If any stored card value differs from the value originally fetched, then the system shall record 'Record changed by some one else. Please review', refresh the original details from the stored card, and stop without updating. Rules: CCRM-BR-117.
- **CCRM-REQ-F-105** (error handling): The system shall, when the card cannot be locked or saved, tell the user 'Changes unsuccessful. Please try again' (with 'Update of record failed' when the save itself failed) and let them search for a card again. *As built today:* If the user has confirmed changes with F5 and the card record could not be locked for update (state 'L') or the rewrite failed (state 'F'), then the system shall show the information message 'Changes unsuccessful. Please try again'. Rules: CCRM-BR-118.
- **CCRM-REQ-F-106** (error handling): The system shall, when the card cannot be locked or saved, tell the user 'Changes unsuccessful. Please try again' (with 'Update of record failed' when the save itself failed) and let them search for a card again. *As built today:* If the rewrite of the card record fails, then the system shall show the error 'Update of record failed' and the message 'Changes unsuccessful. Please try again'. Rules: CCRM-BR-119.
- **CCRM-REQ-F-107** (formatting): The system shall, when the card cannot be locked or saved, tell the user 'Changes unsuccessful. Please try again' (with 'Update of record failed' when the save itself failed) and let them search for a card again. *As built today:* When the save failed because the card could not be locked (state 'L') or the rewrite failed (state 'F'), the system shall let the user type the account and card number again and shall protect the card-detail fields. Rules: CCRM-BR-120.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-113 | Field editability by update stage | formatting | WHEN validated changes await F5 confirmation (state 'N') or the changes have just been saved (state 'C'), THE card update screen SHALL protect all the account, card and card-detail fields. | medium | app/cbl/COCRDUPC.cbl:1168-1208, app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:988-1001 |
| CCRM-BR-114 | Rewrite card with confirmed changes | business rule | WHEN the user confirms validated changes with F5, the card record could be locked, and nobody else changed it since it was shown, THE card update SHALL rewrite the card record with the card number and account number from the screen, the embossed name and active status as entered, and the expiry date as year-month-day. | high | app/cbl/COCRDUPC.cbl:1461-1475, app/cbl/COCRDUPC.cbl:1477-1492, app/cbl/COCRDUPC.cbl:1441-1457, app/cbl/COCRDUPC.cbl:621 |
| CCRM-BR-115 | Composition of the updated card record | business rule | THE card update SHALL keep the stored expiry day when it builds the new expiry date, because the day is a hidden field that the user cannot change. | high | app/cbl/COCRDUPC.cbl:1461-1475, app/cbl/COCRDUPC.cbl:1477-1492, app/cbl/COCRDUPC.cbl:1441-1457, app/cbl/COCRDUPC.cbl:621 |
| CCRM-BR-116 | Composition of the updated card record | historical artifact | THE card update SHALL write the card verification code (CVV) from a working field that is never filled from the stored card, so the rewrite does not keep the card's existing CVV. | high | app/cbl/COCRDUPC.cbl:1461-1475, app/cbl/COCRDUPC.cbl:1477-1492, app/cbl/COCRDUPC.cbl:1441-1457, app/cbl/COCRDUPC.cbl:621 |
| CCRM-BR-117 | Detect concurrent card changes | error handling | IF any stored card value differs from the value originally fetched, THEN THE Card Update Save SHALL record 'Record changed by some one else. Please review', refresh the original details from the stored card, and stop without updating | medium | app/cbl/COCRDUPC.cbl:1453-1457,1498-1501,1503-1511,1513-1519, app/cbl/COCRDUPC.cbl:1420-1523 |
| CCRM-BR-118 | Inform user the card update failed | error handling | WHEN the user has confirmed changes with F5 and the card record could not be locked for update (state 'L') or the rewrite failed (state 'F'), THE card update screen SHALL show the information message 'Changes unsuccessful. Please try again'. | medium | app/cbl/COCRDUPC.cbl:988-1001, app/cbl/COCRDUPC.cbl:1153-1156, app/cbl/COCRDUPC.cbl:170-171, app/cbl/COCRDUPC.cbl:531-541 |
| CCRM-BR-119 | Rewrite card with confirmed changes | error handling | WHEN the rewrite of the card record fails, THE card update SHALL show the error 'Update of record failed' and the message 'Changes unsuccessful. Please try again'. | high | app/cbl/COCRDUPC.cbl:1461-1475, app/cbl/COCRDUPC.cbl:1477-1492, app/cbl/COCRDUPC.cbl:1441-1457, app/cbl/COCRDUPC.cbl:621 |
| CCRM-BR-120 | Field editability by update stage | formatting | WHEN the save failed because the card could not be locked (state 'L') or the rewrite failed (state 'F'), THE card update screen SHALL let the user type the account and card number again and SHALL protect the card-detail fields. | medium | app/cbl/COCRDUPC.cbl:1168-1208, app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:988-1001 |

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

- SME-111: On the card update screen, the 'could not lock record' and 'update failed' messages exist in two versions, one plain and one that includes the internal file name. Which exact wording should the new system show? (Business analyst) On CCRM-BR-118.
- SME-112: After a card update is saved, should the user see the saved card details again, or should a new search start? (Product owner) On CCRM-BR-118.
- SME-113: Should users be able to edit the card's expiry day on the card update screen, and if so, how should it be validated? Today the day entered is written to the card without any check, but the screen always shows the stored day again and treats it as not editable. (Card operations business owner) On CCRM-BR-118.
- SME-114: When a card is updated, should its existing CVV (verification value) be kept unchanged? Today the update writes a new value that the user does not enter, which appears to be empty. If a new value is intended, where should it come from? (Card operations business owner) On CCRM-BR-118, CCRM-BR-116.
- DEF-004: Is this intended? The CVV written back comes from the new-details CVV field, which is only ever initialised and never filled. The CVV read from the card is copied only into the old-details field. So every successful update replaces the card's stored CVV with blank or zero content. (Subject-matter expert) On CCRM-BR-119, CCRM-BR-116.

### Decision table gaps

- Outcome of F5 confirmation: No rule states the message shown to the user after a successful save (state 'C').
