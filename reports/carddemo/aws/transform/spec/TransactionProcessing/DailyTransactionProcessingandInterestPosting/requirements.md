# Daily Transaction Processing and Interest Posting — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Account Interest Calculation and Posting
As a batch operations team, I want interest calculated on every transaction category balance and posted to each account so that account balances include accumulated interest and a system-generated interest transaction exists for each qualifying category balance.

**Restart/Recovery:** The system transaction output of a run is kept only when the run ends normally and is discarded when the run fails. Account rewrites are made in place as each account completes. No rule describes rollback of account rewrites already made before a failure (see OQ-005).

### Requirements

REQ-F-001: [Event-driven] When the interest calculation run executes, the system shall run once with the processing date parameter value '2022071800' and read, with shared access, the category balance data store (TCATBALF), the card cross-reference data store (XREFFILE), the card xref path file (XREFFIL1), the account master data store (ACCTFILE) and the discount group data store (DISCGRP).

REQ-F-002: [Event-driven] When the interest calculation run executes, the system shall write its output transactions to a new output of the system transaction file (SYSTRAN), and keep that output when the run ends normally.

REQ-F-003: [State-driven] While transaction category balances remain to be processed (end-of-input indicator is not 'Y'), the system shall read the next category balance and process it while the indicator is 'N'.

REQ-F-004: [Event-driven] When the end of the category balance input is reached, the system shall post the last processed account's accumulated interest to that account one final time.

REQ-F-005: [Event-driven] When a category balance belongs to a different account than the last account processed and the first-time indicator is not 'Y', the system shall post the previous account's accumulated interest to the previous account.

REQ-F-006: [Event-driven] When a category balance belongs to a different account than the last account processed and the first-time indicator is 'Y', the system shall set the first-time indicator to 'N' and not post any account update.

REQ-F-007: [Event-driven] When a category balance belongs to a different account than the last account processed, the system shall reset the account's total interest to 0, record the new account as the last account processed, retrieve the account record from the account master data store by account id, and retrieve the card cross-reference from the card cross-reference data store by account id.

REQ-F-008: [Event-driven] When a category balance is processed, the system shall retrieve the interest rate from the discount group data store using a key made of the account's group id, the balance's transaction category code and the balance's transaction type code.

REQ-F-009: [Unwanted] If no interest rate exists for the account's group id, transaction type code and transaction category code, then the system shall retrieve the interest rate for the group 'DEFAULT' with the same transaction type code and transaction category code.

REQ-F-010: [Unwanted] If the retrieval of the interest rate for the 'DEFAULT' group fails, then the system shall terminate the run abnormally.

REQ-F-011: [Unwanted] If the retrieved interest rate is 0, then the system shall not compute interest and shall not write an interest transaction for that category balance.

REQ-F-012: [Event-driven] When a category balance has a non-zero interest rate, the system shall compute monthly interest as the category balance multiplied by the interest rate divided by 1200 and add the result to the account's total interest.

REQ-F-013: [Event-driven] When monthly interest is computed for a category balance, the system shall write an interest transaction to the system transaction file with type '01', category '05', source 'System', description 'Int. for a/c ' followed by the account id, amount equal to the monthly interest, and card number taken from the card cross-reference.

REQ-F-014: [Event-driven] When an interest transaction is created, the system shall increase the transaction id suffix by 1 and form the transaction id as the run date followed by that suffix.

REQ-F-015: [Event-driven] When an interest transaction is created, the system shall set the merchant id to 0, set the merchant name, merchant city and merchant zip to blank, and set both the origination timestamp and the processing timestamp to the current timestamp.

REQ-F-016: [Unwanted] If writing an interest transaction to the system transaction file fails, then the system shall terminate the run abnormally.

REQ-F-017: [Event-driven] When all category balances of an account have been processed, the system shall add the account's total interest to the account's current balance, reset the current cycle credit and current cycle debit to 0, and rewrite the account record in the account master data store.

REQ-F-018: [Unwanted] If the rewrite of the account record fails, then the system shall terminate the run abnormally.


### Non-Functional Requirements

REQ-N-001: [Unwanted] If the interest calculation run fails, then the system shall discard that run's system transaction output so that no partial system transaction output survives a failed run.


### Open Questions

OQ-001: The processing date parameter is fixed at '2022071800'. Should the modernized run derive the processing date from the business calendar or scheduler instead of a fixed value? — Owner: batch operations team

OQ-002: The interest formula divides by 1200, which yields monthly interest, yet this run sits in the daily processing function. Confirm the intended run frequency of interest posting. — Owner: business finance team

OQ-003: The transaction id is formed from the run date followed by an incrementing suffix. The stated type and length of the transaction id field, the suffix width, and the suffix starting value are not given. Confirm these format constraints. — Owner: data architecture team

OQ-004: Account change detection compares each category balance's account with the last account processed, which assumes the category balances are read grouped by account. Confirm that ordering by account id is a required input guarantee. — Owner: data architecture team

OQ-005: Account rewrites made before an abnormal termination are not stated to be rolled back. Should the modernized run make account posting and interest transaction output atomic, or support restart without double-posting interest? — Owner: batch operations team

OQ-006: The run reads the card cross-reference through both its primary key and its alternate path. Which business lookup uses the alternate path? — Owner: application development team

OQ-007: No rule describes the behavior when the account record or card cross-reference retrieval by account id fails, or when the specific-group rate retrieval fails for a reason other than "not found". Define the required handling. — Owner: application development team


---


## 2. Daily Transaction Validation and Posting
As a batch operations team, I want each day's card transactions validated against the card cross-reference and the linked account and then either posted or rejected, so that account balances and category balances reflect valid activity and rejected transactions are recorded with their failure reason.

**Restart/Recovery:** Each run writes a fresh daily rejects output that is discarded if the run fails. Updates to the category balance, account and transaction stores are applied in place as each transaction is posted.

### Requirements

REQ-F-019: [Ubiquitous] The system shall process the daily transaction input file (DALYTRAN) against the transaction data store (TRANSACT-FILE), the card cross-reference data store (XREF-FILE), the account master data store (ACCOUNT-FILE) and the category balance data store (TCATBAL-FILE), and shall write a new daily rejects file (DALYREJS-FILE) on each run.

REQ-F-020: [State-driven] While daily transactions remain to be processed (end-of-file indicator is 'N'), the system shall retrieve the next daily transaction, reset its validation failure reason to 0, clear the failure reason description, and validate the transaction.

REQ-F-021: [Event-driven] When validation of a daily transaction completes with the failure reason still 0, the system shall post the transaction.

REQ-F-022: [Event-driven] When validation of a daily transaction completes with a failure reason other than 0, the system shall route the transaction to rejection instead of posting it.

REQ-F-023: [Unwanted] If the transaction's card number is not found in the card cross-reference data store, then the system shall set the failure reason to 100 with description 'INVALID CARD NUMBER FOUND'.

REQ-F-024: [Event-driven] When the failure reason is still 0 after the card cross-reference lookup, the system shall read the account master data store using the account identifier linked to the card and perform the account checks; otherwise the system shall skip the account lookup and checks.

REQ-F-025: [Unwanted] If no account exists in the account master data store for the card's linked account identifier, then the system shall set the failure reason to 101 with description 'ACCOUNT RECORD NOT FOUND'.

REQ-F-026: [Complex] While the linked account has been found, when the credit limit is less than the current cycle credit minus the current cycle debit plus the transaction amount, the system shall set the failure reason to 102 with description 'OVERLIMIT TRANSACTION'.

REQ-F-027: [Complex] While the linked account has been found, when the account expiration date is earlier than the date part (first 10 characters) of the transaction's original timestamp, the system shall set the failure reason to 103 with description 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'.

REQ-F-028: [Ubiquitous] The system shall perform the account expiration check after the credit limit check, so that when both checks fail the failure reason ends as 103, replacing 102.

REQ-F-029: [Event-driven] When a daily transaction has a non-zero failure reason, the system shall increment the reject count by one.

REQ-F-030: [Event-driven] When a daily transaction has a non-zero failure reason, the system shall write a reject record to the daily rejects file consisting of the full daily transaction data and a validation trailer carrying the failure reason code and its description.

REQ-F-031: [Unwanted] If the write of a reject record to the daily rejects file is not successful, then the system shall abend the run.

REQ-F-032: [Event-driven] When the run ends with a reject count greater than 0, the system shall set the job return code to 4 to signal that one or more transactions were rejected.

REQ-F-033: [Event-driven] When a transaction passes validation, the system shall post it in this order: update the transaction category balance; update the account record; write the posted transaction to the transaction data store.

REQ-F-034: [Event-driven] When a transaction passes validation, the system shall build the posted transaction record by copying from the daily transaction the identifier, type code, category code, source, description, amount, merchant id, merchant name, merchant city, merchant zip, card number and original timestamp.

REQ-F-035: [Event-driven] When a posted transaction record is built, the system shall set its processed timestamp to the current date and time.

REQ-F-036: [Ubiquitous] The system shall format the processed timestamp as a 26-character value of year-month-day-hour.minute.second.millisecond, with '-' separating year, month and day and separating the date from the time, '.' separating hour, minute, second and milliseconds, and the remaining fractional digits filled with '0000'.

REQ-F-037: [Event-driven] When a validated transaction is posted, the system shall look up the category balance in the category balance data store keyed by the cross-referenced account identifier, the transaction type code and the transaction category code, with the create indicator defaulting to 'N' and set to 'Y' when no record exists.

REQ-F-038: [Event-driven] When no category balance exists for the transaction's account, type and category (create indicator 'Y'), the system shall create and store a new category balance record with all fields cleared, the account identifier from the cross-reference, the type code and category code from the transaction, and a balance equal to the transaction amount.

REQ-F-039: [Event-driven] When a category balance already exists for the transaction's account, type and category (create indicator not 'Y'), the system shall add the transaction amount to the existing category balance and rewrite the updated record.

REQ-F-040: [Unwanted] If the category balance lookup neither succeeds nor reports not-found, then the system shall set the application result to 12 and abend the run.

REQ-F-041: [Unwanted] If the processing result is not successful before the category balance is created or updated, then the system shall abend the run.

REQ-F-042: [Unwanted] If storing a new or updated category balance record is not successful, then the system shall abend the run.

REQ-F-043: [Event-driven] When a validated transaction is posted to its account, the system shall add the transaction amount to the account's current balance, also add it to the current cycle credit when the amount is zero or positive or to the current cycle debit when the amount is negative, and rewrite the account record to the account master data store.

REQ-F-044: [Unwanted] If the account is not found when rewriting the account record, then the system shall set the failure reason to 109 with description 'ACCOUNT RECORD NOT FOUND'.

REQ-F-045: [Event-driven] When a valid transaction has been applied to its account, the system shall write the posted transaction to the transaction data store keyed by the transaction identifier.

REQ-F-046: [Unwanted] If the write of the posted transaction to the transaction data store is not successful, then the system shall abend the run.


### Non-Functional Requirements

REQ-N-002: [Unwanted] If the run fails, then the system shall discard that run's daily rejects output so that no partial reject output survives a failed run.

REQ-N-003: [State-driven] While the run executes, the system shall access the transaction data store, card cross-reference data store, account master data store and category balance data store in shared mode.


### Open Questions

OQ-008: Failure reason 109 is set during posting after the category balance has already been updated, and no rule states whether such a transaction is then counted or written as a reject; should the modernized system roll back the category balance update or reject the transaction in this case? — Owner: business analyst, card operations

OQ-009: Posting updates the category balance, account and transaction stores in sequence, and failures abend the run with no rule describing rollback of updates already applied; what transactional boundary and restart behavior is required for partially posted runs? — Owner: batch operations / architecture team

OQ-010: The expiration check compares the account expiration date against the first 10 characters of the original timestamp; the date representation of both values is not stated, so the intended comparison semantics (calendar date versus text comparison) should be confirmed. — Owner: data architecture team


---


## 3. Combined Transaction Master Loading
As a batch operations team, I want the backed-up transactions and the system-generated transactions merged in transaction ID order and loaded into the transaction master, so that the transaction master holds both the existing and the system-generated transactions for downstream use.

**Restart/Recovery:** The combine phase discards its output if it fails, so no partial combined file survives a failed run. The combine phase does not gate the load phase. See OQ-001.

### Requirements

REQ-F-047: [Ubiquitous] The system shall combine the records of the current transact backup file (AWS.M2.CARDDEMO.TRANSACT.BKUP) and the current system transaction file (AWS.M2.CARDDEMO.SYSTRAN) into a new transact combined file (AWS.M2.CARDDEMO.TRANSACT.COMBINED), ordered in ascending transaction ID sequence, where the transaction ID is the 16-character key held in the first 16 positions of each record.

REQ-F-048: [Event-driven] When the combine of the transact backup file and the system transaction file completes successfully, the system shall retain the new transact combined file as the current combined transaction output.

REQ-F-049: [Event-driven] When the combined, transaction-ID-ordered transact combined file has been produced, the system shall copy every record of the transact combined file into the keyed transaction data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), so that the transaction data store reflects the merged existing and system-generated transactions.


### Non-Functional Requirements

REQ-N-004: [Unwanted] If the combine of the transact backup file and the system transaction file fails, then the system shall discard the new transact combined file so that no partial combined output persists.

REQ-N-005: [Ubiquitous] The system shall read the transact backup file and the system transaction file in shared mode during the combine, and shall open the transact combined file and the transaction data store in shared mode during the load.


### Open Questions

OQ-011: The load into the transaction data store has no coded condition on the outcome of the combine. Should the load be skipped when the combine fails, rather than running against a missing or prior transact combined file? Owner: batch operations / business owner.

OQ-012: The rules state that all records of the transact combined file are copied into the transaction data store. They do not state whether existing records in the transaction data store are cleared first, replaced on matching transaction ID, or rejected as duplicates. What is the intended load semantics? Owner: data owner for transactions.


---


## 4. Disclosure Group Reference Data Load
As a batch operations team, I want all disclosure group records loaded from the sequential source into the keyed disclosure group store so that the store is populated and ready for lookup by downstream processing.

**Category:** setup
**Data flow:** Reads the Disclosure group file and writes every record into the Discount group data store. A processing listing is written to the job output.

### Requirements

REQ-F-050: [Event-driven] When the disclosure group reference data load executes, the system shall copy all disclosure group records from the Disclosure group file (AWS.M2.CARDDEMO.DISCGRP.PS) into the keyed Discount group data store (AWS.M2.CARDDEMO.DISCGRP.VSAM.KSDS).

REQ-F-051: [Ubiquitous] The system shall load the disclosure group records into the existing Discount group data store and shall neither create nor delete that data store as part of the load.

REQ-F-052: [Event-driven] When the disclosure group reference data load executes, the system shall write a processing listing to the job output.


### Non-Functional Requirements

REQ-N-006: [State-driven] While the disclosure group reference data load is reading the Disclosure group file, the system shall read it under shared access so that other jobs can still read it.

REQ-N-007: [State-driven] While the disclosure group reference data load is writing to the Discount group data store, the system shall hold that data store for exclusive use so that no other job updates it during the load.


### Open Questions

OQ-013: The load writes into an existing keyed data store that it neither creates nor deletes; the expected handling of records already present in the store (replace, reject duplicates, or require an empty store) is not stated. — Owner: batch operations team

OQ-014: The keyed target is referred to as the "keyed disclosure group file" in the load description but is catalogued as the "Discount group data store"; confirm whether "disclosure" or "discount" is the correct business name for this store. — Owner: data architecture team

OQ-015: No behavior is stated for a load that fails partway through (for example, whether partially loaded records remain in the Discount group data store and whether the load can be rerun safely). — Owner: batch operations team


---


## 5. Transaction Category Balance Loading
As a batch operations team, I want all transaction category balance records loaded from the flat source file into the keyed master so that the keyed master is populated with the balance records and ready for downstream use.

### Requirements

REQ-F-053: [Event-driven] When the transaction category balance load executes, the system shall copy all transaction category balance records from the category balance file (AWS.M2.CARDDEMO.TCATBALF.PS) into the keyed category balance data store (AWS.M2.CARDDEMO.TCATBALF.VSAM.KSDS).

REQ-F-054: [Event-driven] When the transaction category balance load completes, the system shall leave the category balance data store populated with the category balance file's balance records for downstream use.

REQ-F-055: [Ubiquitous] The system shall write the transaction category balance load's processing report to the job's printed output.


### Non-Functional Requirements

REQ-N-008: [Ubiquitous] The system shall read the category balance file under shared access during the transaction category balance load.

REQ-N-009: [State-driven] While the transaction category balance load is running, the system shall hold the category balance data store for exclusive use so that no other process changes it mid-copy.


### Open Questions

OQ-016: The rule does not state whether records already present in the category balance data store are replaced, merged, or must be absent before the load. What is the intended behavior for pre-existing records? — Owner: batch operations / data owner

OQ-017: The rule does not state how a category balance file record whose key already exists in the category balance data store, or a record that cannot be written, is handled. Should the load stop, skip, or report such records? — Owner: batch operations / data owner

OQ-018: The rule does not state restart or recovery behavior if the load is interrupted after a partial copy. Is the load expected to be rerunnable from the beginning? — Owner: batch operations


---


## 6. Daily Transaction Master Loading and Alternate Key Indexing
As a batch operations team, I want the transaction master populated from the daily transaction initial file and indexed by alternate key so that transactions can be looked up by their alternate key using the freshly loaded records.

### Requirements

REQ-F-056: [Ubiquitous] The system shall copy every record of the initial daily transaction file (AWS.M2.CARDDEMO.DALYTRAN.PS.INIT) into the keyed transaction data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), so that the transaction data store holds the daily transaction records.

REQ-F-057: [Event-driven] When the copy of the initial daily transaction file into the transaction data store completes, the system shall produce a processing report of the copy in the job's printed output.

REQ-F-058: [Event-driven] When the transaction data store has been loaded from the initial daily transaction file, the system shall build the alternate index in the Transact AIX data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX) from the records of the transaction data store, making transactions accessible by their alternate key.

REQ-F-059: [Event-driven] When the alternate index build completes, the system shall produce a processing report of the build in the job's printed output.


### Non-Functional Requirements

REQ-N-010: [State-driven] While the load of the transaction data store is executing, the system shall access both the initial daily transaction file and the transaction data store in shared mode, permitting other users to access both stores during the load.


### Open Questions

OQ-019: Shared-mode access allows other users to access the transaction data store while the load is in progress, so they may observe a partially loaded store; should the modernized system preserve shared access during the load or isolate the load until it completes? — Owner: batch operations / data architecture team

OQ-020: The rules state that every record is copied into the transaction data store but do not state whether records already present in the transaction data store are replaced, retained, or cause the load to fail; what is the required behavior for pre-existing records? — Owner: business analyst for Daily Transaction Processing and Interest Posting

OQ-021: The rules do not identify which transaction field constitutes the alternate key, nor whether duplicate alternate key values are permitted; what is the alternate key definition and uniqueness rule? — Owner: data architecture team

OQ-022: The rules do not state the required behavior if the copy fails or completes only partially (for example, whether the alternate index build is skipped and whether the load is restartable); what recovery behavior is required? — Owner: batch operations team


---



## Job Dependencies

Batch processing schedules and execution dependencies (source: Control-M).

### MONTHLY-InterestCalculation

**Schedule:** Monthly, completes by 23:00
**Recovery:** RERUN

| Step | Job |
|------|-----|
| 1 | INTCALC |
| 2 | COMBTRAN |




## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
