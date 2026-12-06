# Mark or unmark an authorization as fraud (CAPAM-C15)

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

## Screens and components

### Authorization details (S-AUTH-DETAIL)

Review one pending authorization (card, amount, response and reason, merchant, fraud status), mark or unmark it as fraud, and step to the account's next authorization.

Prototype: `ui-reference/index.html#/S-AUTH-DETAIL`. Replaces the legacy screens COPAU1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Mark as fraud / Remove fraud mark | button | Label follows the current status; asks to confirm first |  |  | CAPAM-REQ-F-128, CAPAM-REQ-F-129 |
| Confirm fraud change | dialog | Says whether the authorization will be marked or unmarked; Confirm / Cancel |  |  |  |
| Fraud change result | message | Success (e.g. 'AUTH FRAUD REMOVED...') or the failure; on failure nothing is changed |  |  | CAPAM-REQ-F-137, CAPAM-REQ-F-140 |

Also in its journeys, with nothing of this capability: Pending authorizations (S-PENDING-AUTHS).

## Data models

#### AUTHFRDS

Table of COPAUS2C. Source: `app/app-authorization-ims-db2-mq/ddl/AUTHFRDS.ddl`.

Table `AUTHFRDS`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD_NUM | primary | CHAR(16) NOT NULL | text, 16 characters | string | VARCHAR(16) |  |
| AUTH_TS | primary | TIMESTAMP NOT NULL | date and time |  |  |  |
| AUTH_TYPE |  | CHAR(4) | text, 4 characters | string | VARCHAR(4) |  |
| CARD_EXPIRY_DATE |  | CHAR(4) | text, 4 characters | string | VARCHAR(4) |  |
| MESSAGE_TYPE |  | CHAR(6) | text, 6 characters | string | VARCHAR(6) |  |
| MESSAGE_SOURCE |  | CHAR(6) | text, 6 characters | string | VARCHAR(6) |  |
| AUTH_ID_CODE |  | CHAR(6) | text, 6 characters | string | VARCHAR(6) |  |
| AUTH_RESP_CODE |  | CHAR(2) | text, 2 characters | string | VARCHAR(2) |  |
| AUTH_RESP_REASON |  | CHAR(4) | text, 4 characters | string | VARCHAR(4) |  |
| PROCESSING_CODE |  | CHAR(6) | text, 6 characters | string | VARCHAR(6) |  |
| TRANSACTION_AMT |  | DECIMAL(12,2) | decimal, 10 integer and 2 fraction digits | decimal | NUMERIC(12,2) |  |
| APPROVED_AMT |  | DECIMAL(12,2) | decimal, 10 integer and 2 fraction digits | decimal | NUMERIC(12,2) |  |
| MERCHANT_CATAGORY_CODE |  | CHAR(4) | text, 4 characters | string | VARCHAR(4) |  |
| ACQR_COUNTRY_CODE |  | CHAR(3) | text, 3 characters | string | VARCHAR(3) |  |
| POS_ENTRY_MODE |  | SMALLINT | integer, 5 digits | int | INTEGER |  |
| MERCHANT_ID |  | CHAR(15) | text, 15 characters | string | VARCHAR(15) |  |
| MERCHANT_NAME |  | VARCHAR(22) | text, 22 characters | string | VARCHAR(22) |  |
| MERCHANT_CITY |  | CHAR(13) | text, 13 characters | string | VARCHAR(13) |  |
| MERCHANT_STATE |  | CHAR(02) | text, 2 characters | string | VARCHAR(2) |  |
| MERCHANT_ZIP |  | CHAR(09) | text, 9 characters | string | VARCHAR(9) |  |
| TRANSACTION_ID |  | CHAR(15) | text, 15 characters | string | VARCHAR(15) |  |
| MATCH_STATUS |  | CHAR(1) | text, 1 characters | string | VARCHAR(1) |  |
| AUTH_FRAUD |  | CHAR(1) | text, 1 characters | string | VARCHAR(1) |  |
| FRAUD_RPT_DATE |  | DATE | date |  |  |  |
| ACCT_ID |  | DECIMAL(11) | integer, 11 digits | long | BIGINT |  |
| CUST_ID |  | DECIMAL(9) | integer, 9 digits | int | INTEGER |  |

Host variables: copybook AUTHFRDS, declared as the table is.

- CIPAUDTY (working storage of COPAUS1C, COPAUS2C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS1C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS1C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS1C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS1C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-139 | Toggle fraud mark on PF5 | business rule | WHEN the operator presses PF5 on the Authorization Detail screen, THE Authorization Detail screen SHALL re-read the selected authorization, toggle its fraud mark and redisplay the screen. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:187-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-243, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:50-53 |
| CAPAM-BR-140 | Decide fraud mark toggle direction | business rule | WHEN the fraud mark is toggled and the authorization's fraud flag (PA-AUTH-FRAUD) is 'F' (fraud confirmed), THE Authorization Detail screen SHALL set the flag to 'R' (fraud removed) and request the remove-fraud action 'R'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:187-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-243, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:50-53 |
| CAPAM-BR-141 | Decide fraud mark toggle direction | business rule | WHEN the fraud mark is toggled and the authorization's fraud flag is anything other than 'F' (blank or 'R'), THE Authorization Detail screen SHALL set the flag to 'F' (fraud confirmed) and request the report-fraud action 'F'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:187-189, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-243, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:50-53 |
| CAPAM-BR-142 | Delegate fraud update to fraud service | business rule | WHEN the operator asks to toggle the fraud mark on an authorization, THE Authorization Detail screen SHALL send the updated authorization detail, the account ID and customer ID from the session, and the action ('F' report fraud or 'R' remove fraud) to the fraud-processing program (COPAUS2C). | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:244-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-569, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:344-350 |
| CAPAM-BR-143 | Stamp fraud report date with today | business rule | WHEN a user marks or unmarks an authorization as fraud from the authorization detail screen, THE fraud recording program SHALL set the authorization's fraud report date to today's date in month/day/year form with separators and hand the authorization back so the screen can store and show it (PA-FRAUD-RPT-DATE). | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:91-101, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:113-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-216, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-243 |
| CAPAM-BR-144 | Rebuild authorization timestamp from key | design note | THE Fraud Report Recording SHALL derive the authorization timestamp (`AUTH-TS`) from the original authorization date (`PA-AUTH-ORIG-DATE`) and the time computed as 999999999 minus the complemented time key (`PA-AUTH-TIME-9C`) | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:103-105,107-111,113-114, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:103-114 |
| CAPAM-BR-145 | Add new authorization fraud record | business rule | WHEN no fraud row yet exists for the card and authorization time, THE fraud recording program SHALL add a row to the authorization fraud table (CARDDEMO.AUTHFRDS) with all authorization details, the fraud action as the fraud flag, the account and customer IDs and today's date, and return status 'S' with message 'ADD SUCCESS'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:91-101, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:113-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-216, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-243 |
| CAPAM-BR-146 | Route duplicate fraud record to update | business rule | WHEN a fraud row already exists for the same card and authorization time (the add is refused as a duplicate, SQLCODE -803), THE fraud recording program SHALL instead update that row's fraud flag to the new action and its report date to today, and return status 'S' with message 'UPDT SUCCESS'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:91-101, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:113-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-216, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-243 |
| CAPAM-BR-147 | Fraud flag recorded or updated for an authorization | error handling | WHEN adding the fraud row fails for any reason other than a duplicate, or the update of an existing row fails, THE fraud recording program SHALL return status 'F' with the message ' SYSTEM ERROR DB2: CODE:' (add) or ' UPDT ERROR DB2: CODE:' (update) followed by the database code and state, and the detail screen then rolls back the change. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:91-101, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:113-139, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:141-216, app/app-authorization-ims-db2-mq/cbl/COPAUS2C.cbl:221-243 |
| CAPAM-BR-148 | Save updated authorization fraud status | business rule | WHEN the fraud-processing program completes normally and reports success ('S'), THE Authorization Detail screen SHALL replace the pending authorization detail with the record it returned, which carries the new fraud flag and a fraud report date of today, and commit the change together with the fraud program's update. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:244-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-569, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:344-350 |
| CAPAM-BR-149 | Delegate fraud update to fraud service | error handling | WHEN the fraud-processing program reports failure ('F'), THE Authorization Detail screen SHALL show the message the fraud program returned and roll back all changes of the unit of work. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:244-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-569, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:344-350 |
| CAPAM-BR-150 | Fraud tagging is all-or-nothing across the fraud log and the authorization record | error handling | WHEN the call to the fraud-processing program itself does not complete normally, THE Authorization Detail screen SHALL roll back all changes of the unit of work without showing a message. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:244-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-569, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:344-350 |
| CAPAM-BR-151 | Report fraud tagging outcome | error handling | WHEN saving the updated authorization detail fails, THE Authorization Detail screen SHALL roll back all changes and show ' System error while FRAUD Tagging, ROLLBACK\|\|' followed by the database status code, with the authorization details left blank. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:244-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-569, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:344-350 |
| CAPAM-BR-152 | Report fraud tagging outcome | formatting | WHEN the authorization detail has been saved after a fraud toggle, THE Authorization Detail screen SHALL show 'AUTH FRAUD REMOVED...' if the fraud flag is now 'R', and 'AUTH MARKED FRAUD...' otherwise. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:244-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-569, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:344-350 |
| CAPAM-BR-153 | Delegate fraud update to fraud service | formatting | WHEN a fraud toggle has been processed, THE Authorization Detail screen SHALL redisplay the same authorization, showing its fraud flag and report date as 'F-<date>' or 'R-<date>', or '-' when it has no fraud flag. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:244-266, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:520-552, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:557-569, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:344-350 |

### Worked examples

- CAPAM-BR-139: Key pressed = PF5 → The selected authorization's fraud mark is toggled and the detail screen is shown again.
- CAPAM-BR-140: Fraud flag = 'F' → The flag becomes 'R' and action 'R' is sent to the fraud program.
- CAPAM-BR-141: Fraud flag = blank → The flag becomes 'F' and action 'F' is sent to the fraud program.
- CAPAM-BR-141: Fraud flag = 'R' → The flag becomes 'F' and action 'F' is sent to the fraud program.
- CAPAM-BR-142: Account ID = 00000012345; Customer ID = 000000123; Fraud action = 'F' → The authorization, account 00000012345, customer 000000123 and action 'F' are passed to COPAUS2C.
- CAPAM-BR-148: Fraud program status = 'S'; New fraud flag = 'F'; Today = 12/05/26 → The authorization detail is saved with fraud flag 'F' and report date 12/05/26, and the change is committed.
- CAPAM-BR-150: Call to COPAUS2C = fails (program not available) → The changes are rolled back, the authorization is left unchanged and no message is shown.
- CAPAM-BR-152: New fraud flag = 'R' → The message 'AUTH FRAUD REMOVED...' is shown.
- CAPAM-BR-152: New fraud flag = 'F' → The message 'AUTH MARKED FRAUD...' is shown.

## Decision tables

#### Outcome of a fraud toggle

| Fraud program call completes normally | Fraud program status | Saving the authorization detail | What the screen does | Rule |
|---|---|---|---|---|
| Yes | 'S' | Succeeds | Detail replaced with returned record and committed with the fraud update; success message shown | CAPAM-BR-148 |
| Yes | 'S' | Fails | Roll back all changes; show ' System error while FRAUD Tagging, ROLLBACK\|\|' with status code; details blank | CAPAM-BR-151 |
| Yes | 'F' | not attempted | Show fraud program's message; roll back unit of work | CAPAM-BR-149 |
| No | none | not attempted | Roll back unit of work without a message | CAPAM-BR-150 |
| Yes | any status other than 'S' or 'F' | not attempted | **Gap:** No rule says what happens if the fraud program completes normally but returns a status other than 'S' or 'F'. | |

#### Recording the fraud row

| Fraud row exists for card and authorization time | Database write result | Fraud program status and message | Rule |
|---|---|---|---|
| No | Add succeeds | 'S' with 'ADD SUCCESS' | CAPAM-BR-145 |
| Yes (add refused as duplicate) | Update succeeds | 'S' with 'UPDT SUCCESS' | CAPAM-BR-146 |
| No | Add fails (not duplicate) | 'F' with ' SYSTEM ERROR DB2: CODE:' plus code and state | CAPAM-BR-147 |
| Yes (add refused as duplicate) | Update fails | 'F' with ' UPDT ERROR DB2: CODE:' plus code and state | CAPAM-BR-147 |


## Design notes

- CAPAM-BR-144: The fraud log is keyed by card number and authorization timestamp. Store the authorization's real date and time (to the millisecond) on the authorization itself, so the fraud log key can be taken directly. Only data migrated from the old store needs the time recovered as 999999999 minus the complemented time key.

## Open questions

- SME-149: On the authorization detail screen, what should PF3 do? (Business analyst / authorization business owner) On CAPAM-BR-144, CAPAM-BR-139, CAPAM-BR-141, CAPAM-BR-143, CAPAM-BR-145, CAPAM-BR-146, CAPAM-BR-148, CAPAM-BR-152, CAPAM-BR-153.
- SME-150: On the authorization detail screen, what should happen, and what should the user see, when reading the authorization summary or detail returns an unexpected result (anything other than found, not found, or end of data)? (Business analyst / authorization business owner) On CAPAM-BR-144, CAPAM-BR-139, CAPAM-BR-141, CAPAM-BR-143, CAPAM-BR-145, CAPAM-BR-146, CAPAM-BR-148, CAPAM-BR-152, CAPAM-BR-153.
- SME-151: When the request to record an authorization as fraud does not complete normally, what should happen and what message should the operator see? (Authorization business owner) On CAPAM-BR-144, CAPAM-BR-139, CAPAM-BR-141, CAPAM-BR-143, CAPAM-BR-145, CAPAM-BR-146, CAPAM-BR-148, CAPAM-BR-152, CAPAM-BR-153.
- SME-152: When marking or unmarking fraud fails for a reason other than a duplicate (adding the fraud record or updating an existing one), what status and message should be returned, and should database diagnostic codes be shown? (Authorization business owner) On CAPAM-BR-144, CAPAM-BR-139, CAPAM-BR-141, CAPAM-BR-143, CAPAM-BR-145, CAPAM-BR-146, CAPAM-BR-148, CAPAM-BR-152, CAPAM-BR-153.
- SME-153: When an authorization is tagged as fraud, both a fraud record and the authorization detail are updated. If the second update fails, must the first be reversed so both succeed or fail together? (Data architecture team) On CAPAM-BR-144, CAPAM-BR-139, CAPAM-BR-141, CAPAM-BR-143, CAPAM-BR-145, CAPAM-BR-146, CAPAM-BR-148, CAPAM-BR-152, CAPAM-BR-153.
- SME-154: The fraud-tagging error message reads ' System error while FRAUD Tagging, ROLLBACK\|\|', with a leading space and '\|\|' at the end. Should those characters appear in the displayed text? (Authorization business owner) On CAPAM-BR-144, CAPAM-BR-139, CAPAM-BR-141, CAPAM-BR-143, CAPAM-BR-145, CAPAM-BR-146, CAPAM-BR-148, CAPAM-BR-152, CAPAM-BR-153.
- SME-157: Must the new interface keep green for approved and red for declined authorizations? (UX lead) On CAPAM-BR-144, CAPAM-BR-141, CAPAM-BR-143, CAPAM-BR-145, CAPAM-BR-146, CAPAM-BR-152, CAPAM-BR-153.
- DEF-054: Is this intended? PF5 toggles the fraud mark without checking that the account ID is numeric, that an authorization is selected, or that the re-read found the record, so a failed or empty read can still be sent to the fraud program and saved. (Subject-matter expert) On CAPAM-BR-139, CAPAM-BR-141.
- DEF-083: Is this intended? When the call to COPAUS2C itself fails, the unit of work is rolled back but no message is set, so the operator sees the screen again with no sign that the fraud toggle failed. When saving the record fails, the screen is also sent twice (once inside the error branch and again by the main flow). (Subject-matter expert) On CAPAM-BR-148, CAPAM-BR-152, CAPAM-BR-153.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (19 in all).
