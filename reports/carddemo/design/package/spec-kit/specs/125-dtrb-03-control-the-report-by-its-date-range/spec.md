# Feature specification: Control the report by its date range

**Feature:** DTRB-C03 · Daily Transaction Reporting and Backup · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (DTRB-C03)

As an operations team member, I want the date parameter to set the reporting range, so that the daily transaction report covers only transactions processed on or between the start and end dates.

The date parameter sets the start and end dates of the daily transaction report, so that operations and finance get a report for exactly the period they asked for. The report must include only transactions processed on or between those dates. It must produce nothing when no dates are given, and it must fail clearly when the dates cannot be read.

**Acceptance scenarios:**

1. **Given** date parameter file: empty, **when** the Daily Transaction Report processes these inputs, **then** The report file is created with no lines (DTRB-C03-AC-01)
2. **Given** date parameter read status: 35, **when** the Daily Transaction Report processes these inputs, **then** 'ERROR READING DATEPARM FILE' is displayed and the job abends with code 999 (DTRB-C03-AC-02)
3. **Given** start date: 2022-01-01; end date: 2022-07-06; processing timestamp: 2022-03-15-10.22.01.000000, **when** the Daily Transaction Report processes these inputs, **then** The transaction is printed and added to the totals (DTRB-C03-AC-03)
4. **Given** the date parameter is read successfully with start date 2022-01-01 and end date 2022-07-06, **when** the daily transaction report runs, **then** the run log shows 'Reporting from 2022-01-01 to 2022-07-06', the report header shows 'Date Range:' 2022-01-01 to 2022-07-06, and transactions processed on 2022-01-01 and on 2022-07-06 are both within the reporting range (DTRB-C03-AC-04)
5. **Given** the reporting range is 2022-01-01 to 2022-07-06, and the input holds transaction T1 processed 2022-03-15, then T2 processed 2022-07-07, then T3 processed 2022-04-01, **when** the daily transaction report runs, **then** T1 is reported; T2 and T3 are not reported; and no final 'Page Total' line and no 'Grand Total' line are printed (DTRB-C03-AC-05)
6. **Given** the reporting range is 2022-01-01 to 2022-07-06 and the first transaction in the input was processed 2021-12-31, **when** the daily transaction report runs, **then** no transaction is reported and no final 'Page Total' line and no 'Grand Total' line are printed (DTRB-C03-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTRB-C03-N-01**: The system shall take the reporting start and end dates from the date parameter, announce 'Reporting from <start> to <end>', and show the same dates as the report header's 'Date Range:'. (restates DTRB-REQ-F-010)
- **DTRB-C03-N-02**: When no date parameter is supplied, the system shall produce no report: no transactions read and no lines, headers or totals written. (restates DTRB-REQ-F-011)
- **DTRB-C03-N-03**: If the date parameter cannot be read, the system shall stop the run with abend code 999, showing 'ERROR READING DATEPARM FILE' and the read status. (restates DTRB-REQ-F-012)
- **DTRB-C03-N-04**: The system shall report and total only transactions whose processing date is on or between the start and end dates. At the first transaction outside that range it shall stop reporting, list none of the remaining transactions, and print no final page total or grand total. (restates DTRB-REQ-F-013, DTRB-REQ-F-014)

## Requirements

### Functional requirements

- **DTRB-REQ-F-010** (business rule): The system shall take the reporting start and end dates from the date parameter, announce 'Reporting from <start> to <end>', and show the same dates as the report header's 'Date Range:'. *As built today:* When the date parameter record is read successfully, the system shall display 'Reporting from <start> to <end>' and use those dates as the inclusive reporting range and as the 'Date Range:' shown in the report header. Rules: DTRB-BR-009.
- **DTRB-REQ-F-011** (business rule): When no date parameter is supplied, the system shall produce no report: no transactions read and no lines, headers or totals written. *As built today:* When the date parameter file is empty, the system shall read no transactions and write no report lines, headers or totals. Rules: DTRB-BR-010.
- **DTRB-REQ-F-012** (error handling): If the date parameter cannot be read, the system shall stop the run with abend code 999, showing 'ERROR READING DATEPARM FILE' and the read status. *As built today:* If reading the date parameter file returns any status other than success or end of file, then the system shall display 'ERROR READING DATEPARM FILE' with the file status and abend with code 999. Rules: DTRB-BR-011.
- **DTRB-REQ-F-013** (business rule): The system shall report and total only transactions whose processing date is on or between the start and end dates. At the first transaction outside that range it shall stop reporting, list none of the remaining transactions, and print no final page total or grand total. *As built today:* When a transaction's processing date (first 10 characters of the processing timestamp, compared as text) is on or between the report start and end dates, the system shall report and total it. Rules: DTRB-BR-012.
- **DTRB-REQ-F-014** (business rule): The system shall report and total only transactions whose processing date is on or between the start and end dates. At the first transaction outside that range it shall stop reporting, list none of the remaining transactions, and print no final page total or grand total. *As built today:* When a transaction's processing date is before the start date or after the end date, the system shall stop reading transactions at once, report none of the remaining ones and print no final page total or grand total. Rules: DTRB-BR-013.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTRB-BR-009 | Date parameter controls whether a report is produced | business rule | WHEN the date parameter record is read successfully, THE Daily Transaction Report SHALL display 'Reporting from <start> to <end>' and use those dates as the inclusive reporting range and as the 'Date Range:' shown in the report header. | medium | app/cbl/CBTRN03C.cbl:120-124, app/cbl/CBTRN03C.cbl:166-171, app/cbl/CBTRN03C.cbl:220-243, app/cbl/CBTRN03C.cbl:275-279 |
| DTRB-BR-010 | Date parameter controls whether a report is produced | business rule | WHEN the date parameter file is empty, THE Daily Transaction Report SHALL read no transactions and write no report lines, headers or totals. | medium | app/cbl/CBTRN03C.cbl:120-124, app/cbl/CBTRN03C.cbl:166-171, app/cbl/CBTRN03C.cbl:220-243, app/cbl/CBTRN03C.cbl:275-279 |
| DTRB-BR-011 | Date parameter controls whether a report is produced | error handling | WHEN reading the date parameter file returns any status other than success or end of file, THE Daily Transaction Report SHALL display 'ERROR READING DATEPARM FILE' with the file status and abend with code 999. | medium | app/cbl/CBTRN03C.cbl:120-124, app/cbl/CBTRN03C.cbl:166-171, app/cbl/CBTRN03C.cbl:220-243, app/cbl/CBTRN03C.cbl:275-279 |
| DTRB-BR-012 | Process transactions within the report date range | business rule | WHEN a transaction's processing date (first 10 characters of the processing timestamp, compared as text) is on or between the report start and end dates, THE Daily Transaction Report SHALL report and total it. | high | app/cbl/CBTRN03C.cbl:170-178, app/cbl/CBTRN03C.cbl:205-208, app/cpy/CVTRA05Y.cpy:17, app/jcl/TRANREPT.jcl:38-49 |
| DTRB-BR-013 | Process transactions within the report date range | business rule | WHEN a transaction's processing date is before the start date or after the end date, THE Daily Transaction Report SHALL stop reading transactions at once, report none of the remaining ones and print no final page total or grand total. | high | app/cbl/CBTRN03C.cbl:170-178, app/cbl/CBTRN03C.cbl:205-208, app/cpy/CVTRA05Y.cpy:17, app/jcl/TRANREPT.jcl:38-49 |

### Key entities

- CVACT03Y (file record)
- CVTRA03Y (file record)
- CVTRA04Y (file record)
- CVTRA05Y (file record)
- CVTRA07Y (working storage)

### Needs clarification

- SME-051: What defines the transaction report's period, and what happens to transactions outside it? Today the selection step uses fixed dates (2022-01-01 to 2022-07-06) while the report step reads dates from a parameter file, and the first out-of-range transaction ends the report even though input is sorted by card. Should both come from one run-date parameter, and should out-of-range transactions be skipped rather than ending the report? (Finance reporting owner) On DTRB-BR-012, DTRB-BR-013.
- SME-052: At the end of the transaction report, the last transaction's amount is added to the page and account totals a second time. Is this double-counting, and should it be corrected? (Finance reporting owner) On DTRB-BR-013.
- SME-053: Should the transaction report print an account total line for the last card at the end of the report? (Finance reporting owner) On DTRB-BR-013.
- SME-054: What page length and header lines does the transaction report need? (Finance reporting owner) On DTRB-BR-013.
- DEF-033: Is this intended? NEXT SENTENCE leaves the whole reporting loop rather than skipping one transaction, so a single out-of-range transaction ends the report without its remaining lines or final totals; the CONTINUE/ELSE shape suggests a skip was meant. (Subject-matter expert) On DTRB-BR-012, DTRB-BR-013.

### Decision table gaps

- Outcome of reading the date parameter file: No rule says how a reversed or invalid date range is treated; confirm whether it should be rejected.
