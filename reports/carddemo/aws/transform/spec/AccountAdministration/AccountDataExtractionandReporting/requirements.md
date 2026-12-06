# Account Data Extraction and Reporting — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Account Data File Format Conversion
As a batch operations team, I want every account in the account master reformatted into three sequential account extracts so that downstream consumers receive account data in reformatted, array and variable-record layouts.

**Restart/Recovery:** Each extract is newly created by the run and kept only when the run ends successfully. If the run fails, all extracts are deleted, so no partial extract survives and the job can be rerun from the beginning.

### Requirements

REQ-F-001: [Ubiquitous] The system shall read the account master data store (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) and create three new account extracts: the account extract file (AWS.M2.CARDDEMO.ACCTDATA.PSCOMP); the account array file (AWS.M2.CARDDEMO.ACCTDATA.ARRYPS); and the account VB record file (AWS.M2.CARDDEMO.ACCTDATA.VBPS).

REQ-F-002: [Event-driven] When an account is read successfully from the account data store (ACCTFILE-FILE), the system shall set the application result to 0, then in order: populate the account outputs; write the account output record; write the array record; write the first variable record; and write the second variable record. After the second variable record is written, the system shall continue with the next account.

REQ-F-003: [Event-driven] When an account has been read successfully, the system shall copy these account attributes unchanged into the account output record: account identifier; active status; current balance; credit limit; cash credit limit; open date; expiration date; current-cycle credit; and group identifier.

REQ-F-004: [Event-driven] When an account has been read successfully, the system shall convert the account reissue date through the date formatting routine with input format type '2' and output format type '2', and shall store the converted date as the reissue date on the account output record.

REQ-F-005: [Event-driven] When the account's current-cycle debit is zero, the system shall set the current-cycle debit on the account output record to 2525.00.

REQ-F-006: [Event-driven] When an account has been read successfully, the system shall set the array record's account identifier from the account identifier and set the cycle balance of array slots 1 and 2 from the account's current balance.

REQ-F-007: [Event-driven] When an account has been read successfully, the system shall set the array record's cycle debit to the fixed amount 1005.00 in slot 1 and to the fixed amount 1525.00 in slot 2.

REQ-F-008: [Event-driven] When an account has been read successfully, the system shall set array slot 3 to a fixed cycle balance of -1025.00 and a fixed cycle debit of -2500.00, and shall leave array slots 4 and 5 at their cleared values.

REQ-F-009: [Event-driven] When an account record is read successfully, the system shall clear the first variable record and then populate it with the account identifier and active status as the status extract record.

REQ-F-010: [Event-driven] When an account record is read successfully, the system shall populate the second variable record, which is the balance extract record, with the account identifier, current balance, credit limit and reissue year. The reissue year is the leading year portion of the account reissue date.

REQ-F-011: [Event-driven] When the account extract records have been populated, the system shall write the status extract record to the account VB record file. After that write, the system shall write the balance extract record to the account VB record file.

REQ-F-012: [Unwanted] If writing the status extract record returns a status other than '00' or '10', the system shall end the run abnormally.

REQ-F-013: [Unwanted] If writing the balance extract record returns a status other than '00' or '10', the system shall end the run abnormally.


### Non-Functional Requirements

REQ-N-001: [Ubiquitous] The system shall read the account master data store with shared read access, so that other users can access the account master data store while the extraction runs.

REQ-N-002: [Unwanted] If the extraction run fails, the system shall delete the account extract file, the account array file and the account VB record file, so that no partial extract survives a failed run. The extracts shall be retained only when the run ends successfully.


### Open Questions

OQ-001: The rules do not state what value the output current-cycle debit receives when the account's current-cycle debit is non-zero. Should the account's current-cycle debit be carried over unchanged, or is this a legacy gap? — Owner: business analyst, account data

OQ-002: The array record sets fixed cycle debits of 1005.00 and 1525.00, and slot 3 receives a fixed balance of -1025.00 and a fixed debit of -2500.00. These fixed debit and balance values, and the fixed 2525.00 default debit, have no stated business purpose. Are they test data that must be preserved in the modernized extract? — Owner: data owner, account extracts

OQ-003: The rules do not explicitly state which of the three extracts receives the account output record and which receives the array record. Confirm the mapping of each record type to the account extract file and the account array file. — Owner: integration team

OQ-004: A write status of '10' (end of data) is accepted as non-failing for the variable record writes. Should the modernized system treat this status as a successful write? — Owner: technical lead


---


## 2. Transaction Category Balance Report
As a batch operations team, I want the transaction category balance backup sorted and formatted into a readable balance report so that category balances are ready for review in account, transaction type and category order.

**Restart/Recovery:** The report is kept only when the reporting step succeeds. If the step fails, the report is deleted and no partial report is kept.

### Requirements

REQ-F-014: [Event-driven] When the new category balance backup has been produced in the Tcatbalf backup file (AWS.M2.CARDDEMO.TCATBALF.BKUP), the system shall sort the records of the Tcatbalf backup file in ascending order by account id, then transaction type code, then category code.

REQ-F-015: [Ubiquitous] The system shall format each sorted record as the account id, the transaction type code and the category code, each followed by a space, then the category balance edited with the pattern `TTTTTTTTT.TT`, then 9 trailing spaces.

REQ-F-016: [Ubiquitous] The system shall read the account id as an 11-digit zoned-decimal value, the transaction type code as a 2-character value, the category code as a 4-digit zoned-decimal value and the category balance as an 11-digit zoned-decimal value from each Tcatbalf backup file record.

REQ-F-017: [Event-driven] When the sort and formatting complete successfully, the system shall store the formatted records in the Category balance report file (AWS.M2.CARDDEMO.TCATBALF.REPT) and keep that report.


### Non-Functional Requirements

REQ-N-003: [Unwanted] If the reporting step fails, then the system shall delete the Category balance report file so that no partial report is kept.


### Open Questions

OQ-005: The balance edit pattern is stated as `TTTTTTTTT.TT`. What display format does this pattern stand for, including how leading zeros and negative balances must appear in the report? — Owner: business analyst / finance reporting

OQ-006: The rules for this data path cover only the sort-and-report outcome. They do not state any behavior for producing the category balance backup from the Category balance data store. Should the backup production be specified as part of this data path? — Owner: batch operations team


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
