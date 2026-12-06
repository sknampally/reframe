# Requirements: Stop the import on any file error and leave no partial files (MDLBM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk high

## Introduction

Stops the branch migration import with a clear message when the export or any output cannot be opened, read or written. It also removes the import outputs the run was creating, so a failed run leaves no partial import data behind. A failed import must never look usable.

**User story:** As a branch migration operator, I want the import to stop with a clear message on any open, read or write failure and its new files removed, so that a failed run leaves no partial import data catalogued.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C10-N-01**: If the export or any import output (customer, account, cross-reference, transaction, card, error) cannot be opened, the system shall stop before processing any record, reporting 'ERROR: Cannot open <file name>, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-036)
- **MDLBM-C10-N-02**: If reading the export fails with anything other than success or end of data, the system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status. (restates MDLBM-REQ-F-037)
- **MDLBM-C10-N-03**: If writing a customer, account, cross-reference, transaction or card record fails, the system shall stop the import, reporting 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-038)
- **MDLBM-C10-N-04**: When an import fails, the system shall discard the customer, account, cross-reference, transaction and error outputs the run was creating, so that no partial import data is left for use. (restates MDLBM-REQ-F-038, MDLBM-REQ-F-039)

## Requirements

### Requirement 1: MDLBM-REQ-F-036 (error handling)

**Business need (MDLBM-C10-N-01):** If the export or any import output (customer, account, cross-reference, transaction, card, error) cannot be opened, the system shall stop before processing any record, reporting 'ERROR: Cannot open <file name>, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'.

**As built today:** If the export file or any output file (customer, account, cross-reference, transaction, card, error) cannot be opened with status '00', then the system shall display 'ERROR: Cannot open <file name>, Status: ' with the status, display 'CBIMPORT: ABENDING PROGRAM' and abend before any record is processed.

#### Acceptance criteria

1. If the export file or any output file (customer, account, cross-reference, transaction, card, error) cannot be opened with status '00', then the system shall display 'ERROR: Cannot open <file name>, Status: ' with the status, display 'CBIMPORT: ABENDING PROGRAM' and abend before any record is processed. (rules MDLBM-BR-047)
2. GIVEN the export can be opened but the error output cannot be opened with status '00' WHEN the import starts THEN the log shows 'ERROR: Cannot open <file name>, Status: ' with the error file's name and status, then 'CBIMPORT: ABENDING PROGRAM'; the run ends as failed and no export record has been read or routed (MDLBM-C10-AC-06; MDLBM-BR-047)

### Requirement 2: MDLBM-REQ-F-037 (error handling)

**Business need (MDLBM-C10-N-02):** If reading the export fails with anything other than success or end of data, the system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status.

**As built today:** If reading the export file returns a status other than '00' (success) or '10' (end of file), then the system shall display 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and end the run abnormally.

#### Acceptance criteria

1. If reading the export file returns a status other than '00' (success) or '10' (end of file), then the system shall display 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and end the run abnormally. (rules MDLBM-BR-048, MDLBM-BR-049)
2. GIVEN Export read status: '10' WHEN the import processes these inputs THEN Normal end of file; the import finishes and prints its totals. (MDLBM-C10-AC-01; MDLBM-BR-049)

### Requirement 3: MDLBM-REQ-F-038 (business rule)

**Business need (MDLBM-C10-N-03, MDLBM-C10-N-04):** If writing a customer, account, cross-reference, transaction or card record fails, the system shall stop the import, reporting 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'. When an import fails, the system shall discard the customer, account, cross-reference, transaction and error outputs the run was creating, so that no partial import data is left for use.

**As built today:** If writing a customer, account, cross-reference, transaction or card record returns a status other than '00', then the system shall display 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM', and end the run abnormally without undoing records already written.

#### Acceptance criteria

1. If writing a customer, account, cross-reference, transaction or card record returns a status other than '00', then the system shall display 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM', and end the run abnormally without undoing records already written. (rules MDLBM-BR-050, MDLBM-BR-051, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056, MDLBM-BR-032)
2. GIVEN Record type: 'A'; Account write status: '00' WHEN the import processes these inputs THEN Account record written; accounts imported count goes up by 1. (MDLBM-C10-AC-02; MDLBM-BR-052)
3. GIVEN record type: 'C'; customer file status: '00' WHEN the Branch Migration Import processes these inputs THEN The customer record is written and counted. (MDLBM-C10-AC-03; MDLBM-BR-032)

### Requirement 4: MDLBM-REQ-F-039 (error handling)

**Business need (MDLBM-C10-N-04):** When an import fails, the system shall discard the customer, account, cross-reference, transaction and error outputs the run was creating, so that no partial import data is left for use.

**As built today:** When the import step ends abnormally, the system shall delete the customer, account, cross-reference, transaction and error files it was creating, so that a failed run leaves no partial import files catalogued.

#### Acceptance criteria

1. When the import step ends abnormally, the system shall delete the customer, account, cross-reference, transaction and error files it was creating, so that a failed run leaves no partial import files catalogued. (rules MDLBM-BR-057, MDLBM-BR-029)
2. GIVEN Step result: ends normally WHEN the import job processes these inputs THEN All five new files are catalogued. (MDLBM-C10-AC-04; MDLBM-BR-029)
3. GIVEN Step result: abends WHEN the import job processes these inputs THEN The five new files are deleted. (MDLBM-C10-AC-05; MDLBM-BR-029)
