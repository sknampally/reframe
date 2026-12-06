# Requirements: Control purge run parameters and checkpoints (CAPAM-C04)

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
