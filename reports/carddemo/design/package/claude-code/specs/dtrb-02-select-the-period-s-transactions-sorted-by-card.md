# Select the period's transactions sorted by card (DTRB-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of DTRB-C04 Print transaction details with page, account and grand totals.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

Transaction Processing · Daily Transaction Reporting and Backup · runs as scheduled job · risk medium

## Introduction

Before the daily transaction report is printed, this step picks the transactions processed in the reporting period from the latest backup and puts them in card number order. It then runs the report over them with each card's account and each transaction's type and category. It is built as part of the report. It must never pass on a partial selection or keep a report from a failed run.

**User story:** As an operations team member, I want the transaction report job to select the period's transactions from the newest backup in card number order, so that the daily transaction report can be produced from them.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTRB-C02-N-01**: The system shall base the daily transaction report on the transactions in the latest backup whose processing date is on or between 2022-01-01 and 2022-07-06, and on no others. (restates DTRB-REQ-F-004)
- **DTRB-C02-N-02**: The system shall group each card's transactions together on the report, with the cards in ascending card number order. (restates DTRB-REQ-F-005)
- **DTRB-C02-N-03**: The system shall pass the period's transactions to the report only when the selection completes successfully, and shall leave nothing behind when the selection fails. (restates DTRB-REQ-F-006, DTRB-REQ-F-007)
- **DTRB-C02-N-04**: The system shall produce the daily transaction report from the selected transactions, showing each card's account and each transaction's type and category descriptions within the report's date range. It shall keep the report as a new version only when the run succeeds and discard it when the run fails. (restates DTRB-REQ-F-008, DTRB-REQ-F-009)

## Requirements

### Requirement 1: DTRB-REQ-F-004 (business rule)

**Business need (DTRB-C02-N-01):** The system shall base the daily transaction report on the transactions in the latest backup whose processing date is on or between 2022-01-01 and 2022-07-06, and on no others.

**As built today:** When the transaction report job runs, the system shall keep only transactions from the newest transaction backup whose processing date (TRAN-PROC-DT, first 10 characters of the processing timestamp) is on or after '2022-01-01' and on or before '2022-07-06', and drop all others.

#### Acceptance criteria

1. When the transaction report job runs, the system shall keep only transactions from the newest transaction backup whose processing date (TRAN-PROC-DT, first 10 characters of the processing timestamp) is on or after '2022-01-01' and on or before '2022-07-06', and drop all others. (rules DTRB-BR-004)
2. GIVEN processing date: 2022-03-15 WHEN the daily transaction selection step processes these inputs THEN The transaction is kept for the daily transaction file. (DTRB-C02-AC-01; DTRB-BR-004)
3. GIVEN processing date: 2022-07-07 WHEN the daily transaction selection step processes these inputs THEN The transaction is left out of the daily transaction file. (DTRB-C02-AC-02; DTRB-BR-004)
4. GIVEN processing date: 2022-01-01 WHEN the daily transaction selection step processes these inputs THEN The transaction is kept, because the start date is included. (DTRB-C02-AC-03; DTRB-BR-004)

### Requirement 2: DTRB-REQ-F-005 (design note)

**Business need (DTRB-C02-N-02):** The system shall group each card's transactions together on the report, with the cards in ascending card number order.

**As built today:** The system shall write the kept transactions in ascending card number order (TRAN-CARD-NUM) to a new generation of the daily transaction file (AWS.M2.CARDDEMO.TRANSACT.DALY), in the same record format as the backup it read.

#### Acceptance criteria

1. The system shall write the kept transactions in ascending card number order (TRAN-CARD-NUM) to a new generation of the daily transaction file (AWS.M2.CARDDEMO.TRANSACT.DALY), in the same record format as the backup it read. (rules DTRB-BR-005)
2. GIVEN card number of transaction A: 4111111111111111; card number of transaction B: 4000000000000002 WHEN the daily transaction selection step processes these inputs THEN Transaction B is written before transaction A in the daily transaction file. (DTRB-C02-AC-04; DTRB-BR-005)

### Requirement 3: DTRB-REQ-F-006 (error handling)

**Business need (DTRB-C02-N-03):** The system shall pass the period's transactions to the report only when the selection completes successfully, and shall leave nothing behind when the selection fails.

**As built today:** When the daily transaction selection step ends normally, the system shall keep and catalog the new daily transaction generation.

#### Acceptance criteria

1. When the daily transaction selection step ends normally, the system shall keep and catalog the new daily transaction generation. (rules DTRB-BR-006)
2. GIVEN sort step outcome: ends normally WHEN the job processes these inputs THEN The new AWS.M2.CARDDEMO.TRANSACT.DALY generation is cataloged and read by the report step. (DTRB-C02-AC-05; DTRB-BR-006)

### Requirement 4: DTRB-REQ-F-007 (error handling)

**Business need (DTRB-C02-N-03):** The system shall pass the period's transactions to the report only when the selection completes successfully, and shall leave nothing behind when the selection fails.

**As built today:** If the daily transaction selection step fails, then the system shall delete the new daily transaction generation.

#### Acceptance criteria

1. If the daily transaction selection step fails, then the system shall delete the new daily transaction generation. (rules DTRB-BR-006)
2. GIVEN sort step outcome: abends WHEN the job processes these inputs THEN The new daily transaction generation is deleted. (DTRB-C02-AC-06; DTRB-BR-006)

### Requirement 5: DTRB-REQ-F-008 (design note)

**Business need (DTRB-C02-N-04):** The system shall produce the daily transaction report from the selected transactions, showing each card's account and each transaction's type and category descriptions within the report's date range. It shall keep the report as a new version only when the run succeeds and discard it when the run fails.

**As built today:** When the daily transaction selection step has written its new generation, the system shall run the transaction report program (CBTRN03C) over the daily transactions (AWS.M2.CARDDEMO.TRANSACT.DALY), using the card cross-reference, transaction type, transaction category and date-parameter files as inputs.

#### Acceptance criteria

1. When the daily transaction selection step has written its new generation, the system shall run the transaction report program (CBTRN03C) over the daily transactions (AWS.M2.CARDDEMO.TRANSACT.DALY), using the card cross-reference, transaction type, transaction category and date-parameter files as inputs. (rules DTRB-BR-007)
2. GIVEN job: TRANREPT; step: STEP10R WHEN the Transaction Reporting job processes these inputs THEN CBTRN03C reads TRANFILE, CARDXREF, TRANTYPE, TRANCATG and DATEPARM (DTRB-C02-AC-07; DTRB-BR-007)

### Requirement 6: DTRB-REQ-F-009 (design note)

**Business need (DTRB-C02-N-04):** The system shall produce the daily transaction report from the selected transactions, showing each card's account and each transaction's type and category descriptions within the report's date range. It shall keep the report as a new version only when the run succeeds and discard it when the run fails.

**As built today:** The system shall write the report as a new generation of AWS.M2.CARDDEMO.TRANREPT with fixed-length 133-byte records, keeping (cataloguing) it when the step ends normally and deleting it when the step fails.

#### Acceptance criteria

1. The system shall write the report as a new generation of AWS.M2.CARDDEMO.TRANREPT with fixed-length 133-byte records, keeping (cataloguing) it when the step ends normally and deleting it when the step fails. (rules DTRB-BR-008)
2. GIVEN report step: ends normally WHEN the Transaction Reporting job processes these inputs THEN a new TRANREPT(+1) generation of 133-byte lines is catalogued (DTRB-C02-AC-08; DTRB-BR-008)
3. GIVEN report step: abends WHEN the Transaction Reporting job processes these inputs THEN the new TRANREPT generation is deleted (DTRB-C02-AC-09; DTRB-BR-008)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTRB-BR-004 | Select period transactions sorted by card | business rule | WHEN the transaction report job runs, THE daily transaction selection step SHALL keep only transactions from the newest transaction backup whose processing date (TRAN-PROC-DT, first 10 characters of the processing timestamp) is on or after '2022-01-01' and on or before '2022-07-06', and drop all others. | medium | app/jcl/TRANREPT.jcl:34-55, app/jcl/TRANREPT.jcl:29-33, app/proc/TRANREPT.prc:35-53 |
| DTRB-BR-005 | Select period transactions sorted by card | design note | THE daily transaction selection step SHALL write the kept transactions in ascending card number order (TRAN-CARD-NUM) to a new generation of the daily transaction file (AWS.M2.CARDDEMO.TRANSACT.DALY), in the same record format as the backup it read. | medium | app/jcl/TRANREPT.jcl:34-55, app/jcl/TRANREPT.jcl:29-33, app/proc/TRANREPT.prc:35-53 |
| DTRB-BR-006 | Select period transactions sorted by card | error handling | WHEN the daily transaction selection step ends normally, THE job SHALL keep and catalog the new daily transaction generation; WHEN the step fails, THE job SHALL delete it. | medium | app/jcl/TRANREPT.jcl:34-55, app/jcl/TRANREPT.jcl:29-33, app/proc/TRANREPT.prc:35-53 |
| DTRB-BR-007 | Produce the processed transaction report | design note | WHEN the daily transaction selection step has written its new generation, THE Transaction Reporting job SHALL run the transaction report program (CBTRN03C) over the daily transactions (AWS.M2.CARDDEMO.TRANSACT.DALY), using the card cross-reference, transaction type, transaction category and date-parameter files as inputs. | medium | app/jcl/TRANREPT.jcl:56-80, app/cbl/CBTRN03C.cbl:166-174 |
| DTRB-BR-008 | Produce the processed transaction report | design note | THE Transaction Reporting job SHALL write the report as a new generation of AWS.M2.CARDDEMO.TRANREPT with fixed-length 133-byte records, keeping (cataloguing) it when the step ends normally and deleting it when the step fails. | medium | app/jcl/TRANREPT.jcl:56-80, app/cbl/CBTRN03C.cbl:166-174 |

### Worked examples

- DTRB-BR-004: processing date = 2022-03-15 → The transaction is kept for the daily transaction file.
- DTRB-BR-004: processing date = 2022-07-07 → The transaction is left out of the daily transaction file.
- DTRB-BR-004: processing date = 2022-01-01 → The transaction is kept, because the start date is included.
- DTRB-BR-005: card number of transaction A = 4111111111111111; card number of transaction B = 4000000000000002 → Transaction B is written before transaction A in the daily transaction file.
- DTRB-BR-006: sort step outcome = ends normally → The new AWS.M2.CARDDEMO.TRANSACT.DALY generation is cataloged and read by the report step.
- DTRB-BR-006: sort step outcome = abends → The new daily transaction generation is deleted.
- DTRB-BR-007: job = TRANREPT; step = STEP10R → CBTRN03C reads TRANFILE, CARDXREF, TRANTYPE, TRANCATG and DATEPARM
- DTRB-BR-008: report step = ends normally → a new TRANREPT(+1) generation of 133-byte lines is catalogued
- DTRB-BR-008: report step = abends → the new TRANREPT generation is deleted

## Decision tables

None.

## Design notes

- DTRB-BR-005: The report needs its input in ascending card number order. A query against the latest backup, filtered on processing date and ordered by card number, is enough. The selected transactions keep the same fields as the backup, and no separate stored copy is needed unless it is wanted for re-runs.
- DTRB-BR-007: The report step runs only after the selection succeeds, as the next step of the same scheduled job. It needs keyed lookups to the card-to-account cross-reference, the transaction types and the transaction categories, and it reads the reporting start and end dates from the date parameter.
- DTRB-BR-008: Store each run's report as a new, retained report version in a fixed-width printable layout of 133-character lines. Publish it only when the run succeeds and discard it when the run fails, so readers never see a partial report.

## Open questions

- SME-051: What defines the transaction report's period, and what happens to transactions outside it? Today the selection step uses fixed dates (2022-01-01 to 2022-07-06) while the report step reads dates from a parameter file, and the first out-of-range transaction ends the report even though input is sorted by card. Should both come from one run-date parameter, and should out-of-range transactions be skipped rather than ending the report? (Finance reporting owner) On DTRB-BR-008, DTRB-BR-006.
- SME-052: At the end of the transaction report, the last transaction's amount is added to the page and account totals a second time. Is this double-counting, and should it be corrected? (Finance reporting owner) On DTRB-BR-008, DTRB-BR-006.
- SME-053: Should the transaction report print an account total line for the last card at the end of the report? (Finance reporting owner) On DTRB-BR-008, DTRB-BR-006.
- SME-054: What page length and header lines does the transaction report need? (Finance reporting owner) On DTRB-BR-008, DTRB-BR-006.
- DEF-134: Confirm this is deliberate: The selection dates are fixed in the job's SYMNAMES rather than taken from the DATEPARM file the following report step reads, so the transactions selected and the report's date range can disagree unless an operator edits both. (Subject-matter expert) On DTRB-BR-006.
- : {'code': 'SME-277', 'rules': ['TransactionProcessing/DailyTransactionReportingandBackup/id-6b8daa1119'], 'status': 'open', 'text': 'Is the SORTTEST job ("SORT STEP TESTING", fixed date 2022-06-02) ever run as part of the CardDemo system? Or is it only a test of the sort step that the TRANREPT job runs with a start date and an end date?', 'unit': 'aws:TransactionProcessing/DailyTransactionReportingandBackup/id-6b8daa1119'}

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
