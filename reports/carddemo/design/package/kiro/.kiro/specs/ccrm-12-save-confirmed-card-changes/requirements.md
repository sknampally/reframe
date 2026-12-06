# Requirements: Save confirmed card changes (CCRM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Credit Card Record Management · runs as online · risk medium

## Introduction

Saves validated card changes only when staff confirm them and only if nobody else changed the card meanwhile, and tells them whether the save worked. It must never save unconfirmed or invalid changes, never overwrite someone else's change, and must keep the card number, account, CVV and stored expiry day.

**User story:** As a staff member, I want to confirm validated changes with PF5 and have them saved only if nobody else changed the card meanwhile, so that card records are updated safely and I know whether the save worked.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C12-N-01**: The system shall save nothing until validated changes are explicitly confirmed. (restates CCRM-REQ-F-118)
- **CCRM-C12-N-02**: The system shall, when the card cannot be locked for the save, save nothing and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'. (restates CCRM-REQ-F-119)
- **CCRM-C12-N-03**: The system shall, when the stored card's CVV, name, expiry date or status changed since it was fetched, save nothing, show the stored values and 'Record changed by some one else. Please review'. (restates CCRM-REQ-F-120)
- **CCRM-C12-N-04**: The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'. (restates CCRM-REQ-F-121, CCRM-REQ-F-122, CCRM-REQ-F-123)
- **CCRM-C12-N-05**: The system shall, when the save fails, show 'Update of record failed' with 'Changes unsuccessful. Please try again'. (restates CCRM-REQ-F-124)

## Requirements

### Requirement 1: CCRM-REQ-F-118 (legacy interaction)

**Business need (CCRM-C12-N-01):** The system shall save nothing until validated changes are explicitly confirmed.

**As built today:** While the changes have errors (state 'E'), or are validated (state 'N') and the user presses any key other than PF5, the system shall save nothing and show the details again.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 2: CCRM-REQ-F-119 (error handling)

**Business need (CCRM-C12-N-02):** The system shall, when the card cannot be locked for the save, save nothing and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'.

**As built today:** If validated changes (state 'N') are confirmed with PF5 and the card record cannot be read and locked for update by card number, then the system shall save nothing, set state 'L' and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If validated changes (state 'N') are confirmed with PF5 and the card record cannot be read and locked for update by card number, then the system shall save nothing, set state 'L' and show 'Could not lock record for update' with 'Changes unsuccessful. Please try again'. (rules CCRM-BR-133)
2. GIVEN Screen state: N; Key: PF5; Card record: held by another user WHEN the card update screen processes these inputs THEN 'Could not lock record for update' and 'Changes unsuccessful. Please try again' (CCRM-C12-AC-01; CCRM-BR-133) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CCRM-REQ-F-120 (legacy interaction)

**Business need (CCRM-C12-N-03):** The system shall, when the stored card's CVV, name, expiry date or status changed since it was fetched, save nothing, show the stored values and 'Record changed by some one else. Please review'.

**As built today:** If validated changes are confirmed with PF5 but the stored card's CVV, name, expiry date or status no longer match the values originally fetched, then the system shall save nothing, refresh the shown values from the file, return to state 'S' and show 'Record changed by some one else. Please review'.

#### Acceptance criteria

1. If validated changes are confirmed with PF5 but the stored card's CVV, name, expiry date or status no longer match the values originally fetched, then the system shall save nothing, refresh the shown values from the file, return to state 'S' and show 'Record changed by some one else. Please review'. (rules CCRM-BR-134)
2. GIVEN Card 4111111111111111 was fetched with status 'Y', the user's changes were validated, and another user has since changed the stored status to 'N' WHEN The user confirms the changes with Save THEN Nothing is saved, the shown values are refreshed from the stored card (status 'N'), the card is shown for editing again (state 'S') and 'Record changed by some one else. Please review' is shown (CCRM-C12-AC-06; CCRM-BR-134)

### Requirement 4: CCRM-REQ-F-121 (business rule)

**Business need (CCRM-C12-N-04):** The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'.

**As built today:** When validated changes are confirmed with PF5 and the stored record is unchanged, the system shall rewrite the card with the new name, active status and expiry date (year-month-day), keeping the card number, account and CVV.

#### Acceptance criteria

1. When validated changes are confirmed with PF5 and the stored record is unchanged, the system shall rewrite the card with the new name, active status and expiry date (year-month-day), keeping the card number, account and CVV. (rules CCRM-BR-135)
2. GIVEN New name: JANE SMITH; New expiry: 2028-12-31; New status: Y WHEN the card update screen processes these inputs THEN The card record holds JANE SMITH, 2028-12-31, Y (CCRM-C12-AC-02; CCRM-BR-135) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CCRM-REQ-F-122 (business rule)

**Business need (CCRM-C12-N-04):** The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'.

**As built today:** When the card is rewritten, the system shall save the expiry day returned by the screen, which is the stored expiry day.

#### Acceptance criteria

1. When the card is rewritten, the system shall save the expiry day returned by the screen, which is the stored expiry day. (rules CCRM-BR-131)
2. GIVEN Stored expiry date: 2030-06-15; New expiry month: 09; New expiry year: 2031 WHEN the card update screen processes these inputs THEN Card saved with expiry date 2031-09-15 (CCRM-C12-AC-03; CCRM-BR-131)

### Requirement 6: CCRM-REQ-F-123 (formatting)

**Business need (CCRM-C12-N-04):** The system shall save the new name, active status and expiry month and year, keeping the card number, account, CVV and stored expiry day, and confirm with 'Changes committed to database'.

**As built today:** When the card rewrite succeeds, the system shall set state 'C' and show the details with the message 'Changes committed to database'.

#### Acceptance criteria

1. When the card rewrite succeeds, the system shall set state 'C' and show the details with the message 'Changes committed to database'. (rules CCRM-BR-136)
2. GIVEN Rewrite result: normal WHEN the card update screen processes these inputs THEN 'Changes committed to database' (CCRM-C12-AC-04; CCRM-BR-136)

### Requirement 7: CCRM-REQ-F-124 (error handling)

**Business need (CCRM-C12-N-05):** The system shall, when the save fails, show 'Update of record failed' with 'Changes unsuccessful. Please try again'.

**As built today:** If the card rewrite fails, then the system shall set state 'F' and show 'Update of record failed' with 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the card rewrite fails, then the system shall set state 'F' and show 'Update of record failed' with 'Changes unsuccessful. Please try again'. (rules CCRM-BR-137)
2. GIVEN Rewrite result: error WHEN the card update screen processes these inputs THEN 'Update of record failed' and 'Changes unsuccessful. Please try again' (CCRM-C12-AC-05; CCRM-BR-137)
