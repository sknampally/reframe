# Requirements: Confirm and save account and customer changes (APPA-C19)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Saves validated account and customer changes together once the staff user confirms them, and tells them clearly whether the save worked. It must never save half an update: either both records change or neither does. It must never overwrite changes someone else made since the details were shown.

**User story:** As a staff user, I want to confirm validated changes with F5 and have them saved to both the account and customer records together, so that the profile is updated consistently and I know whether it worked.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C19-N-01**: The system shall save nothing until the user explicitly confirms validated changes, and shall keep asking with 'Changes validated.Press F5 to save' until they confirm, cancel or leave. (restates APPA-REQ-F-108)
- **APPA-C19-N-02**: The system shall, on confirmation, update the account and the customer together as one change and report 'Changes committed to database' when both are saved. (restates APPA-REQ-F-109, APPA-REQ-F-110)
- **APPA-C19-N-03**: The system shall save nothing when the account cannot be secured for update, reporting 'Could not lock account record for update' and 'Changes unsuccessful. Please try again'. (restates APPA-REQ-F-111)
- **APPA-C19-N-04**: The system shall save nothing when the customer cannot be secured for update, reporting 'Could not lock customer record for update'. (restates APPA-REQ-F-112)
- **APPA-C19-N-05**: The system shall save nothing when someone else has changed the account or customer since it was shown, report 'Record changed by some one else. Please review' and show the current details for editing again. (restates APPA-REQ-F-113)
- **APPA-C19-N-06**: The system shall leave both the account and the customer unchanged if either update fails, reporting 'Update of record failed' and 'Changes unsuccessful. Please try again'. (restates APPA-REQ-F-114, APPA-REQ-F-115)

## Requirements

### Requirement 1: APPA-REQ-F-108 (legacy interaction)

**Business need (APPA-C19-N-01):** The system shall save nothing until the user explicitly confirms validated changes, and shall keep asking with 'Changes validated.Press F5 to save' until they confirm, cancel or leave.

**As built today:** While changes are validated but not confirmed (state 'N'), when the user presses any key other than F5, F3 or F12, the system shall save nothing, keep state 'N' and show the details again with 'Changes validated.Press F5 to save'.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 2: APPA-REQ-F-109 (business rule)

**Business need (APPA-C19-N-02):** The system shall, on confirmation, update the account and the customer together as one change and report 'Changes committed to database' when both are saved.

**As built today:** While changes are validated and await confirmation (state 'N'), when the user presses F5, the system shall lock the account record, then the customer record, check neither was changed by someone else since it was shown, and then rewrite the account record followed by the customer record.

#### Acceptance criteria

1. While changes are validated and await confirmation (state 'N'), when the user presses F5, the system shall lock the account record, then the customer record, check neither was changed by someone else since it was shown, and then rewrite the account record followed by the customer record. (rules APPA-BR-139, APPA-BR-140)
2. GIVEN Update state: 'N'; Key pressed: F5; Account: 00000000042 WHEN the Account Update processes these inputs THEN Account 00000000042 and its customer are both rewritten with the new values (APPA-C19-AC-01; APPA-BR-139) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Screen state: 'N'; Key: F5; Account and customer records: locked and rewritten successfully WHEN the account update screen processes these inputs THEN State 'C'; message 'Changes committed to database'. (APPA-C19-AC-02; APPA-BR-140) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-110 (business rule)

**Business need (APPA-C19-N-02):** The system shall, on confirmation, update the account and the customer together as one change and report 'Changes committed to database' when both are saved.

**As built today:** When both records are rewritten successfully, the system shall set the state to saved ('C') and show 'Changes committed to database'.

#### Acceptance criteria

1. When both records are rewritten successfully, the system shall set the state to saved ('C') and show 'Changes committed to database'. (rules APPA-BR-141, APPA-BR-140)
2. GIVEN Screen state: 'N'; Key: F5; Account and customer records: locked and rewritten successfully WHEN the account update screen processes these inputs THEN State 'C'; message 'Changes committed to database'. (APPA-C19-AC-02; APPA-BR-140) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: F5; Both rewrites: succeed WHEN the Account Update processes these inputs THEN Information line shows 'Changes committed to database' (APPA-C19-AC-03; APPA-BR-141)

### Requirement 4: APPA-REQ-F-111 (error handling)

**Business need (APPA-C19-N-03):** The system shall save nothing when the account cannot be secured for update, reporting 'Could not lock account record for update' and 'Changes unsuccessful. Please try again'.

**As built today:** If the account record cannot be locked for update, then the system shall save nothing, show 'Could not lock account record for update' (unless another message is already pending), set the state to lock error ('L') and show 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the account record cannot be locked for update, then the system shall save nothing, show 'Could not lock account record for update' (unless another message is already pending), set the state to lock error ('L') and show 'Changes unsuccessful. Please try again'. (rules APPA-BR-142, APPA-BR-143)
2. GIVEN Key pressed: F5; Account record: held by another user WHEN the Account Update processes these inputs THEN Error 'Could not lock account record for update', information 'Changes unsuccessful. Please try again', nothing saved (APPA-C19-AC-04; APPA-BR-142)
3. GIVEN Screen state: 'N'; Key: F5; Account record: held by another user WHEN the account update screen processes these inputs THEN State 'L'; 'Changes unsuccessful. Please try again' and 'Could not lock account record for update'. (APPA-C19-AC-05; APPA-BR-143) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: APPA-REQ-F-112 (error handling)

**Business need (APPA-C19-N-04):** The system shall save nothing when the customer cannot be secured for update, reporting 'Could not lock customer record for update'.

**As built today:** If the account is locked but the customer record cannot be locked for update, then the system shall save nothing and show 'Could not lock customer record for update' (unless another message is already pending), yet set the state to saved ('C') and show 'Changes committed to database'.

#### Acceptance criteria

1. If the account is locked but the customer record cannot be locked for update, then the system shall save nothing and show 'Could not lock customer record for update' (unless another message is already pending), yet set the state to saved ('C') and show 'Changes committed to database'. (rules APPA-BR-144)
2. GIVEN Key pressed: F5; Customer record: held by another user WHEN the Account Update processes these inputs THEN Error 'Could not lock customer record for update' with information 'Changes committed to database'; neither record is changed (APPA-C19-AC-07; APPA-BR-144)

### Requirement 6: APPA-REQ-F-113 (business rule)

**Business need (APPA-C19-N-05):** The system shall save nothing when someone else has changed the account or customer since it was shown, report 'Record changed by some one else. Please review' and show the current details for editing again.

**As built today:** If, on a save requested with F5, the stored account or customer record differs from the values shown to the user, then the system shall save nothing, show 'Record changed by some one else. Please review' and return to showing the details for editing (state 'S').

#### Acceptance criteria

1. If, on a save requested with F5, the stored account or customer record differs from the values shown to the user, then the system shall save nothing, show 'Record changed by some one else. Please review' and return to showing the details for editing (state 'S'). (rules APPA-BR-145, APPA-BR-146)
2. GIVEN Key pressed: F5; Credit limit on file: changed from 5000.00 to 6000.00 by another user WHEN the Account Update processes these inputs THEN 'Record changed by some one else. Please review'; no update (APPA-C19-AC-08; APPA-BR-145)

### Requirement 7: APPA-REQ-F-114 (error handling)

**Business need (APPA-C19-N-06):** The system shall leave both the account and the customer unchanged if either update fails, reporting 'Update of record failed' and 'Changes unsuccessful. Please try again'.

**As built today:** If the rewrite of the account record fails, then the system shall not update the customer record, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the rewrite of the account record fails, then the system shall not update the customer record, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'. (rules APPA-BR-147, APPA-BR-143)
2. GIVEN Screen state: 'N'; Key: F5; Rewrite: fails WHEN the account update screen processes these inputs THEN State 'F'; 'Changes unsuccessful. Please try again' and 'Update of record failed'. (APPA-C19-AC-06; APPA-BR-143) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: F5; Account rewrite: fails WHEN the Account Update processes these inputs THEN 'Update of record failed', 'Changes unsuccessful. Please try again', customer not touched (APPA-C19-AC-09; APPA-BR-147)

### Requirement 8: APPA-REQ-F-115 (error handling)

**Business need (APPA-C19-N-06):** The system shall leave both the account and the customer unchanged if either update fails, reporting 'Update of record failed' and 'Changes unsuccessful. Please try again'.

**As built today:** If the account rewrite succeeds but the customer rewrite fails, then the system shall roll back the account update so neither record changes, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the account rewrite succeeds but the customer rewrite fails, then the system shall roll back the account update so neither record changes, show 'Update of record failed', set the state to update failed ('F') and show 'Changes unsuccessful. Please try again'. (rules APPA-BR-148)
2. GIVEN Account rewrite: succeeds; Customer rewrite: fails WHEN the Account Update processes these inputs THEN Account change rolled back; 'Update of record failed' and 'Changes unsuccessful. Please try again' (APPA-C19-AC-10; APPA-BR-148)
