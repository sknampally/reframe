# Daily Transaction Reporting and Backup — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Transaction File Backup
As a batch operations team, I want a full point-in-time copy of the transaction data store taken into a new backup generation so that a complete backup of transaction history is available while other users keep access to the source.

**Restart/Recovery:** Each run writes a new backup generation. If the copy fails, the partial generation is deleted, so a failed run leaves no partial backup. The job can then be rerun from the start.

### Requirements

REQ-F-001: [Event-driven] When the transaction file backup job executes, the system shall copy every record of the transaction data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) into a new generation of the transact backup file (AWS.M2.CARDDEMO.TRANSACT.BKUP), as directed by the copy control statements.

REQ-F-002: [Event-driven] When the copy of the transaction data store completes successfully, the system shall make the new transact backup file generation available as a full copy of the transaction data store.

REQ-F-003: [Event-driven] When the transaction file backup job runs the copy, the system shall produce a report of the copy.


### Non-Functional Requirements

REQ-N-001: [State-driven] While the transaction file backup job is copying the transaction data store, the system shall read the transaction data store in shared mode so that other online and batch users keep read access to it.

REQ-N-002: [Unwanted] If the copy of the transaction data store into the new transact backup file generation fails, the system shall delete the partial backup generation so that no partial backup survives the failed run.


### Open Questions

OQ-001: The legacy backup generation holds fixed-length 350-byte records. Should the modernized backup keep this exact record layout, for example for restore compatibility with downstream consumers, or may it use a different format? — Owner: data migration team


---


## 2. Daily Card Transaction Extract
As a batch operations team, I want one day's transactions extracted from the transaction backup and ordered by card number so that a daily transaction extract is ready for downstream card-level processing.

**Restart/Recovery:** The extract creates a new version of the daily transaction file on each run. That version is kept only when the run succeeds and is deleted when the run fails, so a rerun starts with no partial output.

### Requirements

REQ-F-004: [Event-driven] When the daily transaction extract runs, the system shall read the most recent version of the Transact backup file (`AWS.M2.CARDDEMO.TRANSACT.BKUP`) and select only the transactions whose processing date (the 10-character field at position 305 of the transaction record) equals the selection date `'2022-06-02'`.

REQ-F-005: [Unwanted] If a transaction in the Transact backup file has a processing date that does not equal the selection date `'2022-06-02'`, then the system shall exclude that transaction from the daily transaction extract.

REQ-F-006: [Ubiquitous] The system shall order the selected transactions in ascending order of card number (the 16-digit field at position 263 of the transaction record).

REQ-F-007: [Ubiquitous] The system shall write the selected and ordered transactions to a new version of the Daily transaction file (`AWS.M2.CARDDEMO.TRANSACT.DALY`) using the same record format as the Transact backup file.


### Non-Functional Requirements

REQ-N-003: [Event-driven] When the daily transaction extract completes successfully, the system shall retain the new version of the Daily transaction file as the current daily transaction extract.

REQ-N-004: [Unwanted] If the daily transaction extract fails, then the system shall delete the new version of the Daily transaction file so that no partial extract survives the failed run.

REQ-N-005: [Ubiquitous] The system shall read the Transact backup file in shared mode, without requiring exclusive access to it.


### Open Questions

OQ-002: The selection date is fixed at `'2022-06-02'`. Should the modernized extract take the selection date as a run-time parameter, such as the current business date, instead of a fixed value? — Owner: batch operations / business owner

OQ-003: The rules do not state the relative order of transactions that share the same card number. Must the original order from the Transact backup file be preserved for those transactions? — Owner: downstream card-processing team


---


## 3. Daily Transaction Detail Report Generation
As a batch operations team, I want the processed transactions backed up, filtered to the reporting period, ordered by card and reported with page, account and grand totals so that a daily transaction detail report is produced from a preserved copy of the transaction data.

**Restart/Recovery:** Each of the three outputs (transaction backup, period-filtered daily transactions, transaction report) is kept only when the phase that produces it succeeds and is discarded if that phase fails, so no partial output survives. A missing reference record during reporting terminates the run abnormally.

### Requirements

REQ-F-008: [Ubiquitous] The system shall copy all records of the processed transaction data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) into a new backup in the transact backup file (AWS.M2.CARDDEMO.TRANSACT.BKUP), as the first phase of the reporting job.

REQ-F-009: [Event-driven] When a new transact backup file exists, the system shall keep only transactions whose processing date (a 10-character field at position 305 of the transaction record) is on or after '2022-01-01' and on or before '2022-07-06' and write them to a new daily transaction file (AWS.M2.CARDDEMO.TRANSACT.DALY) using the same record format as the transact backup file.

REQ-F-010: [Event-driven] When writing the period-filtered transactions to the daily transaction file, the system shall order them by card number in ascending sequence.

REQ-F-011: [Event-driven] When the daily transaction file has been produced, the system shall produce the transaction report using the daily transaction file, the card cross-reference data store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), the transaction type file (AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS), the transaction category data store (AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS) and the date parameter file (AWS.M2.CARDDEMO.DATEPARM) as inputs, writing a new transaction report file (AWS.M2.CARDDEMO.TRANREPT).

REQ-F-012: [State-driven] While transaction input remains, the system shall read the next transaction and continue reporting it when the date portion (first 10 characters) of its processing timestamp is on or between the report start date and the report end date.

REQ-F-013: [Unwanted] If a transaction read during reporting has a processing date outside the report start and end dates, then the system shall end the transaction processing loop so that no further transactions are processed by that loop.

REQ-F-014: [Complex] While transaction input remains, when the transaction's card number differs from the card currently being reported and this is not the first transaction, the system shall write the account totals for the previous card before processing the transaction.

REQ-F-015: [Complex] While transaction input remains, when the transaction's card number differs from the card currently being reported, the system shall make the transaction's card number the current card.

REQ-F-016: [Event-driven] When a transaction within the date range is reported for a newly encountered card number, the system shall retrieve the account ID from the card cross-reference data store using the transaction's card number as the key.

REQ-F-017: [Event-driven] When a transaction within the date range is reported, the system shall retrieve the transaction type description from the transaction type file using the transaction type code as the key.

REQ-F-018: [Event-driven] When a transaction within the date range is reported, the system shall retrieve the category description from the transaction category data store using the composite key of transaction type code and transaction category code.

REQ-F-019: [Unwanted] If the card cross-reference, transaction type or transaction category record is not found for a reported transaction, then the system shall terminate the run abnormally.

REQ-F-020: [Event-driven] When a transaction within the date range is reported, the system shall add the transaction amount to both the page total and the account total.

REQ-F-021: [Event-driven] When a transaction within the date range is reported, the system shall write a detail line containing transaction ID; account ID from the card cross-reference; transaction type code; transaction type description; transaction category code; category description; transaction source; signed edited transaction amount, and increase the line counter by one.

REQ-F-022: [Event-driven] When a page break occurs or the end of input is reached, the system shall write the 'Page Total' line with the accumulated page total, add the page total to the grand total, reset the page total to 0, write a dashed separator line, and increase the line counter by one for each of the two lines written.

REQ-F-023: [Event-driven] When the card number changes after the first transaction, the system shall write the 'Account Total' line with the accumulated account total for the previous card, reset the account total to 0, write a dashed separator line, and increase the line counter by one for each of the two lines written.

REQ-F-024: [Event-driven] When end of transaction input is reached during a reporting pass, the system shall add the transaction amount held at that point to the page total and the account total, write the final page totals (rolling the page total into the grand total), and write the 'Grand Total' line with the grand total.


### Non-Functional Requirements

REQ-N-006: [Unwanted] If the phase producing the transact backup file, the daily transaction file or the transaction report file fails, then the system shall discard that phase's new output so that no partial output survives, and shall retain the output only when the phase completes successfully.

REQ-N-007: [Ubiquitous] The system shall open the transaction data store, card cross-reference data store, transaction type file, transaction category data store, daily transaction file and date parameter file for shared read access so that other processes may read them concurrently while this job runs.


### Open Questions

OQ-004: The selection phase filters transactions using fixed dates '2022-01-01' and '2022-07-06', while the reporting phase uses start and end dates from the date parameter file; should the modernized job derive both filters from a single run-date parameter, and what is the intended source of the reporting period? — Owner: business reporting owner

OQ-005: During reporting, a single transaction outside the report date range ends the processing loop entirely, even though input is ordered by card number rather than date; is this intended, or should out-of-range transactions be skipped while processing continues? — Owner: business reporting owner

OQ-006: At end of input, the transaction amount held at that point is added once more to the page and account totals; does this double-count the last transaction already reported, and should it be preserved? — Owner: business reporting owner

OQ-007: At end of input, the rules write the final page total and grand total but no account total line for the last card; should a final account total be written for the last card? — Owner: business reporting owner

OQ-008: The rules reference a page break condition and report headers but do not state the page break threshold or header content; what are the required page length and header lines for the modernized report? — Owner: business reporting owner


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
