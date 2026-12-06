# Unassigned-Programs — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Caller-Requested Processing Delay
As a calling program, I want to pause my processing for a delay interval I supply so that I can wait before continuing.

### Requirements

REQ-F-001: [Event-driven] When a calling program requests a processing delay, the system shall take the fullword delay value referenced by the caller's first parameter (offset 0), place it in the timer control area, and start the interval timer with that delay.

REQ-F-002: [Ubiquitous] The system shall use the caller-supplied delay value as received, without validating or changing it before starting the interval timer.


### Open Questions

OQ-001: The delay value is used without validation, so a zero, negative or excessively large value is passed directly to the interval timer. Should the modernized service validate or bound the delay value? — Owner: application architecture team


---


## 2. Card Cross-Reference Record Listing
As a batch operations team, I want every card cross-reference record listed so that the cross-reference content can be reviewed.

### Requirements

REQ-F-003: [State-driven] While the end-of-file flag is 'N', the system shall open the card cross-reference data store, then repeatedly retrieve the next card cross-reference record and show it while the end-of-file flag remains 'N', stopping once the flag is 'Y'.


### Open Questions

OQ-002: The retrieval step also shows the record on a successful read, so each card cross-reference record is shown twice. Should the modernized listing show each record once? — Owner: batch operations team


---


## 3. Card Record Listing
As a batch operations team, I want every card record listed in sequence so that card content can be reviewed.

### Requirements


REQ-F-005: [Event-driven] When the end-of-file flag becomes 'Y', the system shall stop the listing and shall not show a card for the read that reached end of file.


### Open Questions

OQ-009: [Unverified — no traceable business rule; confirm] While the end-of-file flag is not 'Y', the system shall retrieve the next card from the card data store (CARDFILE-FILE) and show the card record, including its card number, account and cardholder details, whenever the end-of-file flag is still 'N' after the retrieval.

---


## 4. Catalog Inventory Report
As a batch operations team, I want a fresh catalog inventory report of all CardDemo entries so that the current set of catalogued files is documented.

### Requirements

REQ-F-006: [Event-driven] When the prior report cleanup ended with return code 0, the system shall list all catalog entries under the CardDemo qualifier (AWS.M2.CARDDEMO) with full catalog detail into a new Listcat file (AWS.M2.CARDDEMO.LISTCAT).

REQ-F-007: [Unwanted] If any earlier step ended with a return code other than 0, the system shall not produce the catalog listing report.

REQ-F-008: [Event-driven] When the listing step ends successfully, the system shall keep and catalogue the Listcat file.


### Non-Functional Requirements

REQ-N-001: [Unwanted] If the listing step fails, the system shall delete the Listcat file so that no partial report survives.


---


## 5. Customer Record Listing
As a batch operations team, I want every customer record listed so that customer content can be reviewed.

### Requirements

REQ-F-009: [State-driven] While the end-of-file flag is not 'Y', the system shall fetch the next customer record from the customer data store (CUSTFILE-FILE) and show the customer record whenever the end-of-file flag is still 'N' after the fetch.

REQ-F-010: [Event-driven] When the end-of-file flag becomes 'Y', the system shall end the listing loop.


### Open Questions

OQ-003: A successfully read customer record is shown twice, once by the fetch step and once by the listing loop. Should the modernized listing show each record once? — Owner: batch operations team


---


## 6. Customer Master Reading Run
As a batch operations team, I want the customer master reader run against the customer master so that its output is available in the run's output listing.

### Requirements

REQ-F-011: [Ubiquitous] The system shall run the customer master reader against the customer data store (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) and direct the reader's output and messages to the run's output listing.

REQ-F-012: [Ubiquitous] The system shall not update the customer data store during the customer master reading run.


### Non-Functional Requirements

REQ-N-002: [Ubiquitous] The system shall open the customer data store for shared read-only access during the customer master reading run so that other runs may read it at the same time.


---


## 7. Daily Transaction Account Verification
As a batch operations team, I want each daily transaction's card resolved to an account and the account verified so that transactions referring to missing accounts are reported.

### Requirements

REQ-F-013: [Event-driven] When the run starts, the system shall prepare its input files in order: daily transactions; customers; card cross-reference; cards; accounts; transactions.

REQ-F-014: [State-driven] While the end-of-daily-transactions indicator is 'N', the system shall retrieve the next daily transaction and process it, repeating until the indicator is set to 'Y', with the indicator starting at 'N'.

REQ-F-015: [Event-driven] When a transaction's card number must be resolved to an account, the system shall retrieve the entry from the card cross-reference data store keyed by the card number and set the cross-reference read status to 4 when no entry exists.

REQ-F-016: [Event-driven] When the account linked to a transaction's card must be verified, the system shall retrieve the account record from the account file (ACCOUNT-FILE) keyed by the account identifier and set the account read status to 4 when no account exists.

REQ-F-017: [Complex] While the transaction's card number was found in the card cross-reference (cross-reference read status = 0), when the account lookup for the linked account returns a status other than 0, the system shall display 'ACCOUNT ' followed by the account identifier and ' NOT FOUND'.


### Open Questions

OQ-004: The handling for a daily transaction whose card number is not found in the card cross-reference is not stated for the account verification run. What should happen in that case? — Owner: batch operations team


---


## 8. Daily Transaction Card Cross-Reference Inquiry
As a batch operations team, I want each daily transaction's card looked up in the card cross-reference so that the linked account and customer are shown.

### Requirements

REQ-F-018: [Event-driven] When the run starts, the system shall perform startup checks for these files in order: daily transaction; customer; cross-reference; card; account; transaction.

REQ-F-019: [State-driven] While the daily-transaction-processed flag is not 'Y', the system shall read the next daily transaction while the flag is 'N', carry its card number into the cross-reference card number, and look up its cross-reference details.

REQ-F-020: [Event-driven] When a daily transaction's card number is found in the card cross-reference data store, the system shall show the card number labelled 'CARD NUMBER: ', the linked account identifier labelled 'ACCOUNT ID : ' and the linked customer identifier labelled 'CUSTOMER ID: '.


### Open Questions

OQ-005: The handling for a daily transaction whose card number is not found in the card cross-reference is not stated for the cross-reference inquiry run. What should happen in that case? — Owner: batch operations team


---


## 9. Daily Transaction Card Verification
As a batch operations team, I want each daily transaction shown and its card verified so that transactions with unverifiable cards are skipped and reported.

### Requirements

REQ-F-021: [Event-driven] When the run starts, the system shall prepare its input and output stores in sequence: daily transactions; customers; card cross-reference; cards; accounts; transactions.

REQ-F-022: [State-driven] While the end-of-file indicator is 'N', the system shall retrieve the next daily transaction and show the full daily transaction record whenever the indicator is still 'N' after the retrieval, stopping once the indicator becomes 'Y'.

REQ-F-023: [Event-driven] When a daily transaction is processed, the system shall reset the verification status to 0 and check the transaction's card number against the card cross-reference.

REQ-F-024: [Unwanted] If the transaction's card number is not found in the card cross-reference (verification status is not 0), then the system shall show 'CARD NUMBER ' followed by the card number, ' COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-' and the transaction identifier, and skip the transaction.


### Open Questions

OQ-006: The follow-up handling for a daily transaction whose card is verified (verification status 0) is not stated. What processing should a verified transaction receive? — Owner: batch operations team


---


## 10. Date Format Conversion Service
As a calling program, I want a supplied date converted between compact YYYYMMDD and dashed YYYY-MM-DD formats so that I receive the date in the format I need.

### Requirements

REQ-F-025: [Event-driven] When a date conversion request is received, the system shall validate the input date as compact (YYYYMMDD) for input format type '1', validate it as dashed (YYYY-MM-DD) for input format type '2', and reject the request as invalid input for any other input format type.

REQ-F-026: [Complex] While the input format type is '1', when the input date has a dash ('-') at position 5 or the output format type is '2', the system shall reject the request as invalid input.

REQ-F-027: [Complex] While the input format type is '1' and the request passed validation, when the compact date conversion is performed, the system shall build the output date as YYYY-MM-DD from the YYYYMMDD input date by inserting dashes ('-') after the year and the month, and return to the caller.

REQ-F-028: [Complex] While the input format type is '2', when the output format type is '1', the system shall reject the request as invalid input.

REQ-F-029: [Complex] While the input format type is '2' and the request passed validation, when the dashed date conversion is performed, the system shall build the output date as YYYYMMDD by taking the year, month and day from the YYYY-MM-DD input date and dropping the separators, and return to the caller.

REQ-F-030: [Ubiquitous] The system shall not verify the dash positions of a dashed (input format type '2') input date before converting it.

REQ-F-031: [Unwanted] If the date conversion request fails input-type, date, or output-type validation, then the system shall set the error message to 'INVALID INPUT' and return without building an output date.


### Open Questions

OQ-007: A check that would reject dashed input dates without a dash at position 5 exists but is inactive, so malformed dashed dates are converted without validation. Should the modernized service validate dashed input dates? — Owner: application architecture team


---


## 11. CICSMAP Physical Screen Map Build
As a build team, I want the CICSMAP physical screen map built into the load library so that the map is available for online use.

### Requirements

REQ-F-032: [Ubiquitous] The system shall run the map build procedure for the map CICSMAP using the supplied high-level qualifier, so that its copy, assembly and link-edit steps all act on the CICSMAP map member.

REQ-F-033: [Ubiquitous] The system shall assemble the map source work copy (Bmscmp tempm file) in physical-map mode with parameter 'SYSPARM(MAP),DECK,NOLOAD', resolving macros from the online-region macro library, the system macro library and the CEE SCEEMAC data store (CEE.SCEEMAC), and write a temporary object deck (Bmscmp map file) that is passed to the link-edit step.

REQ-F-034: [Ubiquitous] The system shall link-edit the Bmscmp map file with parameter 'LIST,LET,XREF', store the result as the map member in the Carddemo LOADLIB data store (AWS.M2.CARDDEMO.LOADLIB), and delete the Bmscmp map file afterwards.


---


## 12. Screen Map Definition Copybook Generation
As a build team, I want the map definition copybook generated from the staged map source so that a current map definition member is available.

### Requirements

REQ-F-035: [Event-driven] When the staged map source work copy is available from the previous step, the system shall assemble the Bmscmp tempm file with parameter 'SYSPARM(DSECT),DECK,NOLOAD' using the online-system macro library, the system macro library and the CEE SCEEMAC data store.

REQ-F-036: [Ubiquitous] The system shall write the definition-generation listing to the map's member of the listing library and the punched output to the map's member of the copybook library, producing no load output.


### Non-Functional Requirements

REQ-N-003: [Ubiquitous] The system shall hold the map's copybook-library member for exclusive use while the punched output is written.


---


## 13. Daily Transaction History Retention
As a batch operations team, I want the daily transaction file history bounded so that only recent daily transaction files are kept.

### Requirements

REQ-F-037: [Ubiquitous] The system shall define the daily transaction file (AWS.M2.CARDDEMO.TRANSACT.DALY) as a generation group retaining up to 5 generations, with each generation that rolls off the limit erased.


---


## 14. System Transaction History Retention
As a batch operations team, I want the system transaction file history bounded so that older system transaction data does not accumulate.

### Requirements

REQ-F-038: [Ubiquitous] The system shall define the generation group base for the system transaction file (AWS.M2.CARDDEMO.SYSTRAN) so that it retains at most 5 generations and erases the oldest generation when the limit is exceeded.


---


## 15. Transaction Alternate Index Build
As a batch operations team, I want the transaction alternate index built from the transaction master so that transactions are accessible by their alternate key.

### Requirements

REQ-F-039: [Ubiquitous] The system shall build the Transact AIX data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX) from the records of the transaction data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), so that transactions are accessible by their alternate key as well as their primary key, and report the build outcome in the run's printed output.


---


## 16. Transaction Report History Retention
As a batch operations team, I want the transaction report history bounded so that each report run is kept as its own edition and outdated reports do not accumulate.

### Requirements

REQ-F-040: [Ubiquitous] The system shall establish the transaction report file (AWS.M2.CARDDEMO.TRANREPT) as a generation group that keeps at most 10 report generations, so that each report run is retained as its own edition and the oldest edition beyond the limit is no longer kept.

REQ-F-041: [Ubiquitous] The system shall define the transaction report file generation group so that it keeps at most 5 generations and erases any generation that rolls off beyond that limit.


### Open Questions

OQ-008: Two definitions of the transaction report file generation group state different limits (10 generations and 5 generations with erasure). Which retention limit applies, and should rolled-off editions be erased? — Owner: batch operations team


---


## 17. Card Cross-Reference Master Reading Run
As a batch operations team, I want the card cross-reference reading program run against the card cross-reference master so that its output is available in the run's output listing.

### Requirements

REQ-F-042: [Ubiquitous] The system shall run the card cross-reference reading program with the card cross-reference data store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS) as read-only input and route its messages and printed output to the run's output listing, leaving the store unchanged.


### Non-Functional Requirements

REQ-N-004: [Ubiquitous] The system shall open the card cross-reference data store in shared read mode during this run so that it stays available to other users.


---


## 18. Card Master Listing Run
As a batch operations team, I want the card master reading program run against the card master so that its output is available in the run's print output.

### Requirements

REQ-F-043: [Ubiquitous] The system shall run the card master reading program with no parameters against the card data store (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS), opened read-only, and send the program's output to the run's print output.


### Non-Functional Requirements

REQ-N-005: [Ubiquitous] The system shall open the card data store with shared access during the card master listing run so that other users can keep using it during the run.


---


## 19. Combined Transaction History Retention
As a batch operations team, I want the combined transaction file history bounded so that only the latest combined transaction files are kept.

### Requirements

REQ-F-044: [Ubiquitous] The system shall define the Transact combined file (AWS.M2.CARDDEMO.TRANSACT.COMBINED) as a generation group that retains at most 5 generations and erases each generation that rolls off beyond that limit.


---


## 20. Transaction Backup Generation Retention
As a batch operations team, I want rolling transaction backups bounded so that only the most recent backups are kept and superseded backup storage is released.

### Requirements

REQ-F-045: [Ubiquitous] The system shall create the Transact backup file (AWS.M2.CARDDEMO.TRANSACT.BKUP) generation group retaining at most 5 backup generations and erasing each oldest generation when a newer one exceeds the limit.


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
