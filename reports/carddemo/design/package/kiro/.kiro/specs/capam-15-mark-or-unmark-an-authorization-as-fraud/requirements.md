# Requirements: Mark or unmark an authorization as fraud (CAPAM-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Authorization operators mark a pending authorization as fraud, or remove the mark. The change is recorded, with today's date, both on the authorization and in the authorization fraud log for the account and customer. The two records must never disagree: if either update fails, nothing is changed and the operator is told.

**User story:** As an authorization operator, I want to mark a pending authorization as fraud or remove that mark, so that confirmed fraud is recorded against the card and the record shows its current fraud status.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C15-N-01**: The system shall let the operator toggle the selected authorization's fraud mark, so that confirmed fraud ('F') becomes removed ('R') and anything else (blank or 'R') becomes confirmed fraud ('F'), and then show the authorization again. (restates CAPAM-REQ-F-127, CAPAM-REQ-F-128, CAPAM-REQ-F-129)
- **CAPAM-C15-N-02**: The system shall record each fraud report or removal in the authorization fraud log, with the authorization details, the account and customer IDs, the action ('F' or 'R') and today's date. (restates CAPAM-REQ-F-130, CAPAM-REQ-F-133)
- **CAPAM-C15-N-03**: The system shall date each fraud report or removal with today's date, in month/day/year form with separators, on the authorization. (restates CAPAM-REQ-F-131)
- **CAPAM-C15-N-04**: The system shall identify each authorization in the fraud log by its card and its original authorization date and time. (restates CAPAM-REQ-F-132)
- **CAPAM-C15-N-05**: The system shall keep one fraud log entry per card and authorization time, and shall update its fraud flag and report date when the authorization is marked or unmarked again ('UPDT SUCCESS'). (restates CAPAM-REQ-F-134)
- **CAPAM-C15-N-06**: The system shall update the fraud log and the authorization together or not at all, and on any failure shall show the reason (the fraud log's error message, or ' System error while FRAUD Tagging, ROLLBACK\|\|' with the status code). (restates CAPAM-REQ-F-135, CAPAM-REQ-F-136, CAPAM-REQ-F-137, CAPAM-REQ-F-138, CAPAM-REQ-F-139)
- **CAPAM-C15-N-07**: The system shall confirm a successful toggle with 'AUTH MARKED FRAUD...' or 'AUTH FRAUD REMOVED...', and show the authorization's fraud status as 'F-<date>', 'R-<date>' or '-'. (restates CAPAM-REQ-F-140, CAPAM-REQ-F-141)

## Requirements

### Requirement 1: CAPAM-REQ-F-127 (business rule)

**Business need (CAPAM-C15-N-01):** The system shall let the operator toggle the selected authorization's fraud mark, so that confirmed fraud ('F') becomes removed ('R') and anything else (blank or 'R') becomes confirmed fraud ('F'), and then show the authorization again.

**As built today:** When the operator presses PF5 on the Authorization Detail screen, the system shall re-read the selected authorization, toggle its fraud mark and redisplay the screen.

#### Acceptance criteria

1. When the operator presses PF5 on the Authorization Detail screen, the system shall re-read the selected authorization, toggle its fraud mark and redisplay the screen. (rules CAPAM-BR-139)
2. GIVEN Key pressed: PF5 WHEN the Authorization Detail screen processes these inputs THEN The selected authorization's fraud mark is toggled and the detail screen is shown again. (CAPAM-C15-AC-01; CAPAM-BR-139) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CAPAM-REQ-F-128 (business rule)

**Business need (CAPAM-C15-N-01):** The system shall let the operator toggle the selected authorization's fraud mark, so that confirmed fraud ('F') becomes removed ('R') and anything else (blank or 'R') becomes confirmed fraud ('F'), and then show the authorization again.

**As built today:** When the fraud mark is toggled and the authorization's fraud flag is 'F' (fraud confirmed), the system shall set the flag to 'R' (fraud removed) and request the remove-fraud action 'R'.

#### Acceptance criteria

1. When the fraud mark is toggled and the authorization's fraud flag is 'F' (fraud confirmed), the system shall set the flag to 'R' (fraud removed) and request the remove-fraud action 'R'. (rules CAPAM-BR-140)
2. GIVEN Fraud flag: 'F' WHEN the Authorization Detail screen processes these inputs THEN The flag becomes 'R' and action 'R' is sent to the fraud program. (CAPAM-C15-AC-02; CAPAM-BR-140)

### Requirement 3: CAPAM-REQ-F-129 (business rule)

**Business need (CAPAM-C15-N-01):** The system shall let the operator toggle the selected authorization's fraud mark, so that confirmed fraud ('F') becomes removed ('R') and anything else (blank or 'R') becomes confirmed fraud ('F'), and then show the authorization again.

**As built today:** When the fraud mark is toggled and the authorization's fraud flag is anything other than 'F' (blank or 'R'), the system shall set the flag to 'F' (fraud confirmed) and request the report-fraud action 'F'.

#### Acceptance criteria

1. When the fraud mark is toggled and the authorization's fraud flag is anything other than 'F' (blank or 'R'), the system shall set the flag to 'F' (fraud confirmed) and request the report-fraud action 'F'. (rules CAPAM-BR-141)
2. GIVEN Fraud flag: blank WHEN the Authorization Detail screen processes these inputs THEN The flag becomes 'F' and action 'F' is sent to the fraud program. (CAPAM-C15-AC-03; CAPAM-BR-141)
3. GIVEN Fraud flag: 'R' WHEN the Authorization Detail screen processes these inputs THEN The flag becomes 'F' and action 'F' is sent to the fraud program. (CAPAM-C15-AC-04; CAPAM-BR-141)

### Requirement 4: CAPAM-REQ-F-130 (business rule)

**Business need (CAPAM-C15-N-02):** The system shall record each fraud report or removal in the authorization fraud log, with the authorization details, the account and customer IDs, the action ('F' or 'R') and today's date.

**As built today:** When the operator asks to toggle the fraud mark on an authorization, the system shall send the updated authorization detail, the account ID and customer ID from the session, and the action ('F' report fraud or 'R' remove fraud) to the fraud-processing program.

#### Acceptance criteria

1. When the operator asks to toggle the fraud mark on an authorization, the system shall send the updated authorization detail, the account ID and customer ID from the session, and the action ('F' report fraud or 'R' remove fraud) to the fraud-processing program. (rules CAPAM-BR-142)
2. GIVEN Account ID: 00000012345; Customer ID: 000000123; Fraud action: 'F' WHEN the Authorization Detail screen processes these inputs THEN The authorization, account 00000012345, customer 000000123 and action 'F' are passed to COPAUS2C. (CAPAM-C15-AC-05; CAPAM-BR-142)

### Requirement 5: CAPAM-REQ-F-131 (business rule)

**Business need (CAPAM-C15-N-03):** The system shall date each fraud report or removal with today's date, in month/day/year form with separators, on the authorization.

**As built today:** When an authorization is marked or unmarked as fraud, the system shall set the authorization's fraud report date to today's date in month/day/year form with separators and hand the authorization back so the screen can store and show it.

#### Acceptance criteria

1. When an authorization is marked or unmarked as fraud, the system shall set the authorization's fraud report date to today's date in month/day/year form with separators and hand the authorization back so the screen can store and show it. (rules CAPAM-BR-143)
2. GIVEN Today is 6 December 2026 and the selected authorization has no fraud report date WHEN The operator marks it as fraud THEN The authorization's fraud report date is set to '12/06/26' and is returned to the screen, which saves and shows it (CAPAM-C15-AC-10; CAPAM-BR-143)

### Requirement 6: CAPAM-REQ-F-132 (design note)

**Business need (CAPAM-C15-N-04):** The system shall identify each authorization in the fraud log by its card and its original authorization date and time.

**As built today:** The system shall derive the authorization timestamp for the fraud record from the original authorization date and the time computed as 999999999 minus the complemented time key.

#### Acceptance criteria

1. The system shall derive the authorization timestamp for the fraud record from the original authorization date and the time computed as 999999999 minus the complemented time key. (rules CAPAM-BR-144)
2. GIVEN An authorization with original date '261206' (YYMMDD) and complemented time key 857654321 WHEN Its fraud record is written THEN The record's authorization time is 999999999 - 857654321 = 142345678, i.e. 14:23:45.678 on authorization date 26-12-06 (CAPAM-C15-AC-11; CAPAM-BR-144)

### Requirement 7: CAPAM-REQ-F-133 (business rule)

**Business need (CAPAM-C15-N-02):** The system shall record each fraud report or removal in the authorization fraud log, with the authorization details, the account and customer IDs, the action ('F' or 'R') and today's date.

**As built today:** When no fraud row yet exists for the card and authorization time, the system shall add a row to the authorization fraud table with all authorization details, the fraud action as the fraud flag, the account and customer IDs and today's date, and return status 'S' with message 'ADD SUCCESS'.

#### Acceptance criteria

1. When no fraud row yet exists for the card and authorization time, the system shall add a row to the authorization fraud table with all authorization details, the fraud action as the fraud flag, the account and customer IDs and today's date, and return status 'S' with message 'ADD SUCCESS'. (rules CAPAM-BR-145)
2. GIVEN No fraud log entry exists for card 4111111111111111 and the selected authorization's time WHEN The operator marks the authorization as fraud THEN One entry is added with the authorization's details, fraud flag 'F', the session's account and customer IDs and today's date, and the result is status 'S' with message 'ADD SUCCESS' (CAPAM-C15-AC-12; CAPAM-BR-145)

### Requirement 8: CAPAM-REQ-F-134 (business rule)

**Business need (CAPAM-C15-N-05):** The system shall keep one fraud log entry per card and authorization time, and shall update its fraud flag and report date when the authorization is marked or unmarked again ('UPDT SUCCESS').

**As built today:** When a fraud row already exists for the same card and authorization time (the add is refused as a duplicate), the system shall instead update that row's fraud flag to the new action and its report date to today, and return status 'S' with message 'UPDT SUCCESS'.

#### Acceptance criteria

1. When a fraud row already exists for the same card and authorization time (the add is refused as a duplicate), the system shall instead update that row's fraud flag to the new action and its report date to today, and return status 'S' with message 'UPDT SUCCESS'. (rules CAPAM-BR-146)
2. GIVEN A fraud log entry with flag 'F' already exists for the card and authorization time WHEN The operator removes the fraud mark THEN No second entry is added; the existing entry's flag becomes 'R' and its report date today, and the result is status 'S' with message 'UPDT SUCCESS' (CAPAM-C15-AC-13; CAPAM-BR-146)

### Requirement 9: CAPAM-REQ-F-135 (error handling)

**Business need (CAPAM-C15-N-06):** The system shall update the fraud log and the authorization together or not at all, and on any failure shall show the reason (the fraud log's error message, or ' System error while FRAUD Tagging, ROLLBACK\|\|' with the status code).

**As built today:** If adding the fraud row fails for any reason other than a duplicate, or the update of an existing row fails, then the system shall return status 'F' with the message ' SYSTEM ERROR DB2: CODE:' (add) or ' UPDT ERROR DB2: CODE:' (update) followed by the database code and state.

#### Acceptance criteria

1. If adding the fraud row fails for any reason other than a duplicate, or the update of an existing row fails, then the system shall return status 'F' with the message ' SYSTEM ERROR DB2: CODE:' (add) or ' UPDT ERROR DB2: CODE:' (update) followed by the database code and state. (rules CAPAM-BR-147)
2. GIVEN No fraud log entry exists for the authorization and adding one fails for a reason other than a duplicate WHEN The operator marks the authorization as fraud THEN The result is status 'F' with message ' SYSTEM ERROR DB2: CODE:' followed by the database code and state, and the change is rolled back (CAPAM-C15-AC-14; CAPAM-BR-147)
3. GIVEN A fraud log entry exists for the authorization and updating it fails WHEN The operator toggles the fraud mark THEN The result is status 'F' with message ' UPDT ERROR DB2: CODE:' followed by the database code and state, and the change is rolled back (CAPAM-C15-AC-15; CAPAM-BR-147)

### Requirement 10: CAPAM-REQ-F-136 (business rule)

**Business need (CAPAM-C15-N-06):** The system shall update the fraud log and the authorization together or not at all, and on any failure shall show the reason (the fraud log's error message, or ' System error while FRAUD Tagging, ROLLBACK\|\|' with the status code).

**As built today:** When the fraud-processing program completes normally and reports success ('S'), the system shall replace the pending authorization detail with the record it returned, carrying the new fraud flag and a fraud report date of today, and commit the change together with the fraud program's update.

#### Acceptance criteria

1. When the fraud-processing program completes normally and reports success ('S'), the system shall replace the pending authorization detail with the record it returned, carrying the new fraud flag and a fraud report date of today, and commit the change together with the fraud program's update. (rules CAPAM-BR-148)
2. GIVEN Fraud program status: 'S'; New fraud flag: 'F'; Today: 12/05/26 WHEN the Authorization Detail screen processes these inputs THEN The authorization detail is saved with fraud flag 'F' and report date 12/05/26, and the change is committed. (CAPAM-C15-AC-06; CAPAM-BR-148)

### Requirement 11: CAPAM-REQ-F-137 (error handling)

**Business need (CAPAM-C15-N-06):** The system shall update the fraud log and the authorization together or not at all, and on any failure shall show the reason (the fraud log's error message, or ' System error while FRAUD Tagging, ROLLBACK\|\|' with the status code).

**As built today:** If the fraud-processing program reports failure ('F'), then the system shall show the message the fraud program returned and roll back all changes of the unit of work.

#### Acceptance criteria

1. If the fraud-processing program reports failure ('F'), then the system shall show the message the fraud program returned and roll back all changes of the unit of work. (rules CAPAM-BR-149, CAPAM-BR-147)
2. GIVEN Recording the fraud action reports failure 'F' with message ' SYSTEM ERROR DB2: CODE:' and its code WHEN The operator toggles the fraud mark THEN That message is shown, and neither the authorization's fraud flag and date nor the fraud log is changed (CAPAM-C15-AC-16; CAPAM-BR-149, CAPAM-BR-147)

### Requirement 12: CAPAM-REQ-F-138 (error handling)

**Business need (CAPAM-C15-N-06):** The system shall update the fraud log and the authorization together or not at all, and on any failure shall show the reason (the fraud log's error message, or ' System error while FRAUD Tagging, ROLLBACK\|\|' with the status code).

**As built today:** If the call to the fraud-processing program itself does not complete normally, then the system shall roll back all changes of the unit of work without showing a message.

#### Acceptance criteria

1. If the call to the fraud-processing program itself does not complete normally, then the system shall roll back all changes of the unit of work without showing a message. (rules CAPAM-BR-150)
2. GIVEN Call to COPAUS2C: fails (program not available) WHEN the Authorization Detail screen processes these inputs THEN The changes are rolled back, the authorization is left unchanged and no message is shown. (CAPAM-C15-AC-07; CAPAM-BR-150)

### Requirement 13: CAPAM-REQ-F-139 (error handling)

**Business need (CAPAM-C15-N-06):** The system shall update the fraud log and the authorization together or not at all, and on any failure shall show the reason (the fraud log's error message, or ' System error while FRAUD Tagging, ROLLBACK\|\|' with the status code).

**As built today:** If saving the updated authorization detail fails, then the system shall roll back all changes and show ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code, with the authorization details left blank.

#### Acceptance criteria

1. If saving the updated authorization detail fails, then the system shall roll back all changes and show ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code, with the authorization details left blank. (rules CAPAM-BR-151)
2. GIVEN The fraud log update succeeds but saving the updated authorization fails WHEN The operator toggles the fraud mark THEN All changes, including the fraud log entry, are rolled back, the message ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the status code is shown, and the authorization details are left blank (CAPAM-C15-AC-17; CAPAM-BR-151)

### Requirement 14: CAPAM-REQ-F-140 (formatting)

**Business need (CAPAM-C15-N-07):** The system shall confirm a successful toggle with 'AUTH MARKED FRAUD...' or 'AUTH FRAUD REMOVED...', and show the authorization's fraud status as 'F-<date>', 'R-<date>' or '-'.

**As built today:** When the authorization detail has been saved after a fraud toggle, the system shall show 'AUTH FRAUD REMOVED...' if the fraud flag is now 'R', and 'AUTH MARKED FRAUD...' otherwise.

#### Acceptance criteria

1. When the authorization detail has been saved after a fraud toggle, the system shall show 'AUTH FRAUD REMOVED...' if the fraud flag is now 'R', and 'AUTH MARKED FRAUD...' otherwise. (rules CAPAM-BR-152)
2. GIVEN New fraud flag: 'R' WHEN the Authorization Detail screen processes these inputs THEN The message 'AUTH FRAUD REMOVED...' is shown. (CAPAM-C15-AC-08; CAPAM-BR-152)
3. GIVEN New fraud flag: 'F' WHEN the Authorization Detail screen processes these inputs THEN The message 'AUTH MARKED FRAUD...' is shown. (CAPAM-C15-AC-09; CAPAM-BR-152)

### Requirement 15: CAPAM-REQ-F-141 (formatting)

**Business need (CAPAM-C15-N-07):** The system shall confirm a successful toggle with 'AUTH MARKED FRAUD...' or 'AUTH FRAUD REMOVED...', and show the authorization's fraud status as 'F-<date>', 'R-<date>' or '-'.

**As built today:** When a fraud toggle has been processed, the system shall redisplay the same authorization, showing its fraud flag and report date as 'F-<date>' or 'R-<date>', or '-' when it has no fraud flag.

#### Acceptance criteria

1. When a fraud toggle has been processed, the system shall redisplay the same authorization, showing its fraud flag and report date as 'F-<date>' or 'R-<date>', or '-' when it has no fraud flag. (rules CAPAM-BR-153)
2. GIVEN Today is 6 December 2026 and the operator has just marked the authorization as fraud WHEN The toggle has been processed THEN The same authorization is shown with fraud status 'F-12/06/26' (CAPAM-C15-AC-18; CAPAM-BR-153)
3. GIVEN The authorization has no fraud flag after the toggle was processed (it was rolled back) WHEN The same authorization is shown THEN Its fraud status is shown as '-' (CAPAM-C15-AC-19; CAPAM-BR-153)
