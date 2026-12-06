# Requirements: Save confirmed card changes (CCRM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Saves a card's validated changes to embossed name, active status and expiry month and year when staff confirm them, keeping the stored expiry day. It must never overwrite a change someone else made since the card was shown, must not lose the card's CVV, and must tell the user plainly when the save did not happen.

**User story:** As a staff user, I want to confirm validated card changes with F5 and have the card record rewritten safely, so that the card master data reflects the change without overwriting someone else's update.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C09-N-01**: The system shall lock the card's fields once changes are validated and after they are saved. (restates CCRM-REQ-F-100)
- **CCRM-C09-N-02**: The system shall save confirmed changes only if nobody else has changed the card since it was shown, storing the entered name, active status and expiry month and year with the stored expiry day. (restates CCRM-REQ-F-101, CCRM-REQ-F-102)
- **CCRM-C09-N-03**: The system shall keep the card's verification code unchanged when card changes are saved. (restates CCRM-REQ-F-103)
- **CCRM-C09-N-04**: The system shall, when the card changed since it was shown, save nothing, show the current stored values and tell the user 'Record changed by some one else. Please review'. (restates CCRM-REQ-F-104)
- **CCRM-C09-N-05**: The system shall, when the card cannot be locked or saved, tell the user 'Changes unsuccessful. Please try again' (with 'Update of record failed' when the save itself failed) and let them search for a card again. (restates CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107)

## Requirements

### Requirement 1: CCRM-REQ-F-100 (formatting)

**Business need (CCRM-C09-N-01):** The system shall lock the card's fields once changes are validated and after they are saved.

**As built today:** When validated changes await F5 confirmation (state 'N') or the changes have just been saved (state 'C'), the system shall protect all the account, card and card-detail fields.

#### Acceptance criteria

1. When validated changes await F5 confirmation (state 'N') or the changes have just been saved (state 'C'), the system shall protect all the account, card and card-detail fields. (rules CCRM-BR-113)
2. GIVEN state: changes validated WHEN the card update screen processes these inputs THEN All fields protected; message 'Changes validated.Press F5 to save' (CCRM-C09-AC-01; CCRM-BR-113) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CCRM-REQ-F-101 (business rule)

**Business need (CCRM-C09-N-02):** The system shall save confirmed changes only if nobody else has changed the card since it was shown, storing the entered name, active status and expiry month and year with the stored expiry day.

**As built today:** When the user confirms validated changes with F5, the card record could be locked, and nobody else changed it since it was shown, the system shall rewrite the card record with the card number and account number from the screen, the embossed name and active status as entered, and the expiry date as year-month-day.

#### Acceptance criteria

1. When the user confirms validated changes with F5, the card record could be locked, and nobody else changed it since it was shown, the system shall rewrite the card record with the card number and account number from the screen, the embossed name and active status as entered, and the expiry date as year-month-day. (rules CCRM-BR-114)
2. GIVEN Validated changes for card 4111111111111111 (account 00000000011) are awaiting confirmation: name 'JANE DOE', status 'N', expiry month 05, year 2027; the card can be locked and nobody changed it since it was shown WHEN The user chooses Save THEN The card is rewritten with card number 4111111111111111, account 00000000011, name 'JANE DOE', status 'N' and expiry date 2027-05-<stored day> (CCRM-C09-AC-10; CCRM-BR-114)

### Requirement 3: CCRM-REQ-F-102 (business rule)

**Business need (CCRM-C09-N-02):** The system shall save confirmed changes only if nobody else has changed the card since it was shown, storing the entered name, active status and expiry month and year with the stored expiry day.

**As built today:** The system shall keep the stored expiry day when it builds the new expiry date, because the day is a hidden field that the user cannot change.

#### Acceptance criteria

1. The system shall keep the stored expiry day when it builds the new expiry date, because the day is a hidden field that the user cannot change. (rules CCRM-BR-115)
2. GIVEN The stored expiry date is 2025-03-15 and the user changed the expiry month to 05 and year to 2027 WHEN The confirmed changes are saved THEN The stored expiry date becomes 2027-05-15 (CCRM-C09-AC-11; CCRM-BR-115)

### Requirement 4: CCRM-REQ-F-103 (historical artifact)

**Business need (CCRM-C09-N-03):** The system shall keep the card's verification code unchanged when card changes are saved.

**As built today:** The system shall write the card verification code (CVV) from a working field that is never filled from the stored card, so the rewrite does not keep the card's existing CVV.

#### Acceptance criteria

1. The system shall write the card verification code (CVV) from a working field that is never filled from the stored card, so the rewrite does not keep the card's existing CVV. (rules CCRM-BR-116)
2. GIVEN stored CVV: 123; change made: name only WHEN the card update processes these inputs THEN The rewritten record does not carry CVV 123; the CVV comes from an empty field. (CCRM-C09-AC-02; CCRM-BR-116)

### Requirement 5: CCRM-REQ-F-104 (error handling)

**Business need (CCRM-C09-N-04):** The system shall, when the card changed since it was shown, save nothing, show the current stored values and tell the user 'Record changed by some one else. Please review'.

**As built today:** If any stored card value differs from the value originally fetched, then the system shall record 'Record changed by some one else. Please review', refresh the original details from the stored card, and stop without updating.

#### Acceptance criteria

1. If any stored card value differs from the value originally fetched, then the system shall record 'Record changed by some one else. Please review', refresh the original details from the stored card, and stop without updating. (rules CCRM-BR-117)
2. GIVEN Embossed name when the card was fetched: JOHN SMITH; Embossed name stored on the card now (changed by another user): JOHN Q SMITH; Key pressed after 'Changes validated.Press F5 to save': F5 WHEN the Card Update Save processes these inputs THEN The card is not updated. The message 'Record changed by some one else. Please review' is shown, and the stored values become the original details again (CCRM-C09-AC-03; CCRM-BR-117)
3. GIVEN Card status when fetched: Y; Card status stored now: N; Key pressed: F5 WHEN the Card Update Save processes these inputs THEN The card is not rewritten, and the details are shown again with the message 'Record changed by some one else. Please review' (CCRM-C09-AC-04; CCRM-BR-117)
4. GIVEN Stored CVV, name, expiry date and status: same as when fetched; New embossed name: JANE SMITH; Key pressed: F5 WHEN the Card Update Save processes these inputs THEN The card is rewritten with the new values, and the message is 'Changes committed to database' (CCRM-C09-AC-05; CCRM-BR-117)

### Requirement 6: CCRM-REQ-F-105 (error handling)

**Business need (CCRM-C09-N-05):** The system shall, when the card cannot be locked or saved, tell the user 'Changes unsuccessful. Please try again' (with 'Update of record failed' when the save itself failed) and let them search for a card again.

**As built today:** If the user has confirmed changes with F5 and the card record could not be locked for update (state 'L') or the rewrite failed (state 'F'), then the system shall show the information message 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the user has confirmed changes with F5 and the card record could not be locked for update (state 'L') or the rewrite failed (state 'F'), then the system shall show the information message 'Changes unsuccessful. Please try again'. (rules CCRM-BR-118)
2. GIVEN key pressed: F5; card record lock: fails WHEN the card update screen processes these inputs THEN Screen shows 'Changes unsuccessful. Please try again' (CCRM-C09-AC-06; CCRM-BR-118) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN key pressed: F5; card rewrite: fails after lock WHEN the card update screen processes these inputs THEN Screen shows 'Changes unsuccessful. Please try again' (CCRM-C09-AC-07; CCRM-BR-118) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: CCRM-REQ-F-106 (error handling)

**Business need (CCRM-C09-N-05):** The system shall, when the card cannot be locked or saved, tell the user 'Changes unsuccessful. Please try again' (with 'Update of record failed' when the save itself failed) and let them search for a card again.

**As built today:** If the rewrite of the card record fails, then the system shall show the error 'Update of record failed' and the message 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the rewrite of the card record fails, then the system shall show the error 'Update of record failed' and the message 'Changes unsuccessful. Please try again'. (rules CCRM-BR-119)
2. GIVEN card file rewrite response: not NORMAL WHEN the card update processes these inputs THEN The user sees 'Update of record failed' and 'Changes unsuccessful. Please try again'. (CCRM-C09-AC-08; CCRM-BR-119)

### Requirement 8: CCRM-REQ-F-107 (formatting)

**Business need (CCRM-C09-N-05):** The system shall, when the card cannot be locked or saved, tell the user 'Changes unsuccessful. Please try again' (with 'Update of record failed' when the save itself failed) and let them search for a card again.

**As built today:** When the save failed because the card could not be locked (state 'L') or the rewrite failed (state 'F'), the system shall let the user type the account and card number again and shall protect the card-detail fields.

#### Acceptance criteria

1. When the save failed because the card could not be locked (state 'L') or the rewrite failed (state 'F'), the system shall let the user type the account and card number again and shall protect the card-detail fields. (rules CCRM-BR-120)
2. GIVEN key pressed: F5; card record lock: fails WHEN the card update screen processes these inputs THEN Account and card number editable; card fields protected; 'Changes unsuccessful. Please try again' (CCRM-C09-AC-09; CCRM-BR-120)
