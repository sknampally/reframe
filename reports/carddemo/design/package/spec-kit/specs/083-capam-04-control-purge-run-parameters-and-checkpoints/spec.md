# Feature specification: Control purge run parameters and checkpoints

**Feature:** CAPAM-C04 · Card Authorization and Pending Authorization Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CAPAM-C04)

As a batch operator, I want to set the purge's expiry period, checkpoint frequency and debug output with safe defaults, so that the purge can be tuned and restarted safely.

Lets the batch operator set the purge's expiry period, how often it commits progress, how often it reports a checkpoint, and debug output, with safe defaults when a setting is missing. It must take a checkpoint at the set frequency and at the end of the run so the purge can restart safely, and it must stop with return code 16 if a checkpoint fails.

**Acceptance scenarios:**

1. **Given** Parameter card: '00,00001,00001,Y'; Run date: 1 Feb 2025, **when** the Pending Authorization Purge processes these inputs, **then** The log shows the card and today's date 25032. (CAPAM-C04-AC-01)
2. **Given** Expiry days parameter: 'AB', **when** the Pending Authorization Purge processes these inputs, **then** Expiry threshold is 5 days. (CAPAM-C04-AC-02)
3. **Given** Expiry days parameter: '00', **when** the Pending Authorization Purge processes these inputs, **then** Expiry threshold is 0 days, so every authorization dated today or earlier is purged. (CAPAM-C04-AC-03)
4. **Given** Checkpoint frequency: blank; Checkpoint-message frequency: blank; Debug flag: 'X', **when** the Pending Authorization Purge processes these inputs, **then** Checkpoint frequency 5, message every 10 checkpoints, debug 'N'. (CAPAM-C04-AC-04)
5. **Given** Checkpoint-message frequency: 10; Successful checkpoints: 10, **when** the Pending Authorization Purge processes these inputs, **then** 'CHKP SUCCESS: AUTH COUNT - ' is printed and the counter restarts. (CAPAM-C04-AC-05)
6. **Given** Checkpoint IMS status: not blank, **when** the Pending Authorization Purge processes these inputs, **then** 'CHKP FAILED: DIBSTAT - ' is printed and the job ends with return code 16. (CAPAM-C04-AC-06)
7. **Given** Debug flag: 'Y', **when** the Pending Authorization Purge processes these inputs, **then** Lines such as 'DEBUG: AUTH DTL DLET : ' with the account ID appear in the log. (CAPAM-C04-AC-07)
8. **Given** debug flag on control card: Y, **when** the Expired Authorization Purge processes these inputs, **then** The job log shows lines such as 'DEBUG: AUTH SMRY READ : ' and, at every checkpoint, 'CHKP SUCCESS: AUTH COUNT - ' (CAPAM-C04-AC-08)
9. **Given** debug flag on control card: blank, **when** the Expired Authorization Purge processes these inputs, **then** The flag is set to 'N' and no debug lines are printed (CAPAM-C04-AC-09)
10. **Given** checkpoint frequency 5 and 5 summaries processed since the last checkpoint, **when** a 6th summary is processed, **then** a checkpoint with ID 'RMAD0000' is taken and the count of summaries since the last checkpoint restarts (CAPAM-C04-AC-10)
11. **Given** checkpoint frequency 5 and 3 summaries processed since the last checkpoint, **when** the last summary has been processed and the run ends, **then** one more checkpoint is taken before the run ends (CAPAM-C04-AC-11)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C04-N-01**: The system shall start each purge run from today's date and one set of run parameters (expiry days, checkpoint frequency, checkpoint-message frequency, debug flag), and print them as 'CBPAUP0C PARM RECEIVED :' and 'TODAYS DATE :'. (restates CAPAM-REQ-F-029)
- **CAPAM-C04-N-02**: The system shall default the expiry period to 5 days when it is not numeric, the checkpoint frequency to 5 and the checkpoint-message frequency to 10 when they are blank or zero, and the debug flag to 'N' when it is not 'Y'. (restates CAPAM-REQ-F-030, CAPAM-REQ-F-031)
- **CAPAM-C04-N-03**: The system shall commit the purge's progress once more summaries than the checkpoint frequency have been processed since the last checkpoint, and once more at the end of the run, so the purge can restart from its last checkpoint. (restates CAPAM-REQ-N-002)
- **CAPAM-C04-N-04**: The system shall print 'CHKP SUCCESS: AUTH COUNT - ' with the summaries read and the current account ID each time the successful checkpoints reach the checkpoint-message frequency. It shall stop with 'CHKP FAILED: DIBSTAT - ' and return code 16 when a checkpoint fails. (restates CAPAM-REQ-F-032, CAPAM-REQ-F-033)
- **CAPAM-C04-N-05**: The system shall print a debug line before each summary read, detail read, detail delete and summary delete when the debug flag is 'Y'. (restates CAPAM-REQ-F-034)
- **CAPAM-C04-N-06**: The system shall run the scheduled purge with a checkpoint once more than 1 account summary has been processed since the last one, a report of every checkpoint, and debug messages for each record read and deleted. (restates CAPAM-REQ-F-035)

## Requirements

### Functional requirements

- **CAPAM-REQ-F-029** (design note): The system shall start each purge run from today's date and one set of run parameters (expiry days, checkpoint frequency, checkpoint-message frequency, debug flag), and print them as 'CBPAUP0C PARM RECEIVED :' and 'TODAYS DATE :'. *As built today:* When the purge run starts, the system shall take today's date (YYDDD) and read one parameter card giving expiry days, checkpoint frequency, checkpoint-message frequency and debug flag, and print 'CBPAUP0C PARM RECEIVED :' and 'TODAYS DATE :' with them. Rules: CAPAM-BR-030.
- **CAPAM-REQ-F-030** (business rule): The system shall default the expiry period to 5 days when it is not numeric, the checkpoint frequency to 5 and the checkpoint-message frequency to 10 when they are blank or zero, and the debug flag to 'N' when it is not 'Y'. *As built today:* When the expiry-days parameter is numeric, the system shall use it as the expiry threshold, and otherwise it shall use 5 days. Rules: CAPAM-BR-031.
- **CAPAM-REQ-F-031** (business rule): The system shall default the expiry period to 5 days when it is not numeric, the checkpoint frequency to 5 and the checkpoint-message frequency to 10 when they are blank or zero, and the debug flag to 'N' when it is not 'Y'. *As built today:* When the checkpoint frequency is blank, zero or low-values, the system shall use 5, when the checkpoint-message frequency is blank, zero or low-values, it shall use 10, and when the debug flag is not 'Y', it shall set it to 'N'. Rules: CAPAM-BR-032.
- **CAPAM-REQ-N-002** (design note): The system shall commit the purge's progress once more summaries than the checkpoint frequency have been processed since the last checkpoint, and once more at the end of the run, so the purge can restart from its last checkpoint. *As built today:* When the number of summaries processed since the last checkpoint is greater than the checkpoint frequency, the system shall take an IMS checkpoint with ID 'RMAD0000' and restart the count, and shall take one more checkpoint at the end of the run. Rules: CAPAM-BR-033.
- **CAPAM-REQ-F-032** (error handling): The system shall print 'CHKP SUCCESS: AUTH COUNT - ' with the summaries read and the current account ID each time the successful checkpoints reach the checkpoint-message frequency. It shall stop with 'CHKP FAILED: DIBSTAT - ' and return code 16 when a checkpoint fails. *As built today:* When a checkpoint succeeds and the checkpoints since the last message reach the checkpoint-message frequency, the system shall print 'CHKP SUCCESS: AUTH COUNT - ' with summaries read and the current account ID. Rules: CAPAM-BR-034.
- **CAPAM-REQ-F-033** (error handling): The system shall print 'CHKP SUCCESS: AUTH COUNT - ' with the summaries read and the current account ID each time the successful checkpoints reach the checkpoint-message frequency. It shall stop with 'CHKP FAILED: DIBSTAT - ' and return code 16 when a checkpoint fails. *As built today:* If a checkpoint fails, then the system shall print 'CHKP FAILED: DIBSTAT - ' and stop with return code 16. Rules: CAPAM-BR-034.
- **CAPAM-REQ-F-034** (formatting): The system shall print a debug line before each summary read, detail read, detail delete and summary delete when the debug flag is 'Y'. *As built today:* While the debug flag is 'Y', the system shall print a debug line before each summary read, detail read, detail delete and summary delete. Rules: CAPAM-BR-035.
- **CAPAM-REQ-F-035** (design note): The system shall run the scheduled purge with a checkpoint once more than 1 account summary has been processed since the last one, a report of every checkpoint, and debug messages for each record read and deleted. *As built today:* When the purge job runs with the control card '00,00001,00001,Y', the system shall take a database checkpoint once more than 1 account summary has been processed since the last one, report every checkpoint, and print debug messages for each record read and deleted. Rules: CAPAM-BR-036.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-030 | Establish expiry threshold with default | design note | WHEN the purge run starts, THE Pending Authorization Purge SHALL take today's date (YYDDD) and read one parameter card giving expiry days, checkpoint frequency, checkpoint-message frequency and debug flag, and print 'CBPAUP0C PARM RECEIVED :' and 'TODAYS DATE :' with them. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-031 | Establish expiry threshold with default | business rule | WHEN the expiry-days parameter is numeric, THE Pending Authorization Purge SHALL use it as the expiry threshold, otherwise it SHALL use 5 days. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-032 | Purge run parameters and checkpoint policy | business rule | WHEN the checkpoint frequency is blank, zero or low-values, THE Pending Authorization Purge SHALL use 5; WHEN the checkpoint-message frequency is blank, zero or low-values, it SHALL use 10; WHEN the debug flag is not 'Y', it SHALL set it to 'N'. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-033 | Purge run parameters and checkpoint policy | design note | WHEN the number of summaries processed since the last checkpoint is greater than the checkpoint frequency, THE Pending Authorization Purge SHALL take an IMS checkpoint with ID 'RMAD0000' and restart the count, and SHALL take one more checkpoint at the end of the run. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-034 | Purge run parameters and checkpoint policy | error handling | WHEN a checkpoint succeeds and the checkpoints since the last message reach the checkpoint-message frequency, THE Pending Authorization Purge SHALL print 'CHKP SUCCESS: AUTH COUNT - ' with summaries read and the current account ID; WHEN a checkpoint fails, it SHALL print 'CHKP FAILED: DIBSTAT - ' and stop with return code 16. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-035 | Purge run parameters and checkpoint policy | formatting | WHEN the debug flag is 'Y', THE Pending Authorization Purge SHALL print a debug line before each summary read, detail read, detail delete and summary delete. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:183-210, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169 |
| CAPAM-BR-036 | Purge expired authorizations in batch | design note | WHEN the purge job runs with this control card, THE Expired Authorization Purge SHALL take a database checkpoint once more than 1 account summary ('00001') has been processed since the last one, report every checkpoint ('00001'), and, because the last value is 'Y', print debug messages for each record read and deleted. | medium | app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:20-25, app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:36-37, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-164 |

### Key entities

- CIPAUSMY (file record)
- CIPAUDTY (working storage)

### Needs clarification

- SME-032: The authorization purge job takes run parameters (00, 00001, 00001 and a trailing Y). What does each of these values control, especially the optional behaviour switched on by the trailing Y, and must the new system keep them? (Card authorization business analyst) On CAPAM-BR-036, CAPAM-BR-031.
- SME-033: After the purge, when should an account's pending-authorization summary be deleted: only when it has no approved and no declined authorizations left? Today the rule checks the approved count twice, which looks like a typo for the declined count, so a summary that still has declined authorizations can be deleted. (Card operations manager) On CAPAM-BR-036, CAPAM-BR-031.
- SME-034: An authorization's age is worked out by subtracting dates held as year plus day-of-year. Should the new system count the age in true calendar days, including across a year end? (Card authorization business analyst) On CAPAM-BR-036, CAPAM-BR-031.
- SME-035: When the purge reduces a summary's approved and declined counts and amounts but keeps the summary, must the reduced totals be saved? Today they are never written back, so the stored summary still includes the purged authorizations. (Card operations manager) On CAPAM-BR-036, CAPAM-BR-031.
- SME-036: How often must the authorization purge save its progress (checkpoint), and how should it restart after a failure? (Batch operations) On CAPAM-BR-036, CAPAM-BR-031.
- SME-037: Is 5 days still the right default retention period before a pending authorization expires? And should the purge checkpoint every N summaries, rather than every N+1 as it does today? (Card operations manager) On CAPAM-BR-035.
- DEF-095: Is this intended? The checkpoint ID counter is never incremented, so every checkpoint has the same ID 'RMAD0000', which weakens restart. Also the checkpoint frequency is a text field compared with an 8-digit count, so the comparison is made as text ('00000006' against '5 ') and a mid-run checkpoint may not happen until far more summaries than intended have been processed. (Subject-matter expert) On CAPAM-BR-031, CAPAM-BR-035.
- DEF-123: Confirm this is deliberate: The control card sets expiry to 0 days, so each run purges every pending authorization, including those made today, instead of using the program's 5-day default. Together with debug 'Y' and a checkpoint after almost every record, it looks like test settings left in the job. (Subject-matter expert) On CAPAM-BR-036.

### Decision table gaps

None.
