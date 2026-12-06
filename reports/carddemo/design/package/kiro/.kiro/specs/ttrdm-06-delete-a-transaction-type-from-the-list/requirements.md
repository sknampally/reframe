# Requirements: Delete a transaction type from the list (TTRDM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

An administrator marks one transaction type on the list for deletion and confirms it, and the type is removed from the reference data. A delete must never happen without confirmation for the same row and filters. A type that other records still depend on must never be deleted.

**User story:** As an administrator, I want to mark a listed transaction type for deletion and confirm it with F10, so that obsolete transaction types are removed from the reference data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C06-N-01**: The system shall delete a transaction type from the list only after the administrator marks exactly one row 'D' and then confirms with nothing changed since the request 'Delete HIGHLIGHTED row ? Press F10 to confirm'; any other confirmation deletes nothing. (restates TTRDM-REQ-F-068, TTRDM-REQ-F-069, TTRDM-REQ-F-070)
- **TTRDM-C06-N-02**: The system shall remove the confirmed transaction type, show 'HIGHLIGHTED row deleted.Hit Enter to continue', and start the list again from the first page. (restates TTRDM-REQ-F-071, TTRDM-REQ-F-072)
- **TTRDM-C06-N-03**: The system shall delete nothing when the delete fails, showing 'Please delete associated child records first:' with the details (and keeping the delete pending) when other records still refer to the type, or 'Delete failed with message:' with the details for any other failure. (restates TTRDM-REQ-F-073, TTRDM-REQ-F-074)

## Requirements

### Requirement 1: TTRDM-REQ-F-068 (business rule)

**Business need (TTRDM-C06-N-01):** The system shall delete a transaction type from the list only after the administrator marks exactly one row 'D' and then confirms with nothing changed since the request 'Delete HIGHLIGHTED row ? Press F10 to confirm'; any other confirmation deletes nothing.

**As built today:** When the user marks exactly one listed transaction type with 'D' and presses Enter, the system shall redisplay the current page with that row highlighted and the delete held pending confirmation, without deleting anything.

#### Acceptance criteria

1. When the user marks exactly one listed transaction type with 'D' and presses Enter, the system shall redisplay the current page with that row highlighted and the delete held pending confirmation, without deleting anything. (rules TTRDM-BR-076)
2. GIVEN Row 3 type code: 07; Row 3 action: D; Key: Enter WHEN the Transaction Type List screen processes these inputs THEN Row 3 is highlighted, type 07 is still in the table, and the delete waits for F10. (TTRDM-C06-AC-01; TTRDM-BR-076) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TTRDM-REQ-F-069 (formatting)

**Business need (TTRDM-C06-N-01):** The system shall delete a transaction type from the list only after the administrator marks exactly one row 'D' and then confirms with nothing changed since the request 'Delete HIGHLIGHTED row ? Press F10 to confirm'; any other confirmation deletes nothing.

**As built today:** When a single delete has just been marked with Enter and the search filters are unchanged, the system shall show the message 'Delete HIGHLIGHTED row ? Press F10 to confirm', unless another message has already been set.

#### Acceptance criteria

1. When a single delete has just been marked with Enter and the search filters are unchanged, the system shall show the message 'Delete HIGHLIGHTED row ? Press F10 to confirm', unless another message has already been set. (rules TTRDM-BR-077)
2. GIVEN Row 3 action: D; Filters: unchanged; Key: Enter WHEN the Transaction Type List screen processes these inputs THEN Message 'Delete HIGHLIGHTED row ? Press F10 to confirm' is shown. (TTRDM-C06-AC-02; TTRDM-BR-077) *Legacy interaction: Enter, F10. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-070 (business rule)

**Business need (TTRDM-C06-N-01):** The system shall delete a transaction type from the list only after the administrator marks exactly one row 'D' and then confirms with nothing changed since the request 'Delete HIGHLIGHTED row ? Press F10 to confirm'; any other confirmation deletes nothing.

**As built today:** If the user presses F10 but no delete is pending, or the type filter, description filter or selected row has changed since the delete was marked, then the system shall treat the key as Enter and shall not delete anything.

#### Acceptance criteria

1. If the user presses F10 but no delete is pending, or the type filter, description filter or selected row has changed since the delete was marked, then the system shall treat the key as Enter and shall not delete anything. (rules TTRDM-BR-078)
2. GIVEN Pending delete: type 07 on row 3; Type filter: changed to 05; Key: F10 WHEN the Transaction Type List screen processes these inputs THEN Nothing is deleted; the screen is processed as if Enter was pressed. (TTRDM-C06-AC-03; TTRDM-BR-078) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Pending delete: none; Key: F10 WHEN the Transaction Type List screen processes these inputs THEN Treated as Enter; nothing is deleted. (TTRDM-C06-AC-04; TTRDM-BR-078) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TTRDM-REQ-F-071 (business rule)

**Business need (TTRDM-C06-N-02):** The system shall remove the confirmed transaction type, show 'HIGHLIGHTED row deleted.Hit Enter to continue', and start the list again from the first page.

**As built today:** When the user presses F10 to confirm a pending delete, the system shall delete the selected transaction type from the transaction type table (CARDDEMO.TRANSACTION_TYPE), commit the change, and show 'HIGHLIGHTED row deleted.Hit Enter to continue'.

#### Acceptance criteria

1. When the user presses F10 to confirm a pending delete, the system shall delete the selected transaction type from the transaction type table (CARDDEMO.TRANSACTION_TYPE), commit the change, and show 'HIGHLIGHTED row deleted.Hit Enter to continue'. (rules TTRDM-BR-079)
2. GIVEN Pending delete: type 07; Key: F10 WHEN the Transaction Type List screen processes these inputs THEN Type 07 is removed and committed; message 'HIGHLIGHTED row deleted.Hit Enter to continue' is shown. (TTRDM-C06-AC-05; TTRDM-BR-079) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: TTRDM-REQ-F-072 (design note)

**Business need (TTRDM-C06-N-02):** The system shall remove the confirmed transaction type, show 'HIGHLIGHTED row deleted.Hit Enter to continue', and start the list again from the first page.

**As built today:** When a confirmed delete succeeds, the system shall clear its paging and selection state so that the next key press starts again from the first page.

#### Acceptance criteria

1. When a confirmed delete succeeds, the system shall clear its paging and selection state so that the next key press starts again from the first page. (rules TTRDM-BR-080)
2. GIVEN Page: 2; Delete of type 12: succeeded; Next key: Enter WHEN the Transaction Type List screen processes these inputs THEN The list is shown again from page 1. (TTRDM-C06-AC-06; TTRDM-BR-080) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: TTRDM-REQ-F-073 (error handling)

**Business need (TTRDM-C06-N-03):** The system shall delete nothing when the delete fails, showing 'Please delete associated child records first:' with the details (and keeping the delete pending) when other records still refer to the type, or 'Delete failed with message:' with the details for any other failure.

**As built today:** If the database refuses a confirmed delete because other records still refer to the transaction type, then the system shall show 'Please delete associated child records first:' with the database error details, delete nothing, and keep the delete pending.

#### Acceptance criteria

1. If the database refuses a confirmed delete because other records still refer to the transaction type, then the system shall show 'Please delete associated child records first:' with the database error details, delete nothing, and keep the delete pending. (rules TTRDM-BR-081)
2. GIVEN Pending delete: type 01, still used by transaction category records; Key: F10 WHEN the Transaction Type List screen processes these inputs THEN Type 01 is kept; message starts 'Please delete associated child records first:'. (TTRDM-C06-AC-07; TTRDM-BR-081)

### Requirement 7: TTRDM-REQ-F-074 (error handling)

**Business need (TTRDM-C06-N-03):** The system shall delete nothing when the delete fails, showing 'Please delete associated child records first:' with the details (and keeping the delete pending) when other records still refer to the type, or 'Delete failed with message:' with the details for any other failure.

**As built today:** If a confirmed delete fails for any other database reason, then the system shall show 'Delete failed with message:' with the database error details and shall not report the row as deleted.

#### Acceptance criteria

1. If a confirmed delete fails for any other database reason, then the system shall show 'Delete failed with message:' with the database error details and shall not report the row as deleted. (rules TTRDM-BR-082)
2. GIVEN Pending delete: type 07; Database result: row already removed by another user or other error; Key: F10 WHEN the Transaction Type List screen processes these inputs THEN Message starts 'Delete failed with message:'; no success message. (TTRDM-C06-AC-08; TTRDM-BR-082)
