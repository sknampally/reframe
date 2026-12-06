# Control purge run parameters and checkpoints (CAPAM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as scheduled job · risk medium

## Introduction

Lets the batch operator set the purge's expiry period, how often it commits progress, how often it reports a checkpoint, and debug output, with safe defaults when a setting is missing. It must take a checkpoint at the set frequency and at the end of the run so the purge can restart safely, and it must stop with return code 16 if a checkpoint fails.

**User story:** As a batch operator, I want to set the purge's expiry period, checkpoint frequency and debug output with safe defaults, so that the purge can be tuned and restarted safely.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C04-N-01**: The system shall start each purge run from today's date and one set of run parameters (expiry days, checkpoint frequency, checkpoint-message frequency, debug flag), and print them as 'CBPAUP0C PARM RECEIVED :' and 'TODAYS DATE :'. (restates CAPAM-REQ-F-029)
- **CAPAM-C04-N-02**: The system shall default the expiry period to 5 days when it is not numeric, the checkpoint frequency to 5 and the checkpoint-message frequency to 10 when they are blank or zero, and the debug flag to 'N' when it is not 'Y'. (restates CAPAM-REQ-F-030, CAPAM-REQ-F-031)
- **CAPAM-C04-N-03**: The system shall commit the purge's progress once more summaries than the checkpoint frequency have been processed since the last checkpoint, and once more at the end of the run, so the purge can restart from its last checkpoint. (restates CAPAM-REQ-N-002)
- **CAPAM-C04-N-04**: The system shall print 'CHKP SUCCESS: AUTH COUNT - ' with the summaries read and the current account ID each time the successful checkpoints reach the checkpoint-message frequency. It shall stop with 'CHKP FAILED: DIBSTAT - ' and return code 16 when a checkpoint fails. (restates CAPAM-REQ-F-032, CAPAM-REQ-F-033)
- **CAPAM-C04-N-05**: The system shall print a debug line before each summary read, detail read, detail delete and summary delete when the debug flag is 'Y'. (restates CAPAM-REQ-F-034)
- **CAPAM-C04-N-06**: The system shall run the scheduled purge with a checkpoint once more than 1 account summary has been processed since the last one, a report of every checkpoint, and debug messages for each record read and deleted. (restates CAPAM-REQ-F-035)

## Requirements

### Requirement 1: CAPAM-REQ-F-029 (design note)

**Business need (CAPAM-C04-N-01):** The system shall start each purge run from today's date and one set of run parameters (expiry days, checkpoint frequency, checkpoint-message frequency, debug flag), and print them as 'CBPAUP0C PARM RECEIVED :' and 'TODAYS DATE :'.

**As built today:** When the purge run starts, the system shall take today's date (YYDDD) and read one parameter card giving expiry days, checkpoint frequency, checkpoint-message frequency and debug flag, and print 'CBPAUP0C PARM RECEIVED :' and 'TODAYS DATE :' with them.

#### Acceptance criteria

1. When the purge run starts, the system shall take today's date (YYDDD) and read one parameter card giving expiry days, checkpoint frequency, checkpoint-message frequency and debug flag, and print 'CBPAUP0C PARM RECEIVED :' and 'TODAYS DATE :' with them. (rules CAPAM-BR-030)
2. GIVEN Parameter card: '00,00001,00001,Y'; Run date: 1 Feb 2025 WHEN the Pending Authorization Purge processes these inputs THEN The log shows the card and today's date 25032. (CAPAM-C04-AC-01; CAPAM-BR-030)

### Requirement 2: CAPAM-REQ-F-030 (business rule)

**Business need (CAPAM-C04-N-02):** The system shall default the expiry period to 5 days when it is not numeric, the checkpoint frequency to 5 and the checkpoint-message frequency to 10 when they are blank or zero, and the debug flag to 'N' when it is not 'Y'.

**As built today:** When the expiry-days parameter is numeric, the system shall use it as the expiry threshold, and otherwise it shall use 5 days.

#### Acceptance criteria

1. When the expiry-days parameter is numeric, the system shall use it as the expiry threshold, and otherwise it shall use 5 days. (rules CAPAM-BR-031)
2. GIVEN Expiry days parameter: 'AB' WHEN the Pending Authorization Purge processes these inputs THEN Expiry threshold is 5 days. (CAPAM-C04-AC-02; CAPAM-BR-031)
3. GIVEN Expiry days parameter: '00' WHEN the Pending Authorization Purge processes these inputs THEN Expiry threshold is 0 days, so every authorization dated today or earlier is purged. (CAPAM-C04-AC-03; CAPAM-BR-031)

### Requirement 3: CAPAM-REQ-F-031 (business rule)

**Business need (CAPAM-C04-N-02):** The system shall default the expiry period to 5 days when it is not numeric, the checkpoint frequency to 5 and the checkpoint-message frequency to 10 when they are blank or zero, and the debug flag to 'N' when it is not 'Y'.

**As built today:** When the checkpoint frequency is blank, zero or low-values, the system shall use 5, when the checkpoint-message frequency is blank, zero or low-values, it shall use 10, and when the debug flag is not 'Y', it shall set it to 'N'.

#### Acceptance criteria

1. When the checkpoint frequency is blank, zero or low-values, the system shall use 5, when the checkpoint-message frequency is blank, zero or low-values, it shall use 10, and when the debug flag is not 'Y', it shall set it to 'N'. (rules CAPAM-BR-032)
2. GIVEN Checkpoint frequency: blank; Checkpoint-message frequency: blank; Debug flag: 'X' WHEN the Pending Authorization Purge processes these inputs THEN Checkpoint frequency 5, message every 10 checkpoints, debug 'N'. (CAPAM-C04-AC-04; CAPAM-BR-032)

### Requirement 4: CAPAM-REQ-N-002 (design note)

**Business need (CAPAM-C04-N-03):** The system shall commit the purge's progress once more summaries than the checkpoint frequency have been processed since the last checkpoint, and once more at the end of the run, so the purge can restart from its last checkpoint.

**As built today:** When the number of summaries processed since the last checkpoint is greater than the checkpoint frequency, the system shall take an IMS checkpoint with ID 'RMAD0000' and restart the count, and shall take one more checkpoint at the end of the run.

#### Acceptance criteria

1. When the number of summaries processed since the last checkpoint is greater than the checkpoint frequency, the system shall take an IMS checkpoint with ID 'RMAD0000' and restart the count, and shall take one more checkpoint at the end of the run. (rules CAPAM-BR-033)
2. GIVEN checkpoint frequency 5 and 5 summaries processed since the last checkpoint WHEN a 6th summary is processed THEN a checkpoint with ID 'RMAD0000' is taken and the count of summaries since the last checkpoint restarts (CAPAM-C04-AC-10; CAPAM-BR-033)
3. GIVEN checkpoint frequency 5 and 3 summaries processed since the last checkpoint WHEN the last summary has been processed and the run ends THEN one more checkpoint is taken before the run ends (CAPAM-C04-AC-11; CAPAM-BR-033)

### Requirement 5: CAPAM-REQ-F-032 (error handling)

**Business need (CAPAM-C04-N-04):** The system shall print 'CHKP SUCCESS: AUTH COUNT - ' with the summaries read and the current account ID each time the successful checkpoints reach the checkpoint-message frequency. It shall stop with 'CHKP FAILED: DIBSTAT - ' and return code 16 when a checkpoint fails.

**As built today:** When a checkpoint succeeds and the checkpoints since the last message reach the checkpoint-message frequency, the system shall print 'CHKP SUCCESS: AUTH COUNT - ' with summaries read and the current account ID.

#### Acceptance criteria

1. When a checkpoint succeeds and the checkpoints since the last message reach the checkpoint-message frequency, the system shall print 'CHKP SUCCESS: AUTH COUNT - ' with summaries read and the current account ID. (rules CAPAM-BR-034)
2. GIVEN Checkpoint-message frequency: 10; Successful checkpoints: 10 WHEN the Pending Authorization Purge processes these inputs THEN 'CHKP SUCCESS: AUTH COUNT - ' is printed and the counter restarts. (CAPAM-C04-AC-05; CAPAM-BR-034)

### Requirement 6: CAPAM-REQ-F-033 (error handling)

**Business need (CAPAM-C04-N-04):** The system shall print 'CHKP SUCCESS: AUTH COUNT - ' with the summaries read and the current account ID each time the successful checkpoints reach the checkpoint-message frequency. It shall stop with 'CHKP FAILED: DIBSTAT - ' and return code 16 when a checkpoint fails.

**As built today:** If a checkpoint fails, then the system shall print 'CHKP FAILED: DIBSTAT - ' and stop with return code 16.

#### Acceptance criteria

1. If a checkpoint fails, then the system shall print 'CHKP FAILED: DIBSTAT - ' and stop with return code 16. (rules CAPAM-BR-034)
2. GIVEN Checkpoint IMS status: not blank WHEN the Pending Authorization Purge processes these inputs THEN 'CHKP FAILED: DIBSTAT - ' is printed and the job ends with return code 16. (CAPAM-C04-AC-06; CAPAM-BR-034)

### Requirement 7: CAPAM-REQ-F-034 (formatting)

**Business need (CAPAM-C04-N-05):** The system shall print a debug line before each summary read, detail read, detail delete and summary delete when the debug flag is 'Y'.

**As built today:** While the debug flag is 'Y', the system shall print a debug line before each summary read, detail read, detail delete and summary delete.

#### Acceptance criteria

1. While the debug flag is 'Y', the system shall print a debug line before each summary read, detail read, detail delete and summary delete. (rules CAPAM-BR-035)
2. GIVEN Debug flag: 'Y' WHEN the Pending Authorization Purge processes these inputs THEN Lines such as 'DEBUG: AUTH DTL DLET : ' with the account ID appear in the log. (CAPAM-C04-AC-07; CAPAM-BR-035)

### Requirement 8: CAPAM-REQ-F-035 (design note)

**Business need (CAPAM-C04-N-06):** The system shall run the scheduled purge with a checkpoint once more than 1 account summary has been processed since the last one, a report of every checkpoint, and debug messages for each record read and deleted.

**As built today:** When the purge job runs with the control card '00,00001,00001,Y', the system shall take a database checkpoint once more than 1 account summary has been processed since the last one, report every checkpoint, and print debug messages for each record read and deleted.

#### Acceptance criteria

1. When the purge job runs with the control card '00,00001,00001,Y', the system shall take a database checkpoint once more than 1 account summary has been processed since the last one, report every checkpoint, and print debug messages for each record read and deleted. (rules CAPAM-BR-036)
2. GIVEN debug flag on control card: Y WHEN the Expired Authorization Purge processes these inputs THEN The job log shows lines such as 'DEBUG: AUTH SMRY READ : ' and, at every checkpoint, 'CHKP SUCCESS: AUTH COUNT - ' (CAPAM-C04-AC-08; CAPAM-BR-036)
3. GIVEN debug flag on control card: blank WHEN the Expired Authorization Purge processes these inputs THEN The flag is set to 'N' and no debug lines are printed (CAPAM-C04-AC-09; CAPAM-BR-036)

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
| CAPAM-BR-030 | Establish expiry threshold with default | design note | WHEN the purge run starts, THE Pending Authorization Purge SHALL take today's date (YYDDD) and read one parameter card giving expiry days, checkpoint frequency, checkpoint-message frequency and debug flag, and print 'CBPAUP0C PARM RECEIVED :' and 'TODAYS DATE :' with them. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-031 | Establish expiry threshold with default | business rule | WHEN the expiry-days parameter is numeric, THE Pending Authorization Purge SHALL use it as the expiry threshold, otherwise it SHALL use 5 days. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-032 | Purge run parameters and checkpoint policy | business rule | WHEN the checkpoint frequency is blank, zero or low-values, THE Pending Authorization Purge SHALL use 5; WHEN the checkpoint-message frequency is blank, zero or low-values, it SHALL use 10; WHEN the debug flag is not 'Y', it SHALL set it to 'N'. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-033 | Purge run parameters and checkpoint policy | design note | WHEN the number of summaries processed since the last checkpoint is greater than the checkpoint frequency, THE Pending Authorization Purge SHALL take an IMS checkpoint with ID 'RMAD0000' and restart the count, and SHALL take one more checkpoint at the end of the run. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-034 | Purge run parameters and checkpoint policy | error handling | WHEN a checkpoint succeeds and the checkpoints since the last message reach the checkpoint-message frequency, THE Pending Authorization Purge SHALL print 'CHKP SUCCESS: AUTH COUNT - ' with summaries read and the current account ID; WHEN a checkpoint fails, it SHALL print 'CHKP FAILED: DIBSTAT - ' and stop with return code 16. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-035 | Purge run parameters and checkpoint policy | formatting | WHEN the debug flag is 'Y', THE Pending Authorization Purge SHALL print a debug line before each summary read, detail read, detail delete and summary delete. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-036 | Purge expired authorizations in batch | design note | WHEN the purge job runs with this control card, THE Expired Authorization Purge SHALL take a database checkpoint once more than 1 account summary ('00001') has been processed since the last one, report every checkpoint ('00001'), and, because the last value is 'Y', print debug messages for each record read and deleted. | medium | app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:20-25, app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:36-37, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-164 |

### Worked examples

- CAPAM-BR-030: Parameter card = '00,00001,00001,Y'; Run date = 1 Feb 2025 → The log shows the card and today's date 25032.
- CAPAM-BR-031: Expiry days parameter = 'AB' → Expiry threshold is 5 days.
- CAPAM-BR-031: Expiry days parameter = '00' → Expiry threshold is 0 days, so every authorization dated today or earlier is purged.
- CAPAM-BR-032: Checkpoint frequency = blank; Checkpoint-message frequency = blank; Debug flag = 'X' → Checkpoint frequency 5, message every 10 checkpoints, debug 'N'.
- CAPAM-BR-034: Checkpoint-message frequency = 10; Successful checkpoints = 10 → 'CHKP SUCCESS: AUTH COUNT - ' is printed and the counter restarts.
- CAPAM-BR-034: Checkpoint IMS status = not blank → 'CHKP FAILED: DIBSTAT - ' is printed and the job ends with return code 16.
- CAPAM-BR-035: Debug flag = 'Y' → Lines such as 'DEBUG: AUTH DTL DLET : ' with the account ID appear in the log.
- CAPAM-BR-036: debug flag on control card = Y → The job log shows lines such as 'DEBUG: AUTH SMRY READ : ' and, at every checkpoint, 'CHKP SUCCESS: AUTH COUNT - '
- CAPAM-BR-036: debug flag on control card = blank → The flag is set to 'N' and no debug lines are printed

## Decision tables

None.

## Design notes

- CAPAM-BR-030: Read the run parameters from the job's parameters or configuration at start-up, take today's date as the run date, and log both.
- CAPAM-BR-033: Periodic commits of the purge's progress with a recorded restart position (the last account processed), taken after more summaries than the checkpoint frequency and at the end of the run.
- CAPAM-BR-036: The scheduled job's parameters set checkpoint frequency 1, checkpoint-message frequency 1 and debug 'Y'. Keep them as job configuration, not code.

## Open questions

- SME-032: The authorization purge job takes run parameters (00, 00001, 00001 and a trailing Y). What does each of these values control, especially the optional behaviour switched on by the trailing Y, and must the new system keep them? (Card authorization business analyst) On CAPAM-BR-036, CAPAM-BR-031.
- SME-033: After the purge, when should an account's pending-authorization summary be deleted: only when it has no approved and no declined authorizations left? Today the rule checks the approved count twice, which looks like a typo for the declined count, so a summary that still has declined authorizations can be deleted. (Card operations manager) On CAPAM-BR-036, CAPAM-BR-031.
- SME-034: An authorization's age is worked out by subtracting dates held as year plus day-of-year. Should the new system count the age in true calendar days, including across a year end? (Card authorization business analyst) On CAPAM-BR-036, CAPAM-BR-031.
- SME-035: When the purge reduces a summary's approved and declined counts and amounts but keeps the summary, must the reduced totals be saved? Today they are never written back, so the stored summary still includes the purged authorizations. (Card operations manager) On CAPAM-BR-036, CAPAM-BR-031.
- SME-036: How often must the authorization purge save its progress (checkpoint), and how should it restart after a failure? (Batch operations) On CAPAM-BR-036, CAPAM-BR-031.
- SME-037: Is 5 days still the right default retention period before a pending authorization expires? And should the purge checkpoint every N summaries, rather than every N+1 as it does today? (Card operations manager) On CAPAM-BR-035.
- DEF-095: Is this intended? The checkpoint ID counter is never incremented, so every checkpoint has the same ID 'RMAD0000', which weakens restart. Also the checkpoint frequency is a text field compared with an 8-digit count, so the comparison is made as text ('00000006' against '5 ') and a mid-run checkpoint may not happen until far more summaries than intended have been processed. (Subject-matter expert) On CAPAM-BR-031, CAPAM-BR-035.
- DEF-123: Confirm this is deliberate: The control card sets expiry to 0 days, so each run purges every pending authorization, including those made today, instead of using the program's 5-day default. Together with debug 'Y' and a checkpoint after almost every record, it looks like test settings left in the job. (Subject-matter expert) On CAPAM-BR-036.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (11 in all).
