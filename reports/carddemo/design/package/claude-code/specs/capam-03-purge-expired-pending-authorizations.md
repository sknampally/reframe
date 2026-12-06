# Purge expired pending authorizations (CAPAM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as scheduled job · risk high

## Introduction

A scheduled job that deletes pending authorizations once they reach the expiry age, and removes an account's summary when no approved authorizations remain on it. It is for the card operations team, so pending-authorization records show only current holds. It must never delete an authorization younger than the expiry period, and it must stop with return code 16 on any failure to read or delete.

**User story:** As a card operations team, I want pending authorizations older than the expiry period deleted and emptied account summaries removed, so that pending-authorization records reflect only current holds.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C03-N-01**: The system shall check every pending authorization of every account summary and delete each one that has expired, counting the summaries read, the details read and the details deleted. (restates CAPAM-REQ-F-016, CAPAM-REQ-F-018)
- **CAPAM-C03-N-02**: The system shall treat a pending authorization as expired when its age in days, today's date minus its authorization date, is at least the expiry days. The scheduled purge uses 0 days, so every pending authorization dated today or earlier is deleted. (restates CAPAM-REQ-F-017, CAPAM-REQ-F-028)
- **CAPAM-C03-N-03**: The system shall delete an account's pending-authorization summary, and count it, when no approved authorizations remain after the expired ones are removed, even if declined ones remain. For this check, an expired approval ('00') reduces the approved count and amount, and an expired decline reduces the declined count and amount. (restates CAPAM-REQ-F-020, CAPAM-REQ-F-021, CAPAM-REQ-F-023)
- **CAPAM-C03-N-04**: The system shall leave unchanged the totals of a summary it keeps, so a kept summary still shows the totals of the deleted authorizations. (restates CAPAM-REQ-F-022)
- **CAPAM-C03-N-05**: The system shall stop the purge with return code 16 when it cannot read or delete a summary or authorization, showing 'AUTH SUMMARY READ FAILED :', 'AUTH DETAIL READ FAILED :', 'AUTH DETAIL DELETE FAILED :' (with the status, the account ID and 'CBPAUP0C ABENDING ...') or 'AUTH SUMMARY DELETE FAILED :'. (restates CAPAM-REQ-F-019, CAPAM-REQ-F-024, CAPAM-REQ-F-025)
- **CAPAM-C03-N-06**: The system shall report, at the end of a normal run, '# TOTAL SUMMARY READ :', '# SUMMARY REC DELETED :', '# TOTAL DETAILS READ :' and '# DETAILS REC DELETED :' with their counts. (restates CAPAM-REQ-F-026)
- **CAPAM-C03-N-07**: The system shall run the expired-authorization purge as a scheduled job with the run settings '00,00001,00001,Y'. (restates CAPAM-REQ-F-027)

## Requirements

### Requirement 1: CAPAM-REQ-F-016 (design note)

**Business need (CAPAM-C03-N-01):** The system shall check every pending authorization of every account summary and delete each one that has expired, counting the summaries read, the details read and the details deleted.

**As built today:** While no error has occurred and pending-authorization summaries remain, the system shall read each summary in turn, check every authorization detail under it for expiry, delete the expired ones, then decide whether to delete the summary and whether to take a checkpoint before moving to the next summary.

#### Acceptance criteria

1. While no error has occurred and pending-authorization summaries remain, the system shall read each summary in turn, check every authorization detail under it for expiry, delete the expired ones, then decide whether to delete the summary and whether to take a checkpoint before moving to the next summary. (rules CAPAM-BR-017)
2. GIVEN Summaries in database: 2; Details under first summary: 3 WHEN the Pending Authorization Purge processes these inputs THEN All 3 details of the first summary are checked, then the second summary and its details are processed; the run ends when no summary is left. (CAPAM-C03-AC-01; CAPAM-BR-017)

### Requirement 2: CAPAM-REQ-F-017 (business rule)

**Business need (CAPAM-C03-N-02):** The system shall treat a pending authorization as expired when its age in days, today's date minus its authorization date, is at least the expiry days. The scheduled purge uses 0 days, so every pending authorization dated today or earlier is deleted.

**As built today:** When an authorization detail is checked, the system shall take its date as 99999 minus the stored inverted date key, subtract it from today's date in YYDDD form, and treat the detail as expired when the difference is at least the expiry days, otherwise keep it.

#### Acceptance criteria

1. When an authorization detail is checked, the system shall take its date as 99999 minus the stored inverted date key, subtract it from today's date in YYDDD form, and treat the detail as expired when the difference is at least the expiry days, otherwise keep it. (rules CAPAM-BR-018)
2. GIVEN Stored date key: 74972 (authorization date 25027, 27 Jan 2025); Today: 25032 (1 Feb 2025); Expiry days: 5 WHEN the Pending Authorization Purge processes these inputs THEN Age is 5 days, which is at least 5, so the detail is expired and deleted. (CAPAM-C03-AC-02; CAPAM-BR-018)
3. GIVEN Authorization date: 25028; Today: 25032; Expiry days: 5 WHEN the Pending Authorization Purge processes these inputs THEN Age is 4 days, so the detail is kept. (CAPAM-C03-AC-03; CAPAM-BR-018)

### Requirement 3: CAPAM-REQ-F-018 (business rule)

**Business need (CAPAM-C03-N-01):** The system shall check every pending authorization of every account summary and delete each one that has expired, counting the summaries read, the details read and the details deleted.

**As built today:** When an authorization detail is expired, the system shall delete it from the pending-authorization database and add one to the details-deleted count.

#### Acceptance criteria

1. When an authorization detail is expired, the system shall delete it from the pending-authorization database and add one to the details-deleted count. (rules CAPAM-BR-019)
2. GIVEN Detail age: 7 days; Expiry days: 5 WHEN the Pending Authorization Purge processes these inputs THEN The detail is removed and '# DETAILS REC DELETED' at the end of the run includes it. (CAPAM-C03-AC-04; CAPAM-BR-019)

### Requirement 4: CAPAM-REQ-F-019 (error handling)

**Business need (CAPAM-C03-N-05):** The system shall stop the purge with return code 16 when it cannot read or delete a summary or authorization, showing 'AUTH SUMMARY READ FAILED :', 'AUTH DETAIL READ FAILED :', 'AUTH DETAIL DELETE FAILED :' (with the status, the account ID and 'CBPAUP0C ABENDING ...') or 'AUTH SUMMARY DELETE FAILED :'.

**As built today:** If deleting an expired detail fails, then the system shall show 'AUTH DETAIL DELETE FAILED :' with the IMS status and the account ID, show 'CBPAUP0C ABENDING ...', and stop the run with return code 16.

#### Acceptance criteria

1. If deleting an expired detail fails, then the system shall show 'AUTH DETAIL DELETE FAILED :' with the IMS status and the account ID, show 'CBPAUP0C ABENDING ...', and stop the run with return code 16. (rules CAPAM-BR-020)
2. GIVEN an expired authorization detail on account 00000000001, and the delete of that detail fails with a non-blank status WHEN the purge tries to delete the detail THEN 'AUTH DETAIL DELETE FAILED :' is shown with the status and account ID 00000000001, then 'CBPAUP0C ABENDING ...', and the run stops with return code 16 (CAPAM-C03-AC-17; CAPAM-BR-020)

### Requirement 5: CAPAM-REQ-F-020 (business rule)

**Business need (CAPAM-C03-N-03):** The system shall delete an account's pending-authorization summary, and count it, when no approved authorizations remain after the expired ones are removed, even if declined ones remain. For this check, an expired approval ('00') reduces the approved count and amount, and an expired decline reduces the declined count and amount.

**As built today:** When an expired authorization detail has response code '00', the system shall subtract 1 from the summary's approved count and the detail's approved amount from the summary's approved amount, in the copy of the summary held during the run.

#### Acceptance criteria

1. When an expired authorization detail has response code '00', the system shall subtract 1 from the summary's approved count and the detail's approved amount from the summary's approved amount, in the copy of the summary held during the run. (rules CAPAM-BR-021)
2. GIVEN Approved count / amount: 3 / $450.00; Expired detail response code: '00'; Detail approved amount: $150.00 WHEN the Pending Authorization Purge processes these inputs THEN Approved count becomes 2 and approved amount $300.00 for the rest of that summary's processing. (CAPAM-C03-AC-05; CAPAM-BR-021)

### Requirement 6: CAPAM-REQ-F-021 (business rule)

**Business need (CAPAM-C03-N-03):** The system shall delete an account's pending-authorization summary, and count it, when no approved authorizations remain after the expired ones are removed, even if declined ones remain. For this check, an expired approval ('00') reduces the approved count and amount, and an expired decline reduces the declined count and amount.

**As built today:** When an expired authorization detail has any response code other than '00', the system shall subtract 1 from the summary's declined count and the detail's transaction amount from the summary's declined amount, in the copy of the summary held during the run.

#### Acceptance criteria

1. When an expired authorization detail has any response code other than '00', the system shall subtract 1 from the summary's declined count and the detail's transaction amount from the summary's declined amount, in the copy of the summary held during the run. (rules CAPAM-BR-022)
2. GIVEN Declined count / amount: 1 / $200.00; Expired detail response code: '05'; Detail transaction amount: $200.00 WHEN the Pending Authorization Purge processes these inputs THEN Declined count becomes 0 and declined amount $0.00. (CAPAM-C03-AC-06; CAPAM-BR-022)

### Requirement 7: CAPAM-REQ-F-022 (business rule)

**Business need (CAPAM-C03-N-04):** The system shall leave unchanged the totals of a summary it keeps, so a kept summary still shows the totals of the deleted authorizations.

**As built today:** The system shall use the reduced totals only to decide whether to delete the summary and shall not write the reduced counts and amounts back to a summary it keeps, so a kept summary still shows the totals of the deleted details.

#### Acceptance criteria

1. The system shall use the reduced totals only to decide whether to delete the summary and shall not write the reduced counts and amounts back to a summary it keeps, so a kept summary still shows the totals of the deleted details. (rules CAPAM-BR-023)
2. GIVEN Approved count before purge: 3; Expired approved details: 1 WHEN the Pending Authorization Purge processes these inputs THEN The summary is kept and still shows approved count 3 in the database after the run. (CAPAM-C03-AC-07; CAPAM-BR-023)

### Requirement 8: CAPAM-REQ-F-023 (business rule)

**Business need (CAPAM-C03-N-03):** The system shall delete an account's pending-authorization summary, and count it, when no approved authorizations remain after the expired ones are removed, even if declined ones remain. For this check, an expired approval ('00') reduces the approved count and amount, and an expired decline reduces the declined count and amount.

**As built today:** When all details of a summary have been checked and the summary's approved-authorization count, after reductions for expired details, is 0 or less, the system shall delete the pending-authorization summary and add one to the summaries-deleted count.

#### Acceptance criteria

1. When all details of a summary have been checked and the summary's approved-authorization count, after reductions for expired details, is 0 or less, the system shall delete the pending-authorization summary and add one to the summaries-deleted count. (rules CAPAM-BR-024, CAPAM-BR-025)
2. GIVEN approved authorization count on summary: 2; details on summary: 2 approved (response code '00'), both older than the expiry days WHEN the Pending Authorization Purge processes these inputs THEN Both details are deleted, the approved count falls to 0, and the summary for the account is deleted; the 'SUMMARY REC DELETED' total goes up by 1. (CAPAM-C03-AC-08; CAPAM-BR-024)
3. GIVEN approved authorization count on summary: 3; details on summary: 2 approved details expired, 1 approved detail still within the expiry days WHEN the Pending Authorization Purge processes these inputs THEN The 2 expired details are deleted, the approved count is 1, and the summary is kept (the declined count is not checked). (CAPAM-C03-AC-09; CAPAM-BR-024)
4. GIVEN Approved count after purge: 0; Declined count after purge: 2 WHEN the Pending Authorization Purge processes these inputs THEN The summary is deleted even though declined authorizations remain counted on it. (CAPAM-C03-AC-11; CAPAM-BR-025)
5. GIVEN Approved count after purge: 1 WHEN the Pending Authorization Purge processes these inputs THEN The summary is kept. (CAPAM-C03-AC-12; CAPAM-BR-025)

### Requirement 9: CAPAM-REQ-F-024 (business rule)

**Business need (CAPAM-C03-N-05):** The system shall stop the purge with return code 16 when it cannot read or delete a summary or authorization, showing 'AUTH SUMMARY READ FAILED :', 'AUTH DETAIL READ FAILED :', 'AUTH DETAIL DELETE FAILED :' (with the status, the account ID and 'CBPAUP0C ABENDING ...') or 'AUTH SUMMARY DELETE FAILED :'.

**As built today:** If deleting the pending-authorization summary fails, then the system shall show 'AUTH SUMMARY DELETE FAILED :' and end the run abnormally with return code 16.

#### Acceptance criteria

1. If deleting the pending-authorization summary fails, then the system shall show 'AUTH SUMMARY DELETE FAILED :' and end the run abnormally with return code 16. (rules CAPAM-BR-024, CAPAM-BR-025)
2. GIVEN approved authorization count after purge: 0; IMS status on summary delete: not blank (e.g. 'AM') WHEN the Pending Authorization Purge processes these inputs THEN The program shows 'AUTH SUMMARY DELETE FAILED :' with the status and 'AUTH APP ID :' with the account, then 'CBPAUP0C ABENDING ...', and ends with return code 16. (CAPAM-C03-AC-10; CAPAM-BR-024)

### Requirement 10: CAPAM-REQ-F-025 (error handling)

**Business need (CAPAM-C03-N-05):** The system shall stop the purge with return code 16 when it cannot read or delete a summary or authorization, showing 'AUTH SUMMARY READ FAILED :', 'AUTH DETAIL READ FAILED :', 'AUTH DETAIL DELETE FAILED :' (with the status, the account ID and 'CBPAUP0C ABENDING ...') or 'AUTH SUMMARY DELETE FAILED :'.

**As built today:** If reading the next summary or detail returns any IMS status other than found, end of database ('GB') or, for details, not found ('GE'), then the system shall show 'AUTH SUMMARY READ FAILED :' or 'AUTH DETAIL READ FAILED :' with the status and stop the run with return code 16.

#### Acceptance criteria

1. If reading the next summary or detail returns any IMS status other than found, end of database ('GB') or, for details, not found ('GE'), then the system shall show 'AUTH SUMMARY READ FAILED :' or 'AUTH DETAIL READ FAILED :' with the status and stop the run with return code 16. (rules CAPAM-BR-026)
2. GIVEN reading the next summary returns a status other than found or end of database ('GB') WHEN the purge reads the next summary THEN 'AUTH SUMMARY READ FAILED :' is shown with the status and the run stops with return code 16 (CAPAM-C03-AC-18; CAPAM-BR-026)
3. GIVEN reading the next detail under a summary returns a status other than found, end of database ('GB') or not found ('GE') WHEN the purge reads the next detail THEN 'AUTH DETAIL READ FAILED :' is shown with the status and the run stops with return code 16 (CAPAM-C03-AC-19; CAPAM-BR-026)

### Requirement 11: CAPAM-REQ-F-026 (formatting)

**Business need (CAPAM-C03-N-06):** The system shall report, at the end of a normal run, '# TOTAL SUMMARY READ :', '# SUMMARY REC DELETED :', '# TOTAL DETAILS READ :' and '# DETAILS REC DELETED :' with their counts.

**As built today:** When the run ends normally, the system shall print '# TOTAL SUMMARY READ :', '# SUMMARY REC DELETED :', '# TOTAL DETAILS READ :' and '# DETAILS REC DELETED :' with their counts.

#### Acceptance criteria

1. When the run ends normally, the system shall print '# TOTAL SUMMARY READ :', '# SUMMARY REC DELETED :', '# TOTAL DETAILS READ :' and '# DETAILS REC DELETED :' with their counts. (rules CAPAM-BR-027)
2. GIVEN Summaries read: 10; Details deleted: 4 WHEN the Pending Authorization Purge processes these inputs THEN The report shows '# TOTAL SUMMARY READ :' 10 and '# DETAILS REC DELETED :' 4. (CAPAM-C03-AC-13; CAPAM-BR-027)

### Requirement 12: CAPAM-REQ-F-027 (design note)

**Business need (CAPAM-C03-N-07):** The system shall run the expired-authorization purge as a scheduled job with the run settings '00,00001,00001,Y'.

**As built today:** The system shall run the expired authorization purge as an IMS batch message processing ('BMP') job under program specification 'PSBPAUTB', passing it the control card '00,00001,00001,Y'.

#### Acceptance criteria

1. The system shall run the expired authorization purge as an IMS batch message processing ('BMP') job under program specification 'PSBPAUTB', passing it the control card '00,00001,00001,Y'. (rules CAPAM-BR-028)
2. GIVEN job: CBPAUP0J submitted WHEN the Expired Authorization Purge job processes these inputs THEN CBPAUP0C runs as 'BMP' with PSB 'PSBPAUTB' and reads '00,00001,00001,Y' (CAPAM-C03-AC-14; CAPAM-BR-028)

### Requirement 13: CAPAM-REQ-F-028 (business rule)

**Business need (CAPAM-C03-N-02):** The system shall treat a pending authorization as expired when its age in days, today's date minus its authorization date, is at least the expiry days. The scheduled purge uses 0 days, so every pending authorization dated today or earlier is deleted.

**As built today:** When the purge job runs with the control card '00,00001,00001,Y', the system shall treat authorizations as expired after 0 days, replacing the 5-day default, so every pending authorization dated today or earlier is deleted.

#### Acceptance criteria

1. When the purge job runs with the control card '00,00001,00001,Y', the system shall treat authorizations as expired after 0 days, replacing the 5-day default, so every pending authorization dated today or earlier is deleted. (rules CAPAM-BR-029)
2. GIVEN expiry days on control card: 00; authorization age: 0 days (made today) WHEN the Expired Authorization Purge processes these inputs THEN The authorization is deleted (CAPAM-C03-AC-15; CAPAM-BR-029)
3. GIVEN expiry days on control card: not numeric; authorization age: 3 days WHEN the Expired Authorization Purge processes these inputs THEN The 5-day default applies and the authorization is kept (CAPAM-C03-AC-16; CAPAM-BR-029)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CIPAUSMY

File record of CBPAUP0C. Source: `app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy`.

Record `PA-ACCT-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-ACCT-ID |  | S9(11) COMP-3 | signed integer, 11 digits (packed decimal) | long | BIGINT |  |

Record `PA-CUST-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |

Record `PA-AUTH-STATUS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |

Record `PA-ACCOUNT-STATUS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-ACCOUNT-STATUS |  | X(02) | text, 2 characters | string | VARCHAR(2) | occurs 5 |

Record `PA-CREDIT-LIMIT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CREDIT-LIMIT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `PA-CASH-LIMIT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CASH-LIMIT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `PA-CREDIT-BALANCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CREDIT-BALANCE |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `PA-CASH-BALANCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CASH-BALANCE |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `PA-APPROVED-AUTH-CNT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-APPROVED-AUTH-CNT |  | S9(04) COMP | signed integer, 4 digits (binary) | int | INTEGER |  |

Record `PA-DECLINED-AUTH-CNT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-DECLINED-AUTH-CNT |  | S9(04) COMP | signed integer, 4 digits (binary) | int | INTEGER |  |

Record `PA-APPROVED-AUTH-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-APPROVED-AUTH-AMT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `PA-DECLINED-AUTH-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-DECLINED-AUTH-AMT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `FILLER`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| FILLER |  | X(34) | text, 34 characters | string | VARCHAR(34) |  |

- CIPAUDTY (working storage of CBPAUP0C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-017 | Drive purge across summaries and details | design note | WHILE no error has occurred and pending-authorization summaries remain, THE Pending Authorization Purge SHALL read each summary in turn, check every authorization detail under it for expiry, delete the expired ones, then decide whether to delete the summary and whether to take a checkpoint before moving to the next summary. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:136-180, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:216-274, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:277-325, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:328-349 |
| CAPAM-BR-018 | Determine authorization expiry | business rule | WHEN an authorization detail is checked, THE Pending Authorization Purge SHALL take its date as 99999 minus the stored inverted date key (PA-AUTH-DATE-9C), subtract it from today's date in YYDDD form, and treat the detail as expired when the difference is at least the expiry days, otherwise keep it. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:136-180, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:216-274, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:277-325, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:328-349 |
| CAPAM-BR-019 | Delete expired authorization detail | business rule | WHEN an authorization detail is expired, THE Pending Authorization Purge SHALL delete it from the pending-authorization database (segment PAUTDTL1) and add one to the details-deleted count. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:136-180, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:216-274, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:277-325, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:328-349 |
| CAPAM-BR-020 | Delete expired authorization detail | error handling | WHEN deleting an expired detail fails, THE Pending Authorization Purge SHALL show 'AUTH DETAIL DELETE FAILED :' with the IMS status and the account ID, show 'CBPAUP0C ABENDING ...', and stop the run with return code 16. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:136-180, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:216-274, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:277-325, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:328-349 |
| CAPAM-BR-021 | Reduce approved totals for expired approval | business rule | WHEN an expired authorization detail has response code '00', THE Pending Authorization Purge SHALL subtract 1 from the summary's approved count and the detail's approved amount from the summary's approved amount, in the copy of the summary held during the run. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:284-293, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:146-158, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:223-226, app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy:27-30 |
| CAPAM-BR-022 | Reduce declined totals for expired decline | business rule | WHEN an expired authorization detail has any response code other than '00', THE Pending Authorization Purge SHALL subtract 1 from the summary's declined count and the detail's transaction amount from the summary's declined amount, in the copy of the summary held during the run. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:284-293, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:146-158, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:223-226, app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy:27-30 |
| CAPAM-BR-023 | Account summary totals reduced when an authorization expires | business rule | THE Pending Authorization Purge SHALL use the reduced totals only to decide whether to delete the summary, and SHALL NOT write the reduced counts and amounts back to a summary it keeps, so a kept summary still shows the totals of the deleted details. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:284-293, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:146-158, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:223-226, app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy:27-30 |
| CAPAM-BR-024 | Delete summary with no remaining authorizations | business rule | WHEN all details of a summary have been processed and the approved authorization count (`PA-APPROVED-AUTH-CNT`) is 0 or less, THE Pending Authorization Purge SHALL delete the pending-authorization summary from the summary segment (`DLI:PAUTSUM0`), and end the run abnormally if the deletion fails | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:156-158,328,335-338,340,342,345-346, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:156-158 |
| CAPAM-BR-025 | Drive purge across summaries and details | business rule | WHEN all details of a summary have been checked and the summary's approved-authorization count, after reductions for expired details, is 0 or less, THE Pending Authorization Purge SHALL delete the summary (segment PAUTSUM0), add one to the summaries-deleted count, and stop with return code 16 showing 'AUTH SUMMARY DELETE FAILED :' if the delete fails. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:136-180, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:216-274, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:277-325, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:328-349 |
| CAPAM-BR-026 | Drive purge across summaries and details | error handling | WHEN reading the next summary or detail returns any IMS status other than found, end of database ('GB') or, for details, not found ('GE'), THE Pending Authorization Purge SHALL show 'AUTH SUMMARY READ FAILED :' or 'AUTH DETAIL READ FAILED :' with the status and stop the run with return code 16. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:136-180, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:216-274, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:277-325, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:328-349 |
| CAPAM-BR-027 | Drive purge across summaries and details | formatting | WHEN the run ends normally, THE Pending Authorization Purge SHALL print '# TOTAL SUMMARY READ :', '# SUMMARY REC DELETED :', '# TOTAL DETAILS READ :' and '# DETAILS REC DELETED :' with their counts. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:136-180, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:216-274, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:277-325, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:328-349 |
| CAPAM-BR-028 | Purge expired authorizations in batch | design note | THE Expired Authorization Purge job SHALL run the authorization purge program (CBPAUP0C) as an IMS batch message processing ('BMP') job under program specification 'PSBPAUTB', passing it the control card '00,00001,00001,Y'. | medium | app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:20-25, app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:36-37, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-164 |
| CAPAM-BR-029 | Purge expired authorizations in batch | business rule | WHEN the purge job runs with this control card, THE Expired Authorization Purge SHALL treat authorizations as expired after 0 days (the card's first value '00', replacing the program's 5-day default), so every pending authorization dated today or earlier is deleted. | medium | app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:20-25, app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:36-37, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-164 |

### Worked examples

- CAPAM-BR-017: Summaries in database = 2; Details under first summary = 3 → All 3 details of the first summary are checked, then the second summary and its details are processed; the run ends when no summary is left.
- CAPAM-BR-018: Stored date key = 74972 (authorization date 25027, 27 Jan 2025); Today = 25032 (1 Feb 2025); Expiry days = 5 → Age is 5 days, which is at least 5, so the detail is expired and deleted.
- CAPAM-BR-018: Authorization date = 25028; Today = 25032; Expiry days = 5 → Age is 4 days, so the detail is kept.
- CAPAM-BR-019: Detail age = 7 days; Expiry days = 5 → The detail is removed and '# DETAILS REC DELETED' at the end of the run includes it.
- CAPAM-BR-021: Approved count / amount = 3 / $450.00; Expired detail response code = '00'; Detail approved amount = $150.00 → Approved count becomes 2 and approved amount $300.00 for the rest of that summary's processing.
- CAPAM-BR-022: Declined count / amount = 1 / $200.00; Expired detail response code = '05'; Detail transaction amount = $200.00 → Declined count becomes 0 and declined amount $0.00.
- CAPAM-BR-023: Approved count before purge = 3; Expired approved details = 1 → The summary is kept and still shows approved count 3 in the database after the run.
- CAPAM-BR-024: approved authorization count on summary = 2; details on summary = 2 approved (response code '00'), both older than the expiry days → Both details are deleted, the approved count falls to 0, and the summary for the account is deleted; the 'SUMMARY REC DELETED' total goes up by 1.
- CAPAM-BR-024: approved authorization count on summary = 3; details on summary = 2 approved details expired, 1 approved detail still within the expiry days → The 2 expired details are deleted, the approved count is 1, and the summary is kept (the declined count is not checked).
- CAPAM-BR-024: approved authorization count after purge = 0; IMS status on summary delete = not blank (e.g. 'AM') → The program shows 'AUTH SUMMARY DELETE FAILED :' with the status and 'AUTH APP ID :' with the account, then 'CBPAUP0C ABENDING ...', and ends with return code 16.
- CAPAM-BR-025: Approved count after purge = 0; Declined count after purge = 2 → The summary is deleted even though declined authorizations remain counted on it.
- CAPAM-BR-025: Approved count after purge = 1 → The summary is kept.
- CAPAM-BR-027: Summaries read = 10; Details deleted = 4 → The report shows '# TOTAL SUMMARY READ :' 10 and '# DETAILS REC DELETED :' 4.
- CAPAM-BR-028: job = CBPAUP0J submitted → CBPAUP0C runs as 'BMP' with PSB 'PSBPAUTB' and reads '00,00001,00001,Y'
- CAPAM-BR-029: expiry days on control card = 00; authorization age = 0 days (made today) → The authorization is deleted
- CAPAM-BR-029: expiry days on control card = not numeric; authorization age = 3 days → The 5-day default applies and the authorization is kept

## Decision tables

#### Handling of a checked authorization detail

| Days since authorization vs expiry days | Response code | Purge action | Rule |
|---|---|---|---|
| Less than expiry days | Any | Keep the detail | CAPAM-BR-018 |
| At least expiry days | '00' | Delete the detail; reduce summary approved count by 1 and approved amount by the detail's approved amount | CAPAM-BR-021 |
| At least expiry days | Other than '00' | Delete the detail; reduce summary declined count by 1 and declined amount by the detail's transaction amount | CAPAM-BR-022 |


## Design notes

- CAPAM-BR-017: A batch pass over all account summaries in key order, checking each summary's details, deleting the expired ones and then deciding on the summary. It commits per summary at checkpoint intervals so it can restart from the last committed account, and it stops on the first error.
- CAPAM-BR-028: A scheduled job in the batch scheduler running the purge with job parameters '00,00001,00001,Y': expiry days, checkpoint frequency, checkpoint-message frequency, debug flag.

## Open questions

- SME-032: The authorization purge job takes run parameters (00, 00001, 00001 and a trailing Y). What does each of these values control, especially the optional behaviour switched on by the trailing Y, and must the new system keep them? (Card authorization business analyst) On CAPAM-BR-024, CAPAM-BR-029, CAPAM-BR-021, CAPAM-BR-022, CAPAM-BR-018, CAPAM-BR-020, CAPAM-BR-027.
- SME-033: After the purge, when should an account's pending-authorization summary be deleted: only when it has no approved and no declined authorizations left? Today the rule checks the approved count twice, which looks like a typo for the declined count, so a summary that still has declined authorizations can be deleted. (Card operations manager) On CAPAM-BR-024, CAPAM-BR-029, CAPAM-BR-021, CAPAM-BR-022, CAPAM-BR-018, CAPAM-BR-020, CAPAM-BR-027.
- SME-034: An authorization's age is worked out by subtracting dates held as year plus day-of-year. Should the new system count the age in true calendar days, including across a year end? (Card authorization business analyst) On CAPAM-BR-024, CAPAM-BR-029, CAPAM-BR-021, CAPAM-BR-022, CAPAM-BR-018, CAPAM-BR-020, CAPAM-BR-027.
- SME-035: When the purge reduces a summary's approved and declined counts and amounts but keeps the summary, must the reduced totals be saved? Today they are never written back, so the stored summary still includes the purged authorizations. (Card operations manager) On CAPAM-BR-024, CAPAM-BR-029, CAPAM-BR-021, CAPAM-BR-022, CAPAM-BR-023, CAPAM-BR-018, CAPAM-BR-020, CAPAM-BR-027.
- SME-036: How often must the authorization purge save its progress (checkpoint), and how should it restart after a failure? (Batch operations) On CAPAM-BR-024, CAPAM-BR-029, CAPAM-BR-021, CAPAM-BR-022, CAPAM-BR-018, CAPAM-BR-020, CAPAM-BR-027.
- DEF-005: Is this intended? The reduced totals are never written back: a summary that is kept after some of its details are purged still carries the counts and amounts of the deleted details, so its totals no longer match its remaining details. (Subject-matter expert) On CAPAM-BR-021, CAPAM-BR-022, CAPAM-BR-023.
- DEF-053: Is this intended? The summary-deletion test checks the approved count twice (PA-APPROVED-AUTH-CNT <= 0 AND PA-APPROVED-AUTH-CNT <= 0) and never the declined count, so a summary is deleted while declined authorizations may still be counted on it; the second test was most likely meant to be PA-DECLINED-AUTH-CNT. (Subject-matter expert) On CAPAM-BR-018, CAPAM-BR-019, CAPAM-BR-020, CAPAM-BR-027.
- DEF-123: Confirm this is deliberate: The control card sets expiry to 0 days, so each run purges every pending authorization, including those made today, instead of using the program's 5-day default. Together with debug 'Y' and a checkpoint after almost every record, it looks like test settings left in the job. (Subject-matter expert) On CAPAM-BR-029.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (19 in all).
