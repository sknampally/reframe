# Master Data Loading and Branch Migration — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Account Master File Population
As a batch operations team, I want the account master populated from the sequential account data so that it holds the account records supplied in the account data file.

**Category:** setup
**Data flow:** Reads the account data file (AWS.M2.CARDDEMO.ACCTDATA.PS) and writes to the account master data store (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS).

### Requirements

REQ-F-001: [Event-driven] When the account master load executes, the system shall read every account record from the account data file and copy each record into the account master data store.

REQ-F-002: [Ubiquitous] The system shall write the account records into the existing account master data store, so that the outcome is an account master holding the account records supplied in the account data file.

REQ-F-003: [Event-driven] When the account master load executes, the system shall send the copy's processing report to the job's printed output.


### Non-Functional Requirements

REQ-N-001: [State-driven] While the account master load is running, the system shall use the account data file and the account master data store with shared access, permitting other jobs to use both at the same time.


### Open Questions

OQ-001: The account master data store must already exist before the load. Should the modernized process fail, create the store, or take another action when it does not exist? — Owner: data migration team

OQ-002: No behavior is specified for an incoming account record whose key already exists in the account master data store. Should such a record replace the stored record, be rejected, or be reported? — Owner: data migration team

OQ-003: Shared access allows other jobs to read or update the account master data store while it is being loaded. Is this concurrent use intended, or should the modernized load isolate the store until the load completes? — Owner: batch operations team


---


## 2. Card Master Data Loading and Indexing
As a batch operations team, I want the card records from the card flat file loaded into the keyed card master and indexed by an alternate key, so that card records can be looked up by either the primary key or the alternate key.

**Category:** setup
**Purpose:** Fills the card data store with the records held in the card data file, then builds an alternate index over the loaded card data store.
**Data flow:** Reads the card data file (AWS.M2.CARDDEMO.CARDDATA.PS) and writes the card data store (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS). It then reads the card data store as the base and fills the Carddata AIX data store (AWS.M2.CARDDEMO.CARDDATA.VSAM.AIX).

### Requirements

REQ-F-004: [Ubiquitous] The system shall copy every card record from the sequential card data file into the keyed card data store, so that the card data store holds the card data file's card records.

REQ-F-005: [Ubiquitous] The system shall require both the card data file and the card data store to already exist before the card load runs, and shall use both data stores in shared mode.

REQ-F-006: [Event-driven] When the card data store has been loaded from the card data file, the system shall build the Carddata AIX data store from the records of the card data store. This provides a secondary keyed access path, so that card records can be looked up by the alternate key as well as by the primary key.


### Open Questions

OQ-004: No rule states which card record field forms the alternate key of the Carddata AIX data store, or whether that key permits duplicate values. — Owner: data architecture team

OQ-005: No rule states whether the load replaces or adds to records already present in the pre-existing card data store. No rule states how duplicate primary keys found during the copy are handled. — Owner: data migration team

OQ-006: No rule states what happens if the card load fails or loads only part of the data. This includes whether the alternate index build is skipped and whether a partially loaded card data store is rolled back. — Owner: batch operations team

OQ-007: Shared-mode access means other processes may access the card data file and the card data store while the load runs. Should the modernized load allow this, or require exclusive access during the load and index build? — Owner: batch operations team


---


## 3. Customer Profile Branch Migration Export
As a batch operations team, I want customers, accounts, card cross-references, transactions and cards exported into a single export file in a fixed entity order, so that the portfolio data can be migrated with a uniform branch and region stamp, one run timestamp and a continuous record sequence.

**Category:** interface
**Data flow:** Reads the customer data store (CUSTDATA), the account master data store (ACCTDATA), the card cross-reference data store (CARDXREF), the transaction data store (TRANSACT) and the card data store (CARDDATA). Writes the card data export file (EXPORT.DATA).

### Requirements

REQ-F-007: [Ubiquitous] The system shall run the export with the customer data store, account master data store, card cross-reference data store, transaction data store and card data store as inputs and the card data export file as its documented output.

REQ-F-008: [Ubiquitous] The system shall prepare the run by generating the run timestamp and opening the files, then export all customers, then all accounts, then all card cross-references, then all transactions, and finally all cards, strictly in that sequence.

REQ-F-009: [Ubiquitous] The system shall write every exported entity to the same card data export file, so that the record sequence in the file follows the entity order customers, accounts, card cross-references, transactions, cards.

REQ-F-010: [Event-driven] When the export run starts, the system shall capture the current system date and time and build a single run timestamp in the form YYYY-MM-DD HH:MM:SS followed by '.00', where the date is year, month and day joined by '-', the time is hour, minute and second joined by ':', and a space separates date and time.

REQ-F-011: [Ubiquitous] The system shall stamp the one run timestamp built at run start on every export record written in the run.

REQ-F-012: [Ubiquitous] For every export record, the system shall build a cleared export record, add one to a run-wide sequence counter, and stamp the resulting value as the record's sequence number.

REQ-F-013: [Ubiquitous] The system shall stamp every export record with branch '0001' and region 'NORTH'.

REQ-F-014: [State-driven] While customer records remain in the customer data store, the system shall write one export record of type 'C' per customer carrying customer id; first, middle and last name; the three address lines; state, country and ZIP; both phone numbers; the SSN; the government ID; date of birth; EFT account id; the primary-cardholder indicator; and the FICO score.

REQ-F-015: [State-driven] While account records remain in the account master data store, the system shall write one export record of type 'A' per account carrying account id; active status; current balance; credit limit; cash credit limit; open, expiration and reissue dates; current-cycle credit and debit; ZIP; and group id.

REQ-F-016: [State-driven] While cross-reference records remain in the card cross-reference data store, the system shall write one export record of type 'X' per cross-reference carrying the card number, customer id and account id that the cross-reference links.

REQ-F-017: [State-driven] While transaction records remain in the transaction data store, the system shall write one export record of type 'T' per transaction carrying transaction id; type code; category code; source; description; amount; merchant id, name, city and ZIP; card number; and the original and processing timestamps.

REQ-F-018: [State-driven] While card records remain in the card data store, the system shall write one export record of type 'D' per card carrying card number; account id; CVV code; embossed name; expiration date; and active status.

REQ-F-019: [Event-driven] When the end of an entity's input is reached, the system shall stop exporting that entity and proceed to the next entity in the export order.

REQ-F-020: [Unwanted] If a read of the customer, account, card cross-reference, transaction or card input returns an error other than end of file, then the system shall abend the run.

REQ-F-021: [Unwanted] If writing an export record to the card data export file is unsuccessful, then the system shall abend the run.

REQ-F-022: [Ubiquitous] The system shall direct the export run's messages and printed output to the job's printed output.


### Non-Functional Requirements

REQ-N-002: [State-driven] While the export runs, the system shall access the customer data store, account master data store, card cross-reference data store, transaction data store, card data store and card data export file in shared mode, so that other batch jobs and online users retain access to them.


### Open Questions

OQ-008: Branch '0001' and region 'NORTH' are fixed values on every export record; should the modernized export derive branch and region from source data or a parameter, or keep these constants? — Owner: business data owner

OQ-009: The rules do not state the starting value of the run-wide sequence counter; confirm whether numbering starts at 1 for each run. — Owner: migration team

OQ-010: The export carries the customer SSN and the card CVV code in clear; confirm whether these sensitive values must be exported, masked or protected in the modernized interface. — Owner: security team

OQ-011: The job supplies an existing card data export file as output; the rules do not state whether prior contents are replaced or retained. — Owner: batch operations team

OQ-012: The rules state an abend on read or write failure but do not describe handling of a partially written export file or restart after an abend. — Owner: batch operations team

OQ-013: Because inputs are accessed in shared mode while online and other batch users may update them, should the export guarantee a consistent point-in-time snapshot across the five entities? — Owner: architecture team


---


## 4. Branch Migration Customer Data Import
As a data migration team, I want the multi-record card data export file split into separate customer, account, card cross-reference, transaction and card output files, with unrecognised records reported, so that a normalized import set is available for loading into the target system and no partial import set survives a failed run.

**Restart/Recovery:** Each import output is newly created on every run, retained only when the run ends normally, and deleted if the run fails. A failed run therefore leaves no partial import set, and the run can be repeated from the start.

### Requirements

REQ-F-023: [Ubiquitous] The system shall read the card data export file (AWS.M2.CARDDEMO.EXPORT.DATA) and write new customer import file (AWS.M2.CARDDEMO.CUSTDATA.IMPORT), account import file (AWS.M2.CARDDEMO.ACCTDATA.IMPORT), card xref import file (AWS.M2.CARDDEMO.CARDXREF.IMPORT) and transaction import file (AWS.M2.CARDDEMO.TRANSACT.IMPORT) outputs as separate normalized files for the target system.

REQ-F-024: [State-driven] While records remain in the card data export file (end-of-file status '10' not yet reached), the system shall process the current export record according to its record type and then read the next record, starting with the first record read before processing begins and stopping once the end of the card data export file is reached.

REQ-F-025: [Event-driven] When an export record is read, the system shall route it by its record type: customer ('C') to customer record processing; account ('A') to account record processing; cross-reference ('X') to cross-reference record processing; transaction ('T') to transaction record processing; card ('D') to card record processing.

REQ-F-026: [Unwanted] If, when an export record of type 'C', 'A', 'X', 'T' or 'D' is routed for processing, the last operation on the corresponding customer output file (CUSTOMER-OUTPUT), account output file (ACCOUNT-OUTPUT), cross-reference output (XREF-OUTPUT), transaction output file (TRANSACTION-OUTPUT) or card output file (CARD-OUTPUT) was not successful ('00'), then the system shall end the run abnormally at that point and process nothing further.

REQ-F-027: [Event-driven] When a customer export record (type 'C') is processed, the system shall clear a customer record, fill it from the export data with customer id; first, middle and last names; the three address lines; state, country and postal codes; the two phone numbers as primary and secondary phone numbers; social security number; government-issued id; date of birth; electronic funds transfer account id; primary card holder indicator; FICO credit score, and write it to the customer output file.

REQ-F-028: [Event-driven] When an account export record (type 'A') is processed, the system shall clear an account record, copy into it the account id, active status, current balance, credit limit, cash credit limit, open date, expiration date, reissue date, current-cycle credit, current-cycle debit, zip code and group id from the export record, and write it to the account output file.

REQ-F-029: [Event-driven] When a card cross-reference export record (type 'X') is processed, the system shall clear a cross-reference record, set its card number and customer identifier from the export card number and customer identifier, convert the export account identifier from its binary form to the 11-digit account identifier, and write the record to the cross-reference output.

REQ-F-030: [Event-driven] When a transaction export record (type 'T') is processed, the system shall clear a transaction record, copy into it the transaction id, type code, category code, source, description, amount, merchant id, merchant name, merchant city, merchant zip, card number, origination timestamp and processing timestamp from the export record, and write it to the transaction output file. The amount and merchant id shall be converted from their packed and binary export forms to the transaction record's display forms.

REQ-F-031: [Event-driven] When a card data export record (type 'D') is processed, the system shall clear a card record, copy into it the card number, account id, verification code, embossed name, expiration date and active status from the export record, and write it to the card output file.

REQ-F-032: [Unwanted] If writing a customer, account, cross-reference, transaction or card record to its respective output file is not successful, then the system shall end the run abnormally.

REQ-F-033: [Unwanted] If an export record's type is not 'C', 'A', 'X', 'T' or 'D', then the system shall write to the error output file (ERROR-OUTPUT) an error line containing the current date and time as the detection timestamp, the offending record type, the record's sequence number and the fixed message 'Unknown record type encountered', separated by '|' delimiters, and continue processing with the next record.


### Non-Functional Requirements

REQ-N-003: [Ubiquitous] The system shall create each import output file new on every run, retain it only when the run ends normally, and delete it if the run fails, so that no partially written import set survives a failed run.

REQ-N-004: [Ubiquitous] The system shall read the card data export file as a shared input without taking exclusive control of it.


### Open Questions

OQ-014: The card output file is written for card records (type 'D'), but the job definition lists only customer, account, card cross-reference and transaction import files as retained outputs, with no card import file. Is the card output retained, discarded, or missing from the job definition, and should the modernized import produce a persistent card import file? — Owner: data migration team

OQ-015: The job definition references an error output among its stores but does not name the corresponding retained dataset or its retention behavior on failure. Should the error report from a failed run be retained for investigation, or deleted along with the import set? — Owner: data migration team


---


## 5. Customer Master File Loading
As a batch operations team, I want the customer master populated from the customer flat file so that the customer master holds the customer records supplied by the flat file.

### Requirements

REQ-F-034: [Event-driven] When the customer master load executes, the system shall copy every customer record from the sequential customer data file (AWS.M2.CARDDEMO.CUSTDATA.PS) into the keyed customer data store (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS).

REQ-F-035: [Ubiquitous] The system shall perform the customer master load against an already existing customer data file and an already existing customer data store, and shall neither create nor delete either of them.

REQ-F-036: [Event-driven] When the customer master load completes the copy, the system shall write the copy's processing report to the job output.


### Non-Functional Requirements

REQ-N-005: [State-driven] While the customer master load executes, the system shall access both the customer data file and the customer data store in shared mode.


### Open Questions

OQ-016: The rule does not state how records already present in the customer data store are treated when the flat file supplies a record with the same key (replace, reject, or fail the load), nor whether the store is expected to be empty before loading. — Owner: data migration team

OQ-017: The rule does not describe behaviour when an individual record cannot be written to the customer data store, or whether the load is restartable after an interruption. — Owner: batch operations team


---


## 6. Card Cross-Reference File Loading
As a batch operations team, I want card cross-reference records loaded from the flat file into the keyed cross-reference store and an alternate index built over them, so that the card cross-reference store can be looked up by either key.

**Category:** setup
**Data flow:** Reads the Card cross-reference file (AWS.M2.CARDDEMO.CARDXREF.PS). Populates the Card cross-reference data store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS). Then reads the Card cross-reference data store to populate the Cardxref AIX data store (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX).

### Requirements

REQ-F-037: [Event-driven] When the card cross-reference load job executes, the system shall copy all card cross-reference records from the Card cross-reference file into the Card cross-reference data store.

REQ-F-038: [Ubiquitous] The system shall neither create nor delete the Card cross-reference file or the Card cross-reference data store during the card cross-reference load.

REQ-F-039: [Event-driven] When the Card cross-reference data store has been loaded from the Card cross-reference file, the system shall build the Cardxref AIX data store from the records of the Card cross-reference data store. The resulting alternate keyed access path must match the freshly loaded data.

REQ-F-040: [Ubiquitous] The system shall write a processing report to the job output for the card cross-reference load and for the alternate index build.


### Non-Functional Requirements

REQ-N-006: [Ubiquitous] The system shall access both the Card cross-reference file and the Card cross-reference data store in shared mode during the card cross-reference load.


### Open Questions

OQ-018: The data stores are used in shared mode during the load. Should other processes be permitted to read or update the Card cross-reference data store while the load and the alternate index build are running? — Owner: batch operations team

OQ-019: The load does not create or delete the Card cross-reference data store. The rules do not state how records already present in that store are handled. Possible outcomes include replacement, rejection as duplicates, or a requirement that the store be empty first. — Owner: data migration team

OQ-020: The rules do not state the required behavior if the load fails or is interrupted. Should the alternate index build be skipped in that case? Is the job required to be restartable? — Owner: batch operations team


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
