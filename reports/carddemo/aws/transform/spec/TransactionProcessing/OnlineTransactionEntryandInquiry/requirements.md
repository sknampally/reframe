# Online Transaction Entry and Inquiry — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Transaction List Entry and Key Handling
As an operator, I want the transaction list to open on its first page and respond to my key presses so that I can browse and act on transactions.

### Requirements

REQ-F-001: [Event-driven] When the transaction list is opened with caller context and the list function is not yet in re-entry mode, the system shall set the error indicator to 'N' and the end-of-list indicator to 'N', request a full screen refresh, clear the message text and the screen message, and mark the list function as re-entered. It shall then build the first page of transactions as for the Enter key and display the transaction list screen.

REQ-F-002: [Complex] While the list function is in re-entry mode, when the operator presses Enter, the system shall capture the screen input and run the selection and list refresh processing.

REQ-F-003: [Complex] While the list function is in re-entry mode, when the operator presses PF7, the system shall capture the screen input and run the previous-page processing.

REQ-F-004: [Complex] While the list function is in re-entry mode, when the operator presses PF8, the system shall capture the screen input and run the next-page processing.

REQ-F-005: [Unwanted] If the operator presses a key other than Enter, PF3, PF7 or PF8, then the system shall not process the request and shall redisplay the list screen with the message 'Invalid key pressed. Please see below...' and the cursor on the transaction ID field.


### Open Questions

OQ-001: The behaviour when the transaction list is opened without caller context is not defined by the available rules. — Owner: business analyst

OQ-002: PF3 is recognised as a valid key, but its handling is not defined by the available rules. — Owner: business analyst


---


## 2. Transaction Selection from the List
As an operator, I want to mark a listed transaction with a selection code so that I can open the details of that transaction.

### Requirements

REQ-F-006: [Event-driven] When the operator submits the transaction list, the system shall examine the ten list rows in order from row 1 to row 10 and, for the first row whose selection code is neither blank nor low-values, record that row's selection code as the transaction selection code and that row's transaction ID as the selected transaction. Rows after the first marked row shall not be examined, so marks on later rows are ignored.

REQ-F-007: [Event-driven] When the operator submits the transaction list and none of the ten rows carries a selection code (every row's selection code is blank or low-values), the system shall clear the transaction selection code and the selected transaction to spaces so that no transaction is treated as selected, and continue with the list search and paging.

REQ-F-008: [Event-driven] When both the transaction selection code and the selected transaction are filled in and the selection code is 'S' or 's', the system shall transfer the operator, with the current context including the selected transaction ID, to the destination function named in the context to view the selected transaction, and end the list interaction.

REQ-F-009: [Unwanted] If a transaction is selected with an action code other than 'S' or 's', then the system shall set the message 'Invalid selection. Valid value is S', position the cursor on the transaction ID field, and continue list processing so the list is redisplayed with this message.


### Open Questions

OQ-003: The logic that sets the destination function for the transaction detail view is not defined by the available rules. — Owner: business analyst


---


## 3. List Starting Point and Search Filter
As an operator, I want to enter an optional starting transaction ID so that the list begins at the transaction I am interested in.

### Requirements

REQ-F-010: [Event-driven] When the Enter request is processed with a blank or empty search transaction ID, the system shall start the list from the first transaction by setting the start key to the lowest possible value.

REQ-F-011: [Event-driven] When the Enter request is processed with a numeric search transaction ID, the system shall start the list from the entered transaction ID.

REQ-F-012: [Unwanted] If the entered transaction ID is not blank and not numeric, then the system shall set the error indicator to 'Y', set the message 'Tran ID must be Numeric ...', position the cursor on the transaction ID field, and display the list screen with the error.

REQ-F-013: [Event-driven] When Enter processing completes its selection and starting-point checks, the system shall place the cursor on the transaction ID field, reset the page number to 0, and build and display the next page of transactions from the starting key.

REQ-F-014: [Event-driven] When Enter processing has rebuilt the list and no error was flagged (error indicator not 'Y'), the system shall clear the transaction ID entry field on the screen.


---


## 4. Forward and Backward Paging
As an operator, I want to page forward and backward through transactions ten at a time so that I can review the full transaction history.

### Requirements

REQ-F-015: [Event-driven] When the operator presses PF7, the system shall set the browse key to the first transaction ID of the current page, or to the lowest possible value when none is remembered, set the next-page indicator to 'Y', and place the cursor on the transaction ID field.

REQ-F-016: [Event-driven] When the operator presses PF7 and the current page number is greater than 1, the system shall build and display the previous page of transactions.

REQ-F-017: [Unwanted] If the operator presses PF7 while the page number is 1 or less, then the system shall not page, set the message 'You are already at the top of the page...', and redisplay the screen without a full refresh, keeping the current list visible.

REQ-F-018: [Event-driven] When the operator presses PF8, the system shall set the browse key to the last transaction ID of the current page, or to the highest possible value when none is remembered, and place the cursor on the transaction ID field.

REQ-F-019: [Event-driven] When the operator presses PF8 and the next-page indicator is 'Y', the system shall build and display the next page of transactions.

REQ-F-020: [Unwanted] If the operator presses PF8 while the next-page indicator is not 'Y', then the system shall not page, set the message 'You are already at the bottom of the page...', and redisplay the screen without a full refresh.

REQ-F-021: [Event-driven] When a forward page of transactions is requested, the system shall start browsing the transaction data store (TRANSACT) at the requested transaction ID key and continue building the page only if starting the browse raised no error (error indicator not 'Y').

REQ-F-022: [Event-driven] When a forward browse has started without error and the key pressed is not Enter, PF7 or PF3, the system shall read and discard one record before filling the page so that the previous page's last transaction is not shown again; with Enter, the page shall start at the keyed record itself.

REQ-F-023: [State-driven] While fewer than ten rows are filled, the end of the transactions has not been reached (end-of-list indicator not 'Y'), and no error has been recorded (error indicator not 'Y'), the system shall read the next transaction from the transaction data store, starting at row 1, place it in the next display row, and advance the row number by one per transaction placed.

REQ-F-024: [Event-driven] When the row filling for a forward page has finished with more records remaining and no error recorded, the system shall add one to the page number and read one transaction ahead to check for a further page.

REQ-F-025: [Event-driven] When the row filling for a forward page has finished because the end was reached or an error occurred, the system shall add one to the page number only when at least one row was filled, and otherwise leave the page number unchanged.

REQ-F-026: [State-driven] While the row position is above 0, the start of the transactions has not been reached, and no error has been detected, the system shall read the previous transaction from the transaction data store, place it in the current row, and move up one row, starting from row 10, so the page shows up to ten preceding transactions in ascending key order from top to bottom.

REQ-F-027: [Event-driven] When backward paging has filled the ten rows with transactions still remaining and no error, the system shall read one more previous transaction to check whether earlier pages exist.

REQ-F-028: [Event-driven] When backward paging has performed the extra previous-transaction read and the next-page indicator is 'Y', the system shall reduce the page number by 1 if that read succeeded without error and the page number is above 1, and otherwise set the page number to 1.

REQ-F-029: [Unwanted] If backward paging did not completely fill the ten rows, or an error occurred, then the system shall leave the page number unchanged.


### Open Questions

OQ-004: The message and screen behaviour shown to the operator when starting the forward browse raises an error is not defined by the available rules. — Owner: business analyst


---


## 5. Transaction Row Formatting
As an operator, I want each listed transaction shown with its ID, date, description and amount so that I can identify transactions at a glance.

### Requirements

REQ-F-030: [Event-driven] When a transaction record is retrieved for display on the list page, the system shall convert the transaction amount to a signed display amount edited as +99999999.99.

REQ-F-031: [Event-driven] When a transaction record is retrieved for display on the list page, the system shall derive the list date in MM/DD/YY form from the origination timestamp month, day and the last two digits of the four-digit timestamp year.

REQ-F-032: [Event-driven] When the row position is 1, the system shall fill row 1 with the transaction ID, formatted date, transaction description and display amount, and record the transaction ID as the page's first transaction ID for use as the starting point for backward paging.

REQ-F-033: [Event-driven] When the row position is 10, the system shall fill row 10 with the transaction ID, formatted date, transaction description and display amount, and record the transaction ID as the page's last transaction ID for use as the starting point for forward paging.


---


## 6. Transaction Detail View
As an operator, I want to look up a single card transaction by its identifier and see its full details so that I can review a transaction selected on a prior screen or one I enter myself.

### Requirements

REQ-F-034: [Complex] While caller data is present and the view is being entered for the first time (not a re-entry), when the view is invoked, the system shall start with no error flagged and a blank message, and clear the screen.

REQ-F-035: [Complex] While caller data is present and the view is being entered for the first time (not a re-entry), when a transaction was preselected on a prior screen (the preselected transaction identifier is not spaces or low-values), the system shall load the preselected transaction ID into the transaction ID entry field, look up and show that transaction, and then display the view screen.

REQ-F-036: [Complex] While the view is being re-entered, when the operator presses Enter, the system shall capture the operator's screen input and look up and display the entered transaction.

REQ-F-037: [Complex] While the view is being re-entered, when the operator presses PF4, the system shall capture the operator's screen input and clear the current screen.

REQ-F-038: [Unwanted] If the operator presses a key other than Enter, PF3, PF4 or PF5 on re-entry, then the system shall redisplay the screen with the message 'Invalid key pressed. Please see below...'.

REQ-F-039: [Unwanted] If the transaction ID entry is spaces or low-values when a lookup is requested, then the system shall flag an error, redisplay the screen with the message 'Tran ID can NOT be empty...', and skip the lookup.

REQ-F-040: [Event-driven] When a non-blank transaction ID is submitted for lookup with no error flagged, the system shall clear the displayed transaction detail fields and read the transaction from the transaction data store (TRANSACT) using the entered ID as the key.

REQ-F-041: [Unwanted] If no transaction exists in the transaction data store for the entered ID, then the system shall flag an error and redisplay the screen with the message 'Transaction ID NOT found...'.

REQ-F-042: [Unwanted] If the read of the transaction data store fails for any reason other than not-found, then the system shall flag an error and redisplay the screen with the message 'Unable to lookup Transaction...'.

REQ-F-043: [Event-driven] When the transaction is retrieved with no error flagged, the system shall display on the screen the transaction ID; card number; type code; category code; source; description; origination timestamp; processing timestamp; merchant ID; merchant name; merchant city; merchant ZIP; and amount.

REQ-F-044: [Event-driven] When the retrieved transaction's amount is displayed, the system shall show it as a signed edited figure in the format +99999999.99.


### Open Questions

OQ-005: The behavior when the view is invoked with no caller data present is not described by the available rules; what should the view do in that case? — Owner: business analyst

OQ-006: PF3 and PF5 are recognised on re-entry but their resulting behavior is not described by the available rules; what outcome should each key produce? — Owner: business analyst

OQ-007: The behavior on first entry when no transaction was preselected on a prior screen is not described beyond clearing the screen; should the view simply display an empty screen awaiting entry? — Owner: business analyst


---


## 7. Add-Transaction Screen Entry and Key Actions
As a transaction entry operator, I want the add-transaction screen to start correctly and respond to my key actions so that I can enter, clear or prefill a new card transaction.

### Requirements

REQ-F-045: [Ubiquitous] Each time the add-transaction function starts, the system shall set the error indicator off and clear the message.

REQ-F-046: [Event-driven] When the add-transaction function is entered for the first time with caller data present and the selected transaction or card value passed by the caller is not blank, the system shall reset the screen, prefill the card number from that selected value and start add-transaction processing at once.

REQ-F-047: [Event-driven] When the add-transaction function is entered for the first time with caller data present and the selected transaction or card value passed by the caller is blank, the system shall reset the screen and display the empty add-transaction screen.

REQ-F-048: [Complex] While the add-transaction screen is being re-entered, when the operator presses Enter, the system shall receive the operator's screen input and perform add-transaction processing consisting of key validation, data validation and the confirmation check.

REQ-F-049: [Complex] While the add-transaction screen is being re-entered, when the operator presses PF4, the system shall reset all entry fields and redisplay the empty add-transaction screen.

REQ-F-050: [Event-driven] When the operator presses PF5 on the add-transaction screen, the system shall validate the account or card number and then read the most recent transaction from the transaction data store (TRANSACT) by browsing backwards from the highest transaction ID.

REQ-F-051: [Event-driven] When the PF5 copy action completes with no error flagged, the system shall copy the most recent transaction's type, category, source, edited amount, description, origination and processing timestamps, merchant ID, merchant name, merchant city and merchant zip into the entry fields and run add-transaction processing on the copied data.


### Open Questions

OQ-008: The PF3 (return to previous screen) action is recognised on re-entry and the case with no caller data is not described by any rule; what behavior is required for each? — Owner: business analyst


---


## 8. Account and Card Key Validation
As a transaction entry operator, I want the account or card I enter to be checked and the matching account or card filled in so that the transaction is recorded against a known card.

### Requirements

REQ-F-052: [Unwanted] If both the account ID and the card number are blank, then the system shall reject the entry with the message 'Account or Card Number must be entered...'.

REQ-F-053: [Unwanted] If the account ID is not blank and is not numeric, then the system shall reject the entry with the message 'Account ID must be Numeric...'.

REQ-F-054: [Event-driven] When the account ID is not blank and is numeric, the system shall normalise the account ID, read the account cross-reference index (CXACAIX) by that account ID, and place the card number found into the card number field.

REQ-F-055: [Unwanted] If the account ID is not found in the account cross-reference index, then the system shall reject the entry with the message 'Account ID NOT found...'.

REQ-F-056: [Unwanted] If the read of the account cross-reference index fails for any reason other than not found, then the system shall reject the entry with the message 'Unable to lookup Acct in XREF AIX file...'.

REQ-F-057: [Unwanted] If the account ID is blank and the card number is not blank and is not numeric, then the system shall reject the entry with the message 'Card Number must be Numeric...'.

REQ-F-058: [Event-driven] When the account ID is blank and the card number is not blank and is numeric, the system shall normalise the card number, read the card cross-reference data store (CCXREF) by that card number, and place the account ID found into the account ID field.

REQ-F-059: [Unwanted] If the card number is not found in the card cross-reference data store, then the system shall reject the entry with the message 'Card Number NOT found...'.

REQ-F-060: [Unwanted] If the read of the card cross-reference data store fails for any reason other than not found, then the system shall reject the entry with the message 'Unable to lookup Card # in XREF file...'.


---


## 9. Mandatory Transaction Field Checks
As a transaction entry operator, I want every required transaction field checked for presence in a fixed order so that incomplete transactions are not added.

### Requirements

REQ-F-061: [Unwanted] If, after the account or card key has been validated, the transaction type code is blank or unset, then the system shall reject the entry, set the message 'Type CD can NOT be empty...', redisplay the add-transaction screen and end processing.

REQ-F-062: [Unwanted] If the type code is supplied but the transaction category code is blank or unset, then the system shall reject the entry, set the message 'Category CD can NOT be empty...', redisplay the screen and end processing.

REQ-F-063: [Unwanted] If the type and category codes are supplied but the transaction source is blank or unset, then the system shall reject the entry, set the message 'Source can NOT be empty...', redisplay the screen and end processing.

REQ-F-064: [Unwanted] If the type code, category code and source are supplied but the transaction description is blank or unset, then the system shall reject the entry, set the message 'Description can NOT be empty...', redisplay the screen and end processing.

REQ-F-065: [Unwanted] If the type code, category code, source and description are supplied but the transaction amount is blank or unset, then the system shall reject the entry, set the message 'Amount can NOT be empty...', redisplay the screen and end processing.

REQ-F-066: [Unwanted] If all fields up to the amount are supplied but the origination date is blank or unset, then the system shall reject the entry, set the message 'Orig Date can NOT be empty...', redisplay the screen and end processing.

REQ-F-067: [Unwanted] If all fields up to the origination date are supplied but the processing date is blank or unset, then the system shall reject the entry, set the message 'Proc Date can NOT be empty...', redisplay the screen and end processing.

REQ-F-068: [Unwanted] If all fields up to the processing date are supplied but the merchant ID is blank or unset, then the system shall reject the entry, set the message 'Merchant ID can NOT be empty...', redisplay the screen and end processing.

REQ-F-069: [Unwanted] If all fields up to the merchant ID are supplied but the merchant name is blank or unset, then the system shall reject the entry, set the message 'Merchant Name can NOT be empty...', redisplay the screen and end processing.

REQ-F-070: [Unwanted] If all fields up to the merchant name are supplied but the merchant city is blank or unset, then the system shall reject the entry, set the message 'Merchant City can NOT be empty...', redisplay the screen and end processing.

REQ-F-071: [Unwanted] If all fields up to the merchant city are supplied but the merchant zip code is blank or unset, then the system shall reject the entry, set the message 'Merchant Zip can NOT be empty...', redisplay the screen and end processing.

REQ-F-072: [Event-driven] When all eleven required fields (type code; category code; source; description; amount; origination date; processing date; merchant ID; merchant name; merchant city; merchant zip) have a value, the system shall set no message, not reject the entry at this step, and continue with the numeric and format checks.


---


## 10. Transaction Field Numeric and Format Checks
As a transaction entry operator, I want entered values checked for correct numeric content, amount layout and real dates so that only well-formed transactions are added.

### Requirements

REQ-F-073: [Unwanted] If the transaction type code is not numeric, then the system shall reject the entry with the message 'Type CD must be Numeric...'.

REQ-F-074: [Unwanted] If the transaction category code is not numeric, then the system shall reject the entry with the message 'Category CD must be Numeric...'.

REQ-F-075: [Unwanted] If the amount's position 1 is not '-' or '+', positions 2-9 are not numeric, position 10 is not '.', or positions 11-12 are not numeric, then the system shall reject the entry with the message 'Amount should be in format -99999999.99'.

REQ-F-076: [Event-driven] When the amount format is valid, the system shall convert the entered amount to a signed numeric value and write it back into the amount field in signed edited form +99999999.99.

REQ-F-077: [Unwanted] If the origination date does not have positions 1-4 numeric, position 5 '-', positions 6-7 numeric, position 8 '-' and positions 9-10 numeric, then the system shall reject the entry with the message 'Orig Date should be in format YYYY-MM-DD'.

REQ-F-078: [Unwanted] If the processing date does not have positions 1-4 numeric, position 5 '-', positions 6-7 numeric, position 8 '-' and positions 9-10 numeric, then the system shall reject the entry with the message 'Proc Date should be in format YYYY-MM-DD'.

REQ-F-079: [Unwanted] If the date validation service, given the origination date with format 'YYYY-MM-DD', returns a severity other than '0000' and a message number other than '2513', then the system shall reject the entry with the message 'Orig Date - Not a valid date...'.

REQ-F-080: [Unwanted] If the date validation service, given the processing date with format 'YYYY-MM-DD', returns a severity other than '0000' and a message number other than '2513', then the system shall reject the entry with the message 'Proc Date - Not a valid date...'.

REQ-F-081: [Unwanted] If the merchant ID is not numeric, then the system shall reject the entry with the message 'Merchant ID must be Numeric...'.


### Open Questions

OQ-009: A non-'0000' severity with message number '2513' is tolerated for both origination and processing dates; what condition does '2513' represent and should it continue to be accepted? — Owner: business analyst


---


## 11. Calendar Date Validation Service
As a transaction entry operator, I want dates checked against a format mask and given a readable verdict so that invalid dates are explained.

### Requirements

REQ-F-082: [Ubiquitous] On each call, the date validation service shall reset the validation message, blank the tested-date portion, perform the date validation, and return the completed validation message (severity; message number; verdict text; tested date; mask used) to the caller's result area.

REQ-F-083: [Ubiquitous] The date validation service shall prepare the date to test and the format mask from the caller's date and mask, copy both into the message as the tested date and mask used, set the Lillian day number to 0, and submit the date, mask, Lillian output and feedback area to the external date conversion service.

REQ-F-084: [Event-driven] When the external date conversion service returns, the date validation service shall overwrite the tested date in the message with the prepared date and copy the returned feedback severity and message number into the message's severity and message number.

REQ-F-085: [Event-driven] When the conversion feedback token is all zeros (X'0000000000000000'), the date validation service shall set the 15-character verdict text to 'Date is valid'.

REQ-F-086: [Unwanted] If the conversion feedback token is X'000309CB59C3C5C5', then the date validation service shall set the verdict text to 'Insufficient'.

REQ-F-087: [Unwanted] If the conversion feedback token is X'000309CC59C3C5C5', then the date validation service shall set the verdict text to 'Datevalue error'.

REQ-F-088: [Unwanted] If the conversion feedback token is X'000309CD59C3C5C5', then the date validation service shall set the verdict text to 'Invalid Era    '.

REQ-F-089: [Unwanted] If the conversion feedback token is X'000309D159C3C5C5', then the date validation service shall set the verdict text to 'Unsupp. Range  '.

REQ-F-090: [Unwanted] If the conversion feedback token is X'000309D559C3C5C5', then the date validation service shall set the verdict text to 'Invalid month  '.

REQ-F-091: [Unwanted] If the conversion feedback token is X'000309D659C3C5C5', then the date validation service shall set the verdict text to 'Bad Pic String ' to indicate the supplied date format mask is not acceptable.

REQ-F-092: [Unwanted] If the conversion feedback token is X'000309D859C3C5C5', then the date validation service shall set the verdict text to 'Nonnumeric data'.

REQ-F-093: [Unwanted] If the conversion feedback token is X'000309D959C3C5C5', then the date validation service shall set the verdict text to 'YearInEra is 0 '.

REQ-F-094: [Unwanted] If the conversion feedback token matches neither the all-zero valid condition nor any of the eight recognised error conditions, then the date validation service shall set the verdict text to 'Date is invalid'.


---


## 12. Transaction Confirmation and Creation
As a transaction entry operator, I want to confirm a validated transaction and have it stored with a new transaction ID so that the transaction is recorded and I know its identifier.

### Requirements

REQ-F-095: [Event-driven] When the entry passes key and data validation and the confirmation field is 'Y' or 'y', the system shall add the new transaction.

REQ-F-096: [Event-driven] When the confirmation field is 'N', 'n', blank or low-values, the system shall not add the transaction and shall redisplay the screen with the message 'Confirm to add this transaction...'.

REQ-F-097: [Unwanted] If the confirmation field holds any value other than 'Y', 'y', 'N', 'n', blank or low-values, then the system shall reject the entry with the message 'Invalid value. Valid values are (Y/N)...'.

REQ-F-098: [Event-driven] When a validated transaction entry is confirmed, the system shall assign the new transaction ID as the highest existing transaction ID in the transaction data store plus 1, treating the last ID as zero when the transaction data store is empty.

REQ-F-099: [Event-driven] When the new transaction ID has been assigned, the system shall build a transaction record from the new ID and the entered type, category, source, description, numeric amount, card number, merchant ID, merchant name, merchant city and merchant zip, set the entered origination and processing dates as the origination and processing timestamps, and write the record to the transaction data store keyed by transaction ID.

REQ-F-100: [Event-driven] When the new transaction is stored successfully, the system shall clear all entry fields and display a green success message consisting of 'Transaction added successfully. ' followed by ' Your Tran ID is ', the new transaction ID and '.'.

REQ-F-101: [Unwanted] If storing the new transaction fails because the transaction ID already exists (duplicate key or duplicate record), then the system shall reject the addition with the message 'Tran ID already exist...'.


### Non-Functional Requirements

REQ-N-001: [Unwanted] If storing the new transaction fails because the new transaction ID, taken as the highest existing ID plus one, already exists in the transaction store (duplicate key or duplicate record), the system shall reject the addition and display the message 'Tran ID already exist...' on the add-transaction screen, with the account ID indicated as the field in error.


### Open Questions

OQ-010: No rule states the type and length of the transaction ID field in the transaction data store; what format constraints apply to the generated transaction ID? — Owner: data architect

OQ-011: No rule describes the outcome when the transaction write fails for a reason other than a duplicate transaction ID; what message and behavior are required? — Owner: business analyst

OQ-012: The entered origination and processing dates (YYYY-MM-DD) become the stored origination and processing timestamps; no rule states how the time portion is populated. — Owner: data architect


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
