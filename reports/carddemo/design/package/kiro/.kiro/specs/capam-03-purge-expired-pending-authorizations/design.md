# Design: Purge expired pending authorizations (CAPAM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job that deletes pending authorizations once they reach the expiry age, and removes an account's summary when no approved authorizations remain on it. It is for the card operations team, so pending-authorization records show only current holds. It must never delete an authorization younger than the expiry period, and it must stop with return code 16 on any failure to read or delete.

Runs as scheduled job.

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