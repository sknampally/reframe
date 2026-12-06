# Requirements: Stop the export on any file error (MDLBM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk high

## Introduction

Stops the branch migration export with a clear message as soon as any source data or the export output cannot be opened, read or written. That way the operator knows the export is incomplete and must not be used. It must never let a failed run look like a successful one.

**User story:** As a branch migration operator, I want the export to stop with a clear message on any open, read or write failure, so that I know the export file is not complete and must not be used.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C06-N-01**: If any source data or the export output cannot be opened, the system shall stop before exporting anything, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-021)
- **MDLBM-C06-N-02**: If reading source data or writing an export record fails, the system shall stop the export at once, reporting 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-022)
- **MDLBM-C06-N-03**: When an export stops on a failure, the system shall write no further records, keep those already written without rollback, and end the run as failed so that the incomplete export is not used. (restates MDLBM-REQ-F-023)

## Requirements

### Requirement 1: MDLBM-REQ-F-021 (error handling)

**Business need (MDLBM-C06-N-01):** If any source data or the export output cannot be opened, the system shall stop before exporting anything, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'.

**As built today:** If any of the five input files or the export file cannot be opened (status other than '00'), then the system shall display 'ERROR: Cannot open <file>, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend before exporting anything.

#### Acceptance criteria

1. If any of the five input files or the export file cannot be opened (status other than '00'), then the system shall display 'ERROR: Cannot open <file>, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend before exporting anything. (rules MDLBM-BR-021)
2. GIVEN the account data cannot be opened when the export starts (status other than '00') WHEN the export runs THEN the log shows 'ERROR: Cannot open <file>, Status: ' with the account file's name and status, followed by 'CBEXPORT: ABENDING PROGRAM'; the run ends as failed and no export record has been written (MDLBM-C06-AC-02; MDLBM-BR-021)

### Requirement 2: MDLBM-REQ-F-022 (error handling)

**Business need (MDLBM-C06-N-02):** If reading source data or writing an export record fails, the system shall stop the export at once, reporting 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status and then 'CBEXPORT: ABENDING PROGRAM'.

**As built today:** If reading any input file returns a status other than '00' or end of file '10', or writing an export record returns a status other than '00', then the system shall display 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend.

#### Acceptance criteria

1. If reading any input file returns a status other than '00' or end of file '10', or writing an export record returns a status other than '00', then the system shall display 'ERROR: Reading <file>, Status: ' or 'ERROR: Writing export record, Status: ' with the status, then 'CBEXPORT: ABENDING PROGRAM', and abend. (rules MDLBM-BR-022)
2. GIVEN the export has written several customer records, and reading the next customer returns a status other than '00' or '10' WHEN the export continues THEN the log shows 'ERROR: Reading <file>, Status: ' with the customer file's name and status, followed by 'CBEXPORT: ABENDING PROGRAM', and the run ends as failed (MDLBM-C06-AC-03; MDLBM-BR-022)
3. GIVEN writing an export record returns a status other than '00' WHEN the export tries to write that record THEN the log shows 'ERROR: Writing export record, Status: ' with the status, followed by 'CBEXPORT: ABENDING PROGRAM', and the run ends as failed (MDLBM-C06-AC-04; MDLBM-BR-022)

### Requirement 3: MDLBM-REQ-F-023 (error handling)

**Business need (MDLBM-C06-N-03):** When an export stops on a failure, the system shall write no further records, keep those already written without rollback, and end the run as failed so that the incomplete export is not used.

**As built today:** If a read or write fails during the export, then the system shall export no further records and shall leave the records already written in the export file, with no rollback.

#### Acceptance criteria

1. If a read or write fails during the export, then the system shall export no further records and shall leave the records already written in the export file, with no rollback. (rules MDLBM-BR-023)
2. GIVEN Write status on record 120: '22' WHEN the Branch Migration Export processes these inputs THEN The job abends; records 1-119 remain in the export file and no counts summary is shown. (MDLBM-C06-AC-01; MDLBM-BR-023)
