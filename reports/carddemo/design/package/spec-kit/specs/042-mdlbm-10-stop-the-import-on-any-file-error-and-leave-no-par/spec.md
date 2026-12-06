# Feature specification: Stop the import on any file error and leave no partial files

**Feature:** MDLBM-C10 · Master Data Loading and Branch Migration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (MDLBM-C10)

As a branch migration operator, I want the import to stop with a clear message on any open, read or write failure and its new files removed, so that a failed run leaves no partial import data catalogued.

Stops the branch migration import with a clear message when the export or any output cannot be opened, read or written. It also removes the import outputs the run was creating, so a failed run leaves no partial import data behind. A failed import must never look usable.

**Acceptance scenarios:**

1. **Given** Export read status: '10', **when** the import processes these inputs, **then** Normal end of file; the import finishes and prints its totals. (MDLBM-C10-AC-01)
2. **Given** Record type: 'A'; Account write status: '00', **when** the import processes these inputs, **then** Account record written; accounts imported count goes up by 1. (MDLBM-C10-AC-02)
3. **Given** record type: 'C'; customer file status: '00', **when** the Branch Migration Import processes these inputs, **then** The customer record is written and counted. (MDLBM-C10-AC-03)
4. **Given** Step result: ends normally, **when** the import job processes these inputs, **then** All five new files are catalogued. (MDLBM-C10-AC-04)
5. **Given** Step result: abends, **when** the import job processes these inputs, **then** The five new files are deleted. (MDLBM-C10-AC-05)
6. **Given** the export can be opened but the error output cannot be opened with status '00', **when** the import starts, **then** the log shows 'ERROR: Cannot open <file name>, Status: ' with the error file's name and status, then 'CBIMPORT: ABENDING PROGRAM'; the run ends as failed and no export record has been read or routed (MDLBM-C10-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C10-N-01**: If the export or any import output (customer, account, cross-reference, transaction, card, error) cannot be opened, the system shall stop before processing any record, reporting 'ERROR: Cannot open <file name>, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-036)
- **MDLBM-C10-N-02**: If reading the export fails with anything other than success or end of data, the system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status. (restates MDLBM-REQ-F-037)
- **MDLBM-C10-N-03**: If writing a customer, account, cross-reference, transaction or card record fails, the system shall stop the import, reporting 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'. (restates MDLBM-REQ-F-038)
- **MDLBM-C10-N-04**: When an import fails, the system shall discard the customer, account, cross-reference, transaction and error outputs the run was creating, so that no partial import data is left for use. (restates MDLBM-REQ-F-038, MDLBM-REQ-F-039)

## Requirements

### Functional requirements

- **MDLBM-REQ-F-036** (error handling): If the export or any import output (customer, account, cross-reference, transaction, card, error) cannot be opened, the system shall stop before processing any record, reporting 'ERROR: Cannot open <file name>, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'. *As built today:* If the export file or any output file (customer, account, cross-reference, transaction, card, error) cannot be opened with status '00', then the system shall display 'ERROR: Cannot open <file name>, Status: ' with the status, display 'CBIMPORT: ABENDING PROGRAM' and abend before any record is processed. Rules: MDLBM-BR-047.
- **MDLBM-REQ-F-037** (error handling): If reading the export fails with anything other than success or end of data, the system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status. *As built today:* If reading the export file returns a status other than '00' (success) or '10' (end of file), then the system shall display 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and end the run abnormally. Rules: MDLBM-BR-048, MDLBM-BR-049.
- **MDLBM-REQ-F-038** (business rule): If writing a customer, account, cross-reference, transaction or card record fails, the system shall stop the import, reporting 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM'. When an import fails, the system shall discard the customer, account, cross-reference, transaction and error outputs the run was creating, so that no partial import data is left for use. *As built today:* If writing a customer, account, cross-reference, transaction or card record returns a status other than '00', then the system shall display 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM', and end the run abnormally without undoing records already written. Rules: MDLBM-BR-050, MDLBM-BR-051, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056, MDLBM-BR-032.
- **MDLBM-REQ-F-039** (error handling): When an import fails, the system shall discard the customer, account, cross-reference, transaction and error outputs the run was creating, so that no partial import data is left for use. *As built today:* When the import step ends abnormally, the system shall delete the customer, account, cross-reference, transaction and error files it was creating, so that a failed run leaves no partial import files catalogued. Rules: MDLBM-BR-057, MDLBM-BR-029.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-047 | Import run is all-or-nothing on I/O failure | error handling | WHEN the export file or any output file (customer, account, cross-reference, transaction, card, error) cannot be opened with status '00', THE import SHALL display 'ERROR: Cannot open <file name>, Status: ' with the status, display 'CBIMPORT: ABENDING PROGRAM' and abend before any record is processed. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-048 | Process every export record until end | error handling | WHEN reading the export file returns a status other than '00' or '10', THE Branch Migration Import SHALL display 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and end the run abnormally. | medium | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:259-267 |
| MDLBM-BR-049 | Import run is all-or-nothing on I/O failure | error handling | WHEN reading the export file returns a status other than '00' (success) or '10' (end of file), THE import SHALL display 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-050 | Write imported account record | error handling | WHEN writing a customer, account, cross-reference, transaction or card record fails (file status not '00'), THE Branch Migration Import SHALL display 'ERROR: Writing <type> record, Status: ' with the status and 'CBIMPORT: ABENDING PROGRAM', and end the run abnormally. | high | app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:352-369, app/cbl/CBIMPORT.cbl:372-399 |
| MDLBM-BR-051 | Import run is all-or-nothing on I/O failure | error handling | WHEN writing a customer record (record type 'C') returns a status other than '00', THE import SHALL display 'ERROR: Writing customer record, Status: ' with the status and abend the run; the program does not undo records already written. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-052 | Route account export records | error handling | WHEN writing an account record (record type 'A') returns a status other than '00', THE import SHALL display 'ERROR: Writing account record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-053 | Route card cross-reference export records | error handling | WHEN writing a card cross-reference record (record type 'X') returns a status other than '00', THE import SHALL display 'ERROR: Writing xref record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-054 | Route transaction export records | error handling | WHEN writing a transaction record (record type 'T') returns a status other than '00', THE import SHALL display 'ERROR: Writing transaction record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-055 | Route card export records | error handling | WHEN writing a card record (record type 'D') returns a status other than '00', THE import SHALL display 'ERROR: Writing card record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-056 | Write card cross-reference record | error handling | WHEN writing a cross-reference, card or other entity record returns a status other than '00', THE import SHALL display 'ERROR: Writing <type> record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |
| MDLBM-BR-032 | Route customer export records | business rule | WHEN an export record has record type 'C', THE Branch Migration Import SHALL process it as a customer record, and SHALL end the run abnormally if the customer import file does not return status '00' on the write. | medium | app/cbl/CBIMPORT.cbl:270-274, app/cbl/CBIMPORT.cbl:312-318 |
| MDLBM-BR-057 | Import run is all-or-nothing on I/O failure | error handling | WHEN the import step ends abnormally, THE import job SHALL delete the customer, account, cross-reference, transaction and error files it was creating (disposition NEW,CATLG,DELETE), so a failed run leaves no partial import files catalogued. | high | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| MDLBM-BR-029 | Split export data into normalized import files | design note | THE import job SHALL read AWS.M2.CARDDEMO.EXPORT.DATA and create new catalogued files AWS.M2.CARDDEMO.CUSTDATA.IMPORT (500-byte records), AWS.M2.CARDDEMO.ACCTDATA.IMPORT (300), AWS.M2.CARDDEMO.CARDXREF.IMPORT (50), AWS.M2.CARDDEMO.TRANSACT.IMPORT (350) and AWS.M2.CARDDEMO.IMPORT.ERRORS (132), each deleted if the step fails. | high | app/cbl/CBIMPORT.cbl:37-41, app/cbl/CBIMPORT.cbl:248-256, app/cbl/CBIMPORT.cbl:270-285, app/cbl/CBIMPORT.cbl:288-422 |

### Key entities

- CVACT01Y (file record)
- CVACT02Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CVEXPORT (file record)
- CVTRA05Y (file record)

### Needs clarification

- SME-029: The import writes card records to a card output file, but the job keeps only the customer, account, cross-reference and transaction files. Should the card file be kept, is it meant to be discarded, or is it missing from the job? Should the new import produce a permanent card import file? (Data migration team) On MDLBM-BR-032, MDLBM-BR-048, MDLBM-BR-050, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056, MDLBM-BR-029.
- SME-030: When an import run fails, should its error report be kept for investigation, or deleted along with the other import files? (Data migration team) On MDLBM-BR-032, MDLBM-BR-048, MDLBM-BR-050, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056, MDLBM-BR-029.
- SME-031: After the import stops abnormally, what is the procedure for clearing the partly written import files before running it again? (Batch operations lead) On MDLBM-BR-057.
- DEF-032: Is this intended? The program opens a card output file (CARDOUT), but the only job that runs it defines no CARDOUT DD. Unless the run-time environment allocates the file dynamically, the open fails and the run abends before it reads any record. (Subject-matter expert) On MDLBM-BR-050.
- DEF-072: Is this intended? The program opens a card output file (CARDOUT) but the import job has no CARDOUT DD, so with standard allocation the open fails and every run abends at start-up with 'ERROR: Cannot open CARD-OUTPUT' before any record is imported. (Subject-matter expert) On MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-057.
- DEF-084: Is this intended? Card records ('D') are written to CARDOUT, but the import job defines no CARDOUT DD, so with standard allocation the card file cannot be opened and the run abends at start-up; the program header and JCL also list only customer, account, cross-reference and transaction targets. (Subject-matter expert) On MDLBM-BR-056, MDLBM-BR-029.

### Decision table gaps

- Import outcome by file operation and status: No rule says what happens when writing to the error file fails.
- Import outcome by file operation and status: R47 names the customer, account, cross-reference, transaction and error files as deleted, but not the card output file (CARDOUT); whether a partial card file is left catalogued is not stated.
