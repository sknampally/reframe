# Feature specification: Stop the export on any file error

**Feature:** MDLBM-C06 · Master Data Loading and Branch Migration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (MDLBM-C06)

As a branch migration operator, I want the export to stop with a clear message on any open, read or write failure, so that I know the export file is not complete and must not be used.

Stops the branch migration export with a clear message as soon as any source data or the export output cannot be opened, read or written. That way the operator knows the export is incomplete and must not be used. It must never let a failed run look like a successful one.

**Acceptance scenarios:**

1. **Given** Write status on record 120: '22', **when** the Branch Migration Export processes these inputs, **then** The job abends; records 1-119 remain in the export file and no counts summary is shown. (MDLBM-C06-AC-01)
2. **Given** the account data cannot be opened when the export starts (status other than '00'), **when** the export runs, **then** the log shows 'ERROR: Cannot open <file>, Status: ' with the account file's name and status, followed by 'CBEXPORT: ABENDING PROGRAM'; the run ends as failed and no export record has been written (MDLBM-C06-AC-02)
3. **Given** the export has written several customer records, and reading the next customer returns a status other than '00' or '10', **when** the export continues, **then** the log shows 'ERROR: Reading <file>, Status: ' with the customer file's name and status, followed by 'CBEXPORT: ABENDING PROGRAM', and the run ends as failed (MDLBM-C06-AC-03)
4. **Given** writing an export record returns a status other than '00', **when** the export tries to write that record, **then** the log shows 'ERROR: Writing export record, Status: ' with the status, followed by 'CBEXPORT: ABENDING PROGRAM', and the run ends as failed (MDLBM-C06-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C06-N-01**: If any source data or the export output cannot be opened, the system shall stop before exporting anything, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-021)
- **MDLBM-C06-N-02**: If reading source data or writing an export record fails, the system shall stop the export at once, reporting 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-022)
- **MDLBM-C06-N-03**: When an export stops on a failure, the system shall write no further records, keep those already written without rollback, and end the run as failed so that the incomplete export is not used. (restates MDLBM-REQ-F-023)

## Requirements

### Functional requirements

- **MDLBM-REQ-F-021** (error handling): If any source data or the export output cannot be opened, the system shall stop before exporting anything, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'. *As built today:* If any of the five input files or the export file cannot be opened (status other than '00'), then the system shall display 'ERROR: Cannot open <file>, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend before exporting anything. Rules: MDLBM-BR-021.
- **MDLBM-REQ-F-022** (error handling): If reading source data or writing an export record fails, the system shall stop the export at once, reporting 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'. *As built today:* If reading any input file returns a status other than '00' or end of file '10', or writing an export record returns a status other than '00', then the system shall display 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend. Rules: MDLBM-BR-022.
- **MDLBM-REQ-F-023** (error handling): When an export stops on a failure, the system shall write no further records, keep those already written without rollback, and end the run as failed so that the incomplete export is not used. *As built today:* If a read or write fails during the export, then the system shall export no further records and shall leave the records already written in the export file, with no rollback. Rules: MDLBM-BR-023.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-021 | Export is all-or-nothing on any file error | error handling | WHEN any of the five input files or the export file cannot be opened (status other than '00'), THE Branch Migration Export SHALL display 'ERROR: Cannot open <file>, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend before exporting anything. | medium | app/cbl/CBEXPORT.cbl:198-240, app/cbl/CBEXPORT.cbl:258-266, app/cbl/CBEXPORT.cbl:301-307, app/cbl/CBEXPORT.cbl:576-579 |
| MDLBM-BR-022 | Export each customer record | error handling | WHEN reading any input file returns a status other than '00' or end of file '10', or writing an export record returns a status other than '00', THE Branch Migration Export SHALL display 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend. | high | app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373, app/cbl/CBEXPORT.cbl:376-428 |
| MDLBM-BR-023 | Export is all-or-nothing on any file error | error handling | WHEN a read or write fails during the export, THE Branch Migration Export SHALL abend and export no further records, but SHALL leave the records already written in the export file (there is no rollback). | medium | app/cbl/CBEXPORT.cbl:198-240, app/cbl/CBEXPORT.cbl:258-266, app/cbl/CBEXPORT.cbl:301-307, app/cbl/CBEXPORT.cbl:576-579 |

### Key entities

- CVACT01Y (file record)
- CVACT02Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CVEXPORT (file record)
- CVTRA05Y (file record)

### Needs clarification

- SME-023: Every export record carries branch '0001' and region 'NORTH'. Should these stay fixed, come from each customer or account, or be supplied as run parameters? (Data migration lead) On MDLBM-BR-022.
- SME-024: Does the export's record sequence number start at 1 on every run? (Data migration team) On MDLBM-BR-022.
- SME-025: The export carries customer SSNs and card CVV codes in clear text. Must these be exported, and if so, should they be masked or otherwise protected? (Security team) On MDLBM-BR-022.
- SME-026: The export writes to an existing export file. Should each run replace its old contents or add to them? (Batch operations team) On MDLBM-BR-022.
- SME-027: If the export stops abnormally on a read or write failure, what should happen to the partly written export file, and how should the export be restarted? (Batch operations team) On MDLBM-BR-022.
- SME-028: Online users and other batch jobs may change the data while the export runs. Must the export give a consistent snapshot of all five entities at one point in time? (Architecture team) On MDLBM-BR-022.
- DEF-091: Confirm this is deliberate: The timestamp always ends in '.00': the hundredths of a second read from the clock are dropped, so every record shows whole seconds only. (Subject-matter expert) On MDLBM-BR-022.
- DEF-160: Is this intended? The abend routine calls CEE3ABD without the abend code and timing parameters that the other CardDemo batch programs pass, so the abend code reported is unpredictable. (Subject-matter expert) On MDLBM-BR-023.

### Decision table gaps

- Export outcome by file operation and status: No rule says what the export does if closing a file fails at the end of the run.
