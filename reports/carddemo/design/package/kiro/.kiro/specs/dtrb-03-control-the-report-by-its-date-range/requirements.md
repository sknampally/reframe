# Requirements: Control the report by its date range (DTRB-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Daily Transaction Reporting and Backup · runs as scheduled job · risk low

## Introduction

The date parameter sets the start and end dates of the daily transaction report, so that operations and finance get a report for exactly the period they asked for. The report must include only transactions processed on or between those dates. It must produce nothing when no dates are given, and it must fail clearly when the dates cannot be read.

**User story:** As an operations team member, I want the date parameter to set the reporting range, so that the daily transaction report covers only transactions processed on or between the start and end dates.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTRB-C03-N-01**: The system shall take the reporting start and end dates from the date parameter, announce 'Reporting from <start> to <end>', and show the same dates as the report header's 'Date Range:'. (restates DTRB-REQ-F-010)
- **DTRB-C03-N-02**: When no date parameter is supplied, the system shall produce no report: no transactions read and no lines, headers or totals written. (restates DTRB-REQ-F-011)
- **DTRB-C03-N-03**: If the date parameter cannot be read, the system shall stop the run with abend code 999, showing 'ERROR READING DATEPARM FILE' and the read status. (restates DTRB-REQ-F-012)
- **DTRB-C03-N-04**: The system shall report and total only transactions whose processing date is on or between the start and end dates. At the first transaction outside that range it shall stop reporting, list none of the remaining transactions, and print no final page total or grand total. (restates DTRB-REQ-F-013, DTRB-REQ-F-014)

## Requirements

### Requirement 1: DTRB-REQ-F-010 (business rule)

**Business need (DTRB-C03-N-01):** The system shall take the reporting start and end dates from the date parameter, announce 'Reporting from <start> to <end>', and show the same dates as the report header's 'Date Range:'.

**As built today:** When the date parameter record is read successfully, the system shall display 'Reporting from <start> to <end>' and use those dates as the inclusive reporting range and as the 'Date Range:' shown in the report header.

#### Acceptance criteria

1. When the date parameter record is read successfully, the system shall display 'Reporting from <start> to <end>' and use those dates as the inclusive reporting range and as the 'Date Range:' shown in the report header. (rules DTRB-BR-009)
2. GIVEN the date parameter is read successfully with start date 2022-01-01 and end date 2022-07-06 WHEN the daily transaction report runs THEN the run log shows 'Reporting from 2022-01-01 to 2022-07-06', the report header shows 'Date Range:' 2022-01-01 to 2022-07-06, and transactions processed on 2022-01-01 and on 2022-07-06 are both within the reporting range (DTRB-C03-AC-04; DTRB-BR-009)

### Requirement 2: DTRB-REQ-F-011 (business rule)

**Business need (DTRB-C03-N-02):** When no date parameter is supplied, the system shall produce no report: no transactions read and no lines, headers or totals written.

**As built today:** When the date parameter file is empty, the system shall read no transactions and write no report lines, headers or totals.

#### Acceptance criteria

1. When the date parameter file is empty, the system shall read no transactions and write no report lines, headers or totals. (rules DTRB-BR-010)
2. GIVEN date parameter file: empty WHEN the Daily Transaction Report processes these inputs THEN The report file is created with no lines (DTRB-C03-AC-01; DTRB-BR-010)

### Requirement 3: DTRB-REQ-F-012 (error handling)

**Business need (DTRB-C03-N-03):** If the date parameter cannot be read, the system shall stop the run with abend code 999, showing 'ERROR READING DATEPARM FILE' and the read status.

**As built today:** If reading the date parameter file returns any status other than success or end of file, then the system shall display 'ERROR READING DATEPARM FILE' with the file status and abend with code 999.

#### Acceptance criteria

1. If reading the date parameter file returns any status other than success or end of file, then the system shall display 'ERROR READING DATEPARM FILE' with the file status and abend with code 999. (rules DTRB-BR-011)
2. GIVEN date parameter read status: 35 WHEN the Daily Transaction Report processes these inputs THEN 'ERROR READING DATEPARM FILE' is displayed and the job abends with code 999 (DTRB-C03-AC-02; DTRB-BR-011)

### Requirement 4: DTRB-REQ-F-013 (business rule)

**Business need (DTRB-C03-N-04):** The system shall report and total only transactions whose processing date is on or between the start and end dates. At the first transaction outside that range it shall stop reporting, list none of the remaining transactions, and print no final page total or grand total.

**As built today:** When a transaction's processing date (first 10 characters of the processing timestamp, compared as text) is on or between the report start and end dates, the system shall report and total it.

#### Acceptance criteria

1. When a transaction's processing date (first 10 characters of the processing timestamp, compared as text) is on or between the report start and end dates, the system shall report and total it. (rules DTRB-BR-012)
2. GIVEN start date: 2022-01-01; end date: 2022-07-06; processing timestamp: 2022-03-15-10.22.01.000000 WHEN the Daily Transaction Report processes these inputs THEN The transaction is printed and added to the totals (DTRB-C03-AC-03; DTRB-BR-012)

### Requirement 5: DTRB-REQ-F-014 (business rule)

**Business need (DTRB-C03-N-04):** The system shall report and total only transactions whose processing date is on or between the start and end dates. At the first transaction outside that range it shall stop reporting, list none of the remaining transactions, and print no final page total or grand total.

**As built today:** When a transaction's processing date is before the start date or after the end date, the system shall stop reading transactions at once, report none of the remaining ones and print no final page total or grand total.

#### Acceptance criteria

1. When a transaction's processing date is before the start date or after the end date, the system shall stop reading transactions at once, report none of the remaining ones and print no final page total or grand total. (rules DTRB-BR-013)
2. GIVEN the reporting range is 2022-01-01 to 2022-07-06, and the input holds transaction T1 processed 2022-03-15, then T2 processed 2022-07-07, then T3 processed 2022-04-01 WHEN the daily transaction report runs THEN T1 is reported; T2 and T3 are not reported; and no final 'Page Total' line and no 'Grand Total' line are printed (DTRB-C03-AC-05; DTRB-BR-013)
3. GIVEN the reporting range is 2022-01-01 to 2022-07-06 and the first transaction in the input was processed 2021-12-31 WHEN the daily transaction report runs THEN no transaction is reported and no final 'Page Total' line and no 'Grand Total' line are printed (DTRB-C03-AC-06; DTRB-BR-013)
