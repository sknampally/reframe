# Account Statement Generation and Delivery — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Credit Card Account Statement Generation
As a statement operations team, I want a statement produced for every card cross-reference in both plain-text and HTML form, built from the card's customer, account and transaction data, so that each account holder receives a statement listing the card's transactions and total expenses.

**Restart/Recovery:** The card-ordered work file and both statement outputs are retained only when the producing processing completes successfully and are removed when it fails, so no partial output survives a failure. Each processing phase after the sort runs only when every earlier phase ended with return code 0.

### Requirements

REQ-F-001: [Ubiquitous] The system shall read the transaction data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), sort its records ascending first by card number (the 16 characters at position 263) and then by transaction ID (the first 16 characters), place the card number at the front of each output record ahead of the transaction ID, and write the result to a new sequential transaction file (AWS.M2.CARDDEMO.TRXFL.SEQ).

REQ-F-002: [Ubiquitous] When building each sorted output record, the system shall place the card number in positions 1-16 and follow it at position 17 with original positions 1-262 of the transaction record.

REQ-F-003: [Ubiquitous] When building each sorted output record, the system shall carry the original transaction record content starting at position 279 into the output record at position 279.

REQ-F-004: [Ubiquitous] When building each sorted output record, the system shall carry the original transaction record content carried at position 279 through original position 328.

REQ-F-005: [Event-driven] When every earlier phase of the job ended with return code 0, the system shall copy all records of the sequential transaction file into the keyed statement transaction data store (AWS.M2.CARDDEMO.TRXFL.VSAM.KSDS).

REQ-F-006: [Unwanted] If any earlier phase of the job ended with a non-zero return code, then the system shall skip loading the statement transaction data store.

REQ-F-007: [Event-driven] When every earlier phase of the job ended with return code 0, the system shall produce card statements using the statement transaction data store, the card cross-reference data store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), the account master data store (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) and the customer data store (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) as inputs, writing a new plain-text statement file (AWS.M2.CARDDEMO.STATEMNT.PS) and a new HTML statement file (AWS.M2.CARDDEMO.STATEMNT.HTML).

REQ-F-008: [Unwanted] If any earlier phase of the job ended with a non-zero return code, then the system shall not produce the statement file or the HTML statement file.

REQ-F-009: [Complex] While transactions are being loaded into the per-card transaction table, when a transaction is read whose card number equals the saved card number, the system shall add one to the current card's transaction count.

REQ-F-010: [Complex] While transactions are being loaded into the per-card transaction table, when a transaction is read whose card number differs from the saved card number, the system shall record the previous card's transaction count in that card's per-card counter, advance to the next card slot and restart the transaction count at 1.

REQ-F-011: [Event-driven] When a transaction has been counted during loading, the system shall store the transaction's card number, transaction ID and transaction details in the card table at the current card slot and transaction position, and save the card number as the new saved card number.

REQ-F-012: [Event-driven] When the transaction source reaches end of data during loading, the system shall record the last card's transaction count in that card's per-card counter at the current card slot, so the final card's transactions are included, and set the processing stage to 'XREFFILE' so the cross-reference source is processed next.

REQ-F-013: [State-driven] While card cross-references remain (end-of-file flag is 'N'), the system shall read the next card cross-reference and, if one was found, retrieve the customer and account, write the statement header and account details, reset the statement total to zero, and write the card's transactions, totals and footer.

REQ-F-014: [Event-driven] When the card cross-reference read reaches end of data, the system shall produce no statement for that cycle, set the end-of-file flag to 'Y' and stop producing statements.

REQ-F-015: [Event-driven] When the customer and account for a card cross-reference have been retrieved, the system shall reset the statement lines and build the holder name from the first name, middle name and last name, each cut at its first space and separated by single spaces.

REQ-F-016: [Event-driven] When the customer and account for a card cross-reference have been retrieved, the system shall copy customer address lines 1 and 2 as they are, build statement address line 3 by joining customer address line 3, state code, country code and ZIP, each cut at its first space and separated by single spaces, and place the account ID, current balance and FICO score into the statement fields.

REQ-F-017: [Event-driven] When the statement content for a card has been assembled, the system shall write to the statement file, in order: the 'START OF STATEMENT' banner; the holder name; the three address lines; a separator; the 'Basic Details' header; a separator; the account ID; the current balance; the FICO score; a separator; the 'TRANSACTION SUMMARY' header; a separator; the column headings 'Tran ID', 'Tran Details', 'Tran Amount'; a separator.

REQ-F-018: [State-driven] While listing a statement's transactions, the system shall scan the card slots in order from the first slot, stopping after the last loaded slot or as soon as a slot's card number is greater than the statement's cross-reference card number.

REQ-F-019: [Event-driven] When a scanned slot's card number equals the statement's cross-reference card number, the system shall, for each stored transaction of that card up to its transaction count, restore the transaction ID and details into the current transaction, write a transaction detail line, and add the transaction amount to the statement total.

REQ-F-020: [Event-driven] When a transaction of the statement's card is listed, the system shall write to the statement file a detail line containing the transaction ID, description and amount, with a '$' before the amount.

REQ-F-021: [Event-driven] When all transactions for the statement's card have been listed, the system shall write to the statement file a dash separator line, the total-expenses line labelled 'Total EXP:' showing the accumulated statement total with a '$' amount, and the 'END OF STATEMENT' banner line.

REQ-F-022: [Event-driven] When a new statement is started for a card, the system shall write to the HTML statement file the page header ending with the title 'HTML Table Layout', a centred table whose first row heading reads '<h3>Statement for Account Number: ' followed by the account ID, a second row showing the bank identity 'Bank of XYZ', '410 Terry Ave N' and 'Seattle WA 99999', and an opened third row with a grey details cell for the holder details.

REQ-F-023: [Event-driven] When the HTML statement header has been written and the holder details are assembled, the system shall write to the HTML statement file the holder name as a 16px paragraph followed by the three address lines as one paragraph each, with each value cut at its first double space.

REQ-F-024: [Event-driven] When the HTML holder name and address have been written, the system shall write to the HTML statement file a 'Basic Details' section header row followed by 'Account ID         : ' with the account ID, 'Current Balance    : ' with the current balance, and 'FICO Score         : ' with the FICO score.

REQ-F-025: [Event-driven] When a transaction of the statement's card is listed, the system shall write to the HTML statement file a table row with three cells: the transaction ID, the description (49 characters), and the edited amount with a trailing sign in a right-aligned cell.


### Non-Functional Requirements

REQ-N-001: [Unwanted] If the sort phase fails, then the system shall remove the sequential transaction file so that no partial sorted copy survives, and shall retain it only when the phase completes successfully.

REQ-N-002: [Unwanted] If statement production fails, then the system shall remove both the statement file and the HTML statement file, and shall retain them only when statement production completes successfully.

REQ-N-003: [Ubiquitous] The system shall read the transaction data store, the statement transaction data store, the card cross-reference data store, the account master data store and the customer data store under shared read access during this job.


### Open Questions

OQ-001: The plain-text statement cuts name and address parts at their first space, while the HTML statement cuts the holder name and address lines at their first double space; is this difference intended to be preserved? — Owner: statement business owner

OQ-002: The statement cycle states that a footer is written after the card's transactions, but no rule defines the HTML statement's total or footer content; what must the HTML statement contain after the transaction rows? — Owner: statement business owner

OQ-003: No rule states the maximum number of cards or transactions per card the per-card transaction table can hold, nor the behavior when that capacity is exceeded; what limits and overflow handling are required? — Owner: batch operations / architecture

OQ-004: No rule states the statement content for a card cross-reference with no transactions, or the behavior when the customer or account for a cross-reference cannot be retrieved; what outcome is required? — Owner: statement business owner


---


## 2. Account Statement PDF Generation
As a statement operations team, I want the plain-text customer statements converted into a PDF document after statement generation so that a PDF version of the statements is available for viewing and distribution.

**Restart/Recovery:** The conversion runs only when every earlier step of the job ended with return code 0, so no PDF is produced from incomplete statement data.

### Requirements

REQ-F-026: [Event-driven] When statement generation has completed and every earlier step of the job ended with return code 0, the system shall convert the plain-text customer statements in the statement file (AWS.M2.CARDDEMO.STATEMNT.PS) into a PDF document written to the PDF output dataset AWS.M2.CARDDEMO.STATEMNT.PS.PDF.

REQ-F-027: [Unwanted] If any earlier step of the job ended with a return code other than 0, then the system shall skip the PDF conversion so that no PDF is produced from incomplete statement data.

REQ-F-028: [Ubiquitous] The system shall perform the text-to-PDF conversion with an empty parameter and with the browse option set to `Y`, taking the statement file as input.


### Non-Functional Requirements

REQ-N-004: [Ubiquitous] The system shall read the statement file in shared mode during PDF conversion so that other jobs can read the statement file at the same time.


### Open Questions

OQ-005: The business meaning of the browse option value `Y` used during conversion is not stated. Does the modernized PDF generation need an equivalent setting, and what behavior should it produce? — Owner: statement operations team

OQ-006: The PDF output dataset (AWS.M2.CARDDEMO.STATEMNT.PS.PDF) has no canonical data store name. What name and retention approach should the modernized system use for the generated PDF statements? — Owner: data architecture team


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
