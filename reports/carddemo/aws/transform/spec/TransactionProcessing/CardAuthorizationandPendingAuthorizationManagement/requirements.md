# Card Authorization and Pending Authorization Management — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Expired Pending Authorization Removal
As a card authorization operations team, I want expired pending authorizations removed in a batch run, with summary totals reduced accordingly, so that the pending authorization data holds only authorizations that have not reached the expiry threshold.

### Requirements

REQ-F-001: [Ubiquitous] The system shall run the expired authorization purge as a single batch run in batch message processing mode (BMP) under the program specification `PSBPAUTB`, with the run parameters `00,00001,00001,Y`, where the trailing `Y` enables an optional run behaviour.

REQ-F-002: [Event-driven] When the purge run starts and reads its run parameters, the system shall record the current date in year-plus-day-of-year form.

REQ-F-003: [Event-driven] When the purge run starts and the supplied expiry-days parameter is numeric, the system shall set the authorization expiry threshold to the supplied expiry days.

REQ-F-004: [Unwanted] If the supplied expiry-days parameter is not numeric, then the system shall set the authorization expiry threshold to 5 days.

REQ-F-005: [State-driven] While no error has occurred and pending authorization summaries remain in the authorization summary data store (PAUTSUM0), the system shall process each summary by examining every detail authorization under it in the authorization detail data store (PAUTDTL1), deleting those qualified for deletion, applying the summary-level deletion and checkpoint decisions, and then moving to the next summary.

REQ-F-006: [Event-driven] When a detail authorization is evaluated for expiry, the system shall derive the authorization date as 99999 minus the complemented date key and compute the age in days as the current date minus the authorization date.

REQ-F-007: [Event-driven] When a detail authorization's age in days is at least the expiry threshold, the system shall mark the detail as qualified for deletion.

REQ-F-008: [Event-driven] When a detail authorization's age in days is less than the expiry threshold, the system shall mark the detail as not qualified for deletion.

REQ-F-009: [Complex] While a detail authorization has expired, when its response code is `'00'`, the system shall subtract 1 from the summary's approved authorization count and subtract the detail's approved amount from the summary's approved authorization amount.

REQ-F-010: [Complex] While a detail authorization has expired, when its response code is not `'00'`, the system shall subtract 1 from the summary's declined authorization count and subtract the detail's transaction amount from the summary's declined authorization amount.

REQ-F-011: [Event-driven] When a detail authorization is qualified for deletion, the system shall delete the detail from the authorization detail data store.

REQ-F-012: [Unwanted] If the deletion of a qualified detail authorization from the authorization detail data store fails, then the system shall end the run abnormally.

REQ-F-013: [Event-driven] When all details of a summary have been processed and the summary's approved authorization count is 0 or less, the system shall delete the summary from the authorization summary data store.

REQ-F-014: [Unwanted] If the deletion of a summary from the authorization summary data store fails, then the system shall end the run abnormally.


### Open Questions

OQ-001: The optional run behaviour enabled by the trailing `Y` of the run parameters, and the use of the other run parameter values (`00`, `00001`, `00001`), are not defined by the rules; which behaviours do they control and must they be preserved? — Owner: card authorization business analyst

OQ-002: The summary deletion condition tests the approved authorization count twice for being zero or less; was a different second condition intended (for example, a declined authorization count), and should a summary with remaining declined authorizations be deleted? — Owner: card authorization business analyst

OQ-003: The authorization age is computed as the current date minus the authorization date, both in year-plus-day-of-year form; should the modernized system calculate the age in true calendar days, including across year boundaries? — Owner: card authorization business analyst

OQ-004: The rules state that summary-level checkpoint decisions are applied per summary but do not state the checkpoint frequency or the restart behaviour; what checkpoint and restart behaviour is required? — Owner: batch operations team

OQ-005: The rules state that the summary's approved and declined counts and amounts are reduced for expired details but do not state that the adjusted summary is written back to the authorization summary data store when the summary is not deleted; must the adjusted totals be persisted? — Owner: card authorization business analyst


---


## 2. Account Inquiry Request-Reply
As a requesting service, I want to submit an account inquiry and receive either the account's details or an invalid-parameters reply so that I can obtain current account information or learn why my request could not be satisfied.

### Requirements

REQ-F-015: [Ubiquitous] The system shall clear the reply message before building the reply to each account inquiry request.

REQ-F-016: [Event-driven] When an inquiry request arrives with the function code 'INQA' and a request key greater than zero, the system shall read the Acctdat file (ACCTDAT) by the account identifier given in the request key.

REQ-F-017: [Event-driven] When an 'INQA' inquiry with a request key greater than zero finds the account in the Acctdat file, the system shall send a reply containing the labelled account details: account ID; account status; balance; credit limit; cash limit; open date; expiry date; reissue date; cycle credit balance; cycle debit balance; group ID.

REQ-F-018: [Unwanted] If no account exists in the Acctdat file for the requested key on an 'INQA' inquiry with a request key greater than zero, then the system shall send a reply reading 'INVALID REQUEST PARAMETERS ' followed by 'ACCT ID : ' and the requested key.

REQ-F-019: [Unwanted] If the function code is not 'INQA' or the request key is not greater than zero, then the system shall not read the Acctdat file for that request.

REQ-F-020: [Unwanted] If the function code is not 'INQA' or the request key is not greater than zero, then the system shall send a reply reading 'INVALID REQUEST PARAMETERS ' followed by 'ACCT ID : ', the requested key, 'FUNCTION : ' and the requested function code.


### Open Questions

OQ-006: The rules state that the account-details reply is "labelled" but do not state the exact label text, ordering separators, or field formats for each value in the reply; the reply layout must be confirmed before reimplementation so that consuming services remain compatible. — Owner: integration team


---


## 3. System Date and Time Inquiry Reply
As a requesting application, I want a request message sent to the date inquiry request queue answered with the current system date and time on a known reply queue, matched to my request, so that I can obtain the system date and time and correlate the reply with my original request.

### Requirements

REQ-F-021: [Event-driven] When request processing is started by a message arriving on a request queue, the system shall use the triggering queue name as the input queue and set the reply queue to 'CARD.DEMO.REPLY.DATE'.

REQ-F-022: [Event-driven] When request processing starts, the system shall clear the input queue name, the queue manager name and the message area, initialize the error diagnostic record, and open the error queue before retrieving the trigger data that identifies the queue which started processing.

REQ-F-023: [Unwanted] If the trigger data cannot be retrieved, the system shall record a diagnostic with error location 'CICS RETRIEVE' and a return message built as 'RESP: ', the primary and secondary response codes, then 'END'. The system shall put this diagnostic on the error queue and end processing.

REQ-F-024: [Ubiquitous] The system shall read each request from the input queue, waiting up to 5000 milliseconds and accepting up to 1000 bytes, with the message and correlation identifiers cleared before the read, with data conversion and fail-if-quiescing.

REQ-F-025: [Event-driven] When a request message is successfully retrieved from the input queue, the system shall save the request's message identifier and correlation identifier for use in the reply, then build and send the date/time reply.

REQ-F-026: [Event-driven] When a date request has been retrieved, the system shall clear the reply text, obtain the current system time, format the date as month-day-year with '-' separators (MM-DD-YYYY), format the time with separators, and build the reply text as 'SYSTEM DATE : ', the date, 'SYSTEM TIME : ', then the time.

REQ-F-027: [Event-driven] When a date/time reply has been composed, the system shall put the reply text in a 1000-byte message on the reply queue 'CARD.DEMO.REPLY.DATE', carrying the saved request message identifier and correlation identifier, string format ('MQSTR   '), the queue manager's character set, default context and fail-if-quiescing.

REQ-F-028: [Event-driven] When the reply is successfully put on the reply queue, the system shall record the completion and reason codes.

REQ-F-029: [Unwanted] If putting the reply on the reply queue fails, the system shall record the completion and reason codes and the reply queue name with message 'MQPUT ERR' in a diagnostic. The system shall put this diagnostic on the error queue and end processing.


### Non-Functional Requirements

REQ-N-001: [Ubiquitous] The system shall perform the read of each request from the input queue and the put of its reply to the reply queue within a unit of work (under syncpoint), so that the request retrieval and the reply delivery are committed together.


### Open Questions

OQ-007: The time portion of the reply is stated only as "formatted with separators"; the exact time layout (e.g., separator character and precision) is not specified and must be confirmed. — Owner: business analyst

OQ-008: The rules state behavior when a request is successfully retrieved but do not state what happens when the read finds no message within the 5000-millisecond wait or when the read fails; this behavior must be confirmed. — Owner: integration team

OQ-009: The error queue is referenced but its name is not stated in the rule text; the target error queue name must be confirmed. — Owner: integration team

OQ-010: It is not stated whether processing continues to read further requests after a successful reply or ends after one request; the intended processing loop must be confirmed. — Owner: integration team


---


## 4. Card Authorization Decision and Recording
As a card authorization service, I want each incoming card authorization request evaluated against the cardholder's available credit, answered with an approve or decline reply, and recorded against the account's pending authorizations so that requesters receive a timely decision and the account's pending-authorization totals stay current.

### Requirements

REQ-F-030: [State-driven] While request messages remain available and the loop has not been ended, the system shall extract each request, process its authorization, and add one to the processed-message count.

REQ-F-031: [Event-driven] When the processed-message count exceeds the per-cycle request limit of 500, the system shall end the request loop.

REQ-F-032: [Event-driven] When a request has been processed and the processed-message count has not exceeded the per-cycle request limit of 500, the system shall read the next request message.

REQ-F-033: [Event-driven] When a request message has been received, the system shall split the comma-delimited request text, in order, into 18 fields: date; time; card number; authorization type; card expiry; message type; message source; processing code; amount text; merchant category; acquirer country; entry mode; merchant id; name; city; state; zip; transaction id.

REQ-F-034: [Event-driven] When the request has been split into its fields, the system shall convert the amount text to a numeric amount and store it as both the request transaction amount and the working transaction amount.

REQ-F-035: [Event-driven] When an authorization request has been extracted, the system shall set the decision to approve by default and presume the card and the account to be found.

REQ-F-036: [Event-driven] When an authorization request has been extracted, the system shall look up the card cross-reference, and only when the card is found shall it look up the account, the customer and the pending-authorization summary.

REQ-F-037: [Event-driven] When the lookups for a request are complete, the system shall make the authorization decision and send the reply.

REQ-F-038: [Event-driven] When the reply has been sent for a request whose card was found, the system shall update the pending-authorization summary and then insert the pending-authorization detail record; for a card not found, neither shall be written.

REQ-F-039: [Event-driven] When the request card number is looked up in the Ccxref file (CCXREF) and the card is found, the system shall mark the card as found.

REQ-F-040: [Unwanted] If the request card number is not found in the Ccxref file, then the system shall mark the card as not found and the account as not found, log a warning at location 'A001' with text 'CARD NOT FOUND IN XREF' keyed by the card number, and continue processing the request.

REQ-F-041: [Unwanted] If reading the Ccxref file fails for any reason other than not found, then the system shall log a critical error at location 'C001' with text 'FAILED TO READ XREF FILE' and end the program.

REQ-F-042: [Event-driven] When a found card's account is looked up in the Acctdat file (ACCTDAT) using the cross-reference account id and the account is found, the system shall mark the account as found.

REQ-F-043: [Unwanted] If the cross-reference account id is not found in the Acctdat file, then the system shall mark the account as not found and log a warning at location 'A002' with text 'ACCT NOT FOUND IN XREF' keyed by the account id.

REQ-F-044: [Unwanted] If reading the Acctdat file fails for any reason other than not found, then the system shall log a critical error at location 'C002' with text 'FAILED TO READ ACCT FILE' and end the program.

REQ-F-045: [Event-driven] When a found card's customer is looked up in the Custdat file (CUSTDAT) using the cross-reference customer id and the customer is found, the system shall mark the customer as found.

REQ-F-046: [Unwanted] If the cross-reference customer id is not found in the Custdat file, then the system shall mark the customer as not found and log a warning at location 'A003' with text 'CUST NOT FOUND IN XREF'.

REQ-F-047: [Unwanted] If reading the Custdat file fails for any reason other than not found, then the system shall log a critical error at location 'C003' with text 'FAILED TO READ CUST FILE' and end the program.

REQ-F-048: [Event-driven] When a found card's pending-authorization summary is requested, the system shall read the Authorization summary data store (PAUTSUM0) by account id, marking the summary found on an OK status (blank status or 'FW') and not found on status 'GE'.

REQ-F-049: [Unwanted] If the Authorization summary data store read returns any status other than an OK status (blank status or 'FW') or 'GE', then the system shall log a critical error at location 'I002' with text 'IMS GET SUMMARY FAILED' and end the program.

REQ-F-050: [Event-driven] When an authorization decision is required, the system shall build the reply echoing the request card number and transaction id and using the request time as the authorization id code.

REQ-F-051: [State-driven] While a pending-authorization summary exists for the account, the system shall compute the available amount as the summary credit limit minus the summary credit balance and decline the request with insufficient funds when the transaction amount is greater than the available amount.

REQ-F-052: [State-driven] While no pending-authorization summary exists and the account was found, the system shall compute the available amount as the account credit limit minus the account current balance and decline the request with insufficient funds when the transaction amount is greater than the available amount.

REQ-F-053: [Unwanted] If no pending-authorization summary exists and the account was not found, then the system shall decline the request without the insufficient-funds reason.

REQ-F-054: [Event-driven] When the decision is decline, the system shall mark the response declined, set the response code to '05', and set the approved amount to 0.

REQ-F-055: [Event-driven] When the decision remains approve, the system shall mark the response approved, set the response code to '00', and set the approved amount equal to the transaction amount.

REQ-F-056: [Ubiquitous] The system shall default the response reason code to '0000' and keep '0000' for approved responses.

REQ-F-057: [Event-driven] When the response is declined, the system shall set the reason code from the first matching condition in this order: '3100' when the card is not in the cross-reference, the account is not found, or the customer is not found; '4100' for insufficient funds; '4200' for card not active; '4300' for account closed; '5100' for card fraud; '5200' for merchant fraud; '9000' otherwise.

REQ-F-058: [Event-driven] When the response code and reason code have been set, the system shall format the approved amount for display and build the reply text as a comma-delimited string of card number, transaction id, authorization id code, response code, reason code and approved amount, each followed by a comma.

REQ-F-059: [Event-driven] When the reply text has been built, the system shall send it to the request's reply queue as a reply message type, correlated with the saved request correlation id, non-persistent, with an expiry of 50, in string format.

REQ-F-060: [Unwanted] If sending the reply fails, then the system shall log a critical error at location 'M004' with text 'FAILED TO PUT ON REPLY MQ' keyed by the card number and end the program.

REQ-F-061: [Event-driven] When a found card's authorization outcome is recorded and no pending-authorization summary exists, the system shall start a new summary with zero numeric values and the cross-reference account id and customer id.

REQ-F-062: [Event-driven] When a found card's authorization outcome is recorded, the system shall refresh the summary credit limit and cash limit from the account.

REQ-F-063: [Event-driven] When a found card's response is approved, the system shall increment the summary approved count by one, add the approved amount to both the approved total and the credit balance, and set the cash balance to 0.

REQ-F-064: [Event-driven] When a found card's response is not approved, the system shall increment the summary declined count by one and add the detail transaction amount to the declined total.

REQ-F-065: [Event-driven] When the summary totals have been updated, the system shall replace the existing summary in the Authorization summary data store if the summary already existed, and otherwise insert it as a new summary.

REQ-F-066: [Unwanted] If saving the summary returns a non-OK status, then the system shall log a critical error at location 'I003' with text 'IMS UPDATE SUMRY FAILED' keyed by the card number and end the program.

REQ-F-067: [Event-driven] When an authorization detail is about to be recorded, the system shall compute the detail key date as 99999 minus the current date expressed as year plus day-of-year.

REQ-F-068: [Event-driven] When an authorization detail is about to be recorded, the system shall compute the detail key time as 999999999 minus (current time HHMMSS multiplied by 1000 plus milliseconds), so that newer authorizations sort first.

REQ-F-069: [Event-driven] When a found card's authorization has been decided, the system shall populate the detail record from the request (original date and time; card number; authorization type; expiry; message type; message source; processing code; transaction amount; merchant category; acquirer country; entry mode; merchant id; name; city; state; zip; transaction id) and from the reply (authorization id code; response code; reason; approved amount).

REQ-F-070: [Event-driven] When the detail record is populated, the system shall set the match status to 'P' for an approved response and to 'D' otherwise.

REQ-F-071: [Event-driven] When the detail record is populated, the system shall blank the fraud indicator and the fraud report date.

REQ-F-072: [Event-driven] When the detail record has been populated, the system shall insert it into the Authorization detail data store (PAUTDTL1) under the account's summary keyed by the account id.

REQ-F-073: [Unwanted] If inserting the detail record returns a non-OK status, then the system shall log a critical error at location 'I004' with text 'IMS INSERT DETL FAILED' and end the program.


### Open Questions

OQ-011: The request loop ends only once the processed count exceeds 500, which implies up to 501 requests per cycle; should the modernized limit be exactly 500 or 501? — Owner: authorization product owner

OQ-012: The decline reasons '4200' (card not active), '4300' (account closed), '5100' (card fraud) and '5200' (merchant fraud) are checked, but no stated rule sets these conditions; are they intended to be evaluated, and from which data? — Owner: authorization product owner

OQ-013: A customer not found in the Custdat file logs a warning but does not itself change the default approve decision; reason '3100' applies only if the request is otherwise declined. Is approval intended when the customer record is missing? — Owner: authorization product owner

OQ-014: The reply is sent before the summary update and detail insert; if either persistence step then fails with a critical error, the requester has already received a decision with no recorded detail, and the summary may already be updated without a detail record. Is this acceptable or must decision, summary and detail be committed together? — Owner: architecture team

OQ-015: The reply expiry value of 50 has no stated unit; what time unit and duration should the modernized reply expiry use? — Owner: integration team

OQ-016: The summary lookup statuses '  ', 'FW' and 'GE' are stated as legacy result codes; confirm the business equivalents (found / found with warning / not found) for the modernized data store. — Owner: architecture team


---


## 5. Pending Authorization Summary View
As a card authorization operator, I want to view a card account's customer details, credit and cash limits, pending authorization totals, and a paged list of pending authorizations so that I can review authorization activity and select an authorization to view its details.

### Requirements

REQ-F-074: [Complex] While caller data is present, when the function is entered from another function and is not a re-entry, the system shall clear the screen and pre-fill the account number with the passed account number when it is numeric, making it the working account number. Otherwise it shall leave the account number blank and empty the working account number.

REQ-F-075: [Complex] While caller data is present, when the function is entered from another function and is not a re-entry, the system shall gather the account and authorization details and display the screen with a full screen refresh.

REQ-F-076: [Event-driven] When the operator submits the screen on re-entry with Enter, the system shall process the account number and row selection, then show the working account number in the account number field, or blank when it is empty, and display the screen.

REQ-F-077: [Event-driven] When the operator submits the screen on re-entry with PF7, the system shall page backward through the authorization list and then display the screen.

REQ-F-078: [Event-driven] When the operator submits the screen on re-entry with PF8, the system shall page forward through the authorization list and then display the screen.

REQ-F-079: [Event-driven] When the operator submits the screen on re-entry with PF3, the system shall recognize the key and route processing outside this capability.

REQ-F-080: [Unwanted] If the operator presses a key other than Enter, PF3, PF7 or PF8 on re-entry, then the system shall place input focus on the account number, set the message 'Invalid key pressed. Please see below...', and display the screen.

REQ-F-081: [Unwanted] If the operator presses Enter with the account number blank or empty, then the system shall empty the working account number, set the error indicator to 'Y', and set the message 'Please enter Acct Id...'.

REQ-F-082: [Unwanted] If the entered account number is present but not numeric, then the system shall empty the working account number, set the error indicator to 'Y', and set the message 'Acct Id must be Numeric ...'.

REQ-F-083: [Event-driven] When the operator presses Enter with a numeric account number, the system shall hold the entered account number as both the working account number and the carried account number.

REQ-F-084: [Event-driven] When the operator presses Enter with a numeric account number, the system shall check the five row selection fields in row order and, for the first one that is not blank, store the entered code as the selection code and the authorization key shown in that row as the selected authorization.

REQ-F-085: [Event-driven] When the operator presses Enter with a numeric account number and no row selection field has an entry, the system shall clear both the selection code and the selected authorization.

REQ-F-086: [Event-driven] When both a selection code and a selected authorization key are present and the selection code is 'S' or 's', the system shall transfer control to the destination function, passing the caller data (including the carried account number, selection code and selected authorization key) so the selected authorization can be viewed, and end processing of this view.

REQ-F-087: [Unwanted] If both a selection code and a selected authorization key are present and the selection code is anything other than 'S' or 's', then the system shall set the message 'Invalid selection. Valid value is S' without setting the error indicator.

REQ-F-088: [Event-driven] When account details are requested after Enter processing or on entry from a caller, the system shall place input focus on the account number field and, if a working account number is held, gather the customer, account and pending authorization summary details, clear the five list rows, and fill the first page of authorizations when a pending authorization summary was found.

REQ-F-089: [State-driven] While no working account number is held, the system shall not gather any account, customer or pending authorization details when account details are requested.

REQ-F-090: [Event-driven] When the operator presses PF7 and the current page number is greater than 1, the system shall reduce the page number by one, make the first authorization key saved for that page the positioning key, read the pending authorization summary again, set the screen to refresh without a full clear, place input focus on the account number field, clear the list rows, and refill the page starting from the saved key.

REQ-F-091: [Unwanted] If the operator presses PF7 when the current page number is 1 or less, then the system shall set the message 'You are already at the top of the page...' and set the screen to refresh without a full clear, keeping the current list.

REQ-F-092: [Event-driven] When the operator presses PF8 and the last authorization key shown is blank or empty, the system shall empty the positioning key.

REQ-F-093: [Event-driven] When the operator presses PF8 and a last authorization key shown is held, the system shall make that key the positioning key, read the pending authorization summary again, and reposition the list at that key.

REQ-F-094: [Event-driven] When the operator presses PF8, the system shall place input focus on the account number field and set the screen to refresh without a full clear, and, if a next page exists (next page indicator = 'Y'), clear the list rows and fill the next page.

REQ-F-095: [Unwanted] If the operator presses PF8 and no next page exists (next page indicator is not 'Y'), then the system shall set the message 'You are already at the bottom of the page...' and not refill the list.

REQ-F-096: [State-driven] While no error is flagged (error indicator = 'N'), the system shall retrieve authorizations starting at row 1 until five rows are filled, the list ends, or an error occurs, placing each retrieved authorization in the current row and advancing the row counter.

REQ-F-097: [Event-driven] When the first row of a page is filled after PF7, the system shall reposition the list at the saved key; for all other rows the system shall read the next authorization.

REQ-F-098: [Event-driven] When a page has been filled and more authorizations remain with no error having occurred, the system shall read one more authorization ahead.

REQ-F-099: [Event-driven] When the next authorization of the page is requested, the system shall read the next pending authorization detail for the current account from the authorization detail data store (DBPAUTP0/PAUTDTL1), and when the read returns status '  ' (success), mark more authorizations remaining.

REQ-F-100: [Event-driven] When the next authorization of the page is requested and reading the next pending authorization detail for the current account from the authorization detail data store returns status 'FW' (success), the system shall mark more authorizations remaining.

REQ-F-101: [Event-driven] When the next authorization of the page is requested and reading the next pending authorization detail for the current account from the authorization detail data store returns status 'GE' (no record found), the system shall mark end of list.

REQ-F-102: [Event-driven] When the next authorization of the page is requested and reading the next pending authorization detail for the current account from the authorization detail data store returns status 'GB' (store exhausted), the system shall mark end of list.

REQ-F-103: [Unwanted] If reading the next pending authorization detail returns any result other than success, not found or exhausted, then the system shall set the error indicator to 'Y', set the message ' System error while reading AUTH Details: Code:' followed by the status code, place input focus on the account number field, and display the screen.

REQ-F-104: [Event-driven] When paging requires positioning at a saved authorization key, the system shall read the pending authorization detail from the authorization detail data store whose authorization key equals the saved positioning key, and when the read returns status '  ' (success), mark more authorizations remaining.

REQ-F-105: [Event-driven] When paging requires positioning at a saved authorization key and reading the pending authorization detail whose authorization key equals the saved positioning key returns status 'FW' (success), the system shall mark more authorizations remaining.

REQ-F-106: [Event-driven] When paging requires positioning at a saved authorization key and reading the pending authorization detail whose authorization key equals the saved positioning key returns status 'GE' (record not found), the system shall end the list.

REQ-F-107: [Event-driven] When paging requires positioning at a saved authorization key and reading the pending authorization detail whose authorization key equals the saved positioning key returns status 'GB' (end of store), the system shall end the list.

REQ-F-108: [Unwanted] If repositioning at the saved authorization key returns any result other than success, not found or end of store, then the system shall set the error indicator to 'Y', set the message ' System error while repos. AUTH Details: Code:' plus the status code, place input focus on the account number field, and display the screen.

REQ-F-109: [Event-driven] When an authorization is retrieved for display, the system shall format the approved amount as a signed edited amount, render the original time (hours-minutes-seconds) as HH:MM:SS, and rearrange the original date (year-month-day) to MM/DD/YY.

REQ-F-110: [Event-driven] When an authorization is retrieved for display, the system shall set the approval status to 'A' (approved) when the response code is '00' and to 'D' (declined) for any other response code.

REQ-F-111: [Event-driven] When account details are gathered for the account number the operator enters or the one passed in, the system shall use that account number to drive lookups of the card cross-reference, account and customer stores, and shall read the customer master (CUSTDAT) using the customer id from the cross-reference.

REQ-F-112: [Event-driven] When the customer and account are found, the system shall display the customer id; the name built from first name, a space, middle initial, a space and last name; address line 1 as street line 1 and street line 2 separated by a comma; and address line 2 as street line 3, the state code and the first five characters of the ZIP code separated by commas.

REQ-F-113: [Event-driven] When the customer and account are found, the system shall display the primary phone, the credit limit as an edited amount, and the cash credit limit as an edited amount.

REQ-F-114: [Event-driven] When the pending authorization summary is found, the system shall display the approved count, declined count, credit balance, cash balance, approved amount and declined amount, each formatted for display.

REQ-F-115: [Event-driven] When the pending authorization summary is not found, the system shall display the approved count, declined count, credit balance, cash balance, approved amount and declined amount as zero.

REQ-F-116: [Unwanted] If the entered account has no entry in the account cross-reference index, then the system shall set the message 'Account:' + account number + ' not found in XREF file. Resp:' + response + ' Reas:' + reason, place input focus on the account number field, and display the screen, without setting the error indicator.

REQ-F-117: [Unwanted] If the cross-referenced account is not found in the Acctdat file, then the system shall set the message 'Account:' + account number + ' not found in ACCT file. Resp:' + response + ' Reas:' + reason, place input focus on the account number field, and display the screen.

REQ-F-118: [Unwanted] If the cross-referenced customer is not found in the Custdat file, then the system shall set the message 'Customer:' + customer id + ' not found in CUST file. Resp:' + response + ' Reas:' + reason, place input focus on the account number field, and display the screen.

REQ-F-119: [Event-driven] When the pending authorization summary for the account is requested, the system shall read the authorization summary data store (DBPAUTP0/PAUTSUM0) for the record whose account equals the carried account number, marking the summary found ('Y') when the read succeeds with status '  ' or 'FW' and not found ('N') when the record is absent with status 'GE'.

REQ-F-120: [Unwanted] If reading the pending authorization summary returns any result other than success or not found, then the system shall set the error indicator to 'Y', set the message ' System error while reading AUTH Summary: Code:' plus the status code, place input focus on the account number field, and display the screen.


### Open Questions

OQ-017: PF3 is recognized and routed outside this capability; the destination and any data passed on PF3 are not stated. — Owner: business analyst

OQ-018: The setup of the destination function for an 'S'/'s' row selection is not described; which function receives control and what it displays must be confirmed. — Owner: business analyst

OQ-019: The cross-reference not-found branch explicitly does not set the error indicator, and the account and customer not-found branches do not state whether it is set; should subsequent page filling be suppressed after these lookup failures? — Owner: business analyst

OQ-020: The read-ahead after a full page is described, but how its result determines the next page indicator is not stated. — Owner: technical lead

OQ-021: An authorization database scheduling check precedes the summary read; its failure behavior is not described. — Owner: technical lead


---


## 6. Pending Authorization Selection, Retrieval and Navigation
As a card operations operator, I want to reload, page through and act on a selected pending authorization for an account so that I always work with the current authorization details.

### Requirements

REQ-F-121: [Complex] While the operator is re-entering the authorization view, when the operator presses Enter, the system shall reload the selected authorization details and redisplay the view screen.

REQ-F-122: [Complex] While the operator is re-entering the authorization view, when the operator presses PF5, the system shall toggle the fraud mark on the selected authorization and redisplay the view screen with the result.

REQ-F-123: [Complex] While the operator is re-entering the authorization view, when the operator presses PF8, the system shall advance to the next pending authorization of the account and redisplay the view screen.

REQ-F-124: [Complex] While the operator is re-entering the authorization view, when the operator presses a key other than Enter, PF3, PF5 or PF8, the system shall reload the selected authorization and redisplay the view screen with the message 'Invalid key pressed. Please see below...'.

REQ-F-125: [Event-driven] When the selected authorization is to be loaded, the system shall clear the screen output and, if the account number is numeric and the selected authorization key is neither spaces nor low-values, read the selected authorization using the account number and the selected authorization key.

REQ-F-126: [Unwanted] If the account number is not numeric or the selected authorization key is spaces or low-values, then the system shall set the error indicator so that no authorization details are displayed, and shall still proceed to the detail population step.

REQ-F-127: [Event-driven] When a pending authorization must be retrieved (to view it, toggle its fraud mark, or page to the next one), the system shall read the account's pending authorization summary from the authorization summary data store (PAUTSUM0) keyed by the account number, stage the selected authorization key as the detail key, and, when the read status is OK (a blank status or 'FW'), mark authorizations as still available.

REQ-F-128: [Unwanted] If the summary read returns segment-not-found ('GE') or end-of-database ('GB'), then the system shall mark authorizations as exhausted for the account and skip the authorization detail read.

REQ-F-129: [Complex] While authorizations are still available for the account, when the detail read returns status OK (a blank status or 'FW'), the system shall retrieve the pending authorization detail from the authorization detail data store (PAUTDTL1) under the account's summary where the authorization key equals the selected authorization key, and keep authorizations marked as available.

REQ-F-130: [Unwanted] If the detail read returns segment-not-found ('GE') or end-of-database ('GB'), then the system shall mark authorizations as exhausted because the selected authorization detail does not exist.

REQ-F-131: [Event-driven] When the operator requests the next authorization, the system shall re-read the current authorization using the account number and the selected authorization key, read the following authorization detail, and prepare the new authorization's details for display.

REQ-F-132: [Unwanted] If no further authorization exists when the operator requests the next authorization, then the system shall redisplay the screen without erasing it and show the message 'Already at the last Authorization...'.


### Open Questions

OQ-022: The handling of PF3 on re-entry of the authorization view is not described by the available rules; its intended behavior must be confirmed. — Owner: business analyst

OQ-023: No rule describes the outcome when the summary read or detail read returns a status other than OK ('  ', 'FW'), segment-not-found ('GE') or end-of-database ('GB'); the expected error handling must be confirmed. — Owner: business analyst


---


## 7. Pending Authorization Detail Display
As a card operations operator, I want the selected authorization's details formatted for review so that I can assess the authorization's approval status, decline reason and fraud status.

### Requirements

REQ-F-133: [State-driven] While no error has occurred while loading the authorization, the system shall show the card number as is, the original authorization date as MM/DD/YY (taking its first two characters as the year, the next two as the month and the last two as the day), the original authorization time as HH:MM:SS, and the approved amount in signed currency format.

REQ-F-134: [Event-driven] When the authorization response code is '00', the system shall show the response as approved ('A') in green.

REQ-F-135: [Event-driven] When the authorization response code is any value other than '00', the system shall show the response as declined ('D') in red.

REQ-F-136: [Event-driven] When the response reason is found in the decline reason table ('0000' APPROVED; '3100' INVALID CARD; '4100' INSUFFICNT FUND; '4200' CARD NOT ACTIVE; '4300' ACCOUNT CLOSED; '4400' EXCED DAILY LMT; '5100' CARD FRAUD; '5200' MERCHANT FRAUD; '5300' LOST CARD; '9000' UNKNOWN), the system shall show the reason as the code, a '-', and the description.

REQ-F-137: [Unwanted] If the response reason is not one of '0000', '3100', '4100', '4200', '4300', '4400', '5100', '5200', '5300' or '9000', then the system shall show the reason as '9999-ERROR'.

REQ-F-138: [Event-driven] When the authorization fraud indicator is 'F' (fraud confirmed) or 'R' (fraud removed), the system shall show the indicator, a '-', and the fraud report date.

REQ-F-139: [Event-driven] When the authorization fraud indicator is neither 'F' nor 'R', the system shall show only '-' for the fraud status.


---


## 8. Pending Authorization Fraud Designation and Recording
As a card operations operator, I want to mark a pending authorization as fraud or remove its fraud mark so that the fraud case is recorded with its report date and the authorization reflects its current fraud status.

### Requirements

REQ-F-140: [Event-driven] When a fraud toggle is requested and the selected authorization's fraud indicator is 'F', the system shall change the fraud indicator to fraud removed ('R') and set the fraud action to remove fraud ('R').

REQ-F-141: [Event-driven] When a fraud toggle is requested and the selected authorization's fraud indicator is any value other than 'F', the system shall change the fraud indicator to fraud confirmed ('F') and set the fraud action to report fraud ('F').

REQ-F-142: [Event-driven] When the fraud toggle decision has been made, the system shall submit a fraud recording request containing the full updated authorization detail, the account number and the customer number.

REQ-F-143: [Unwanted] If the fraud recording request completes but does not report success ('S'), then the system shall display the returned action message as the screen message.

REQ-F-144: [Event-driven] When the fraud recording request has been processed, the system shall prepare the authorization details for display.

REQ-F-145: [Ubiquitous] The system shall set the fraud report date for each fraud recording request to the current date formatted as month-day-year with date separators and return it with the recording outcome.

REQ-F-146: [Ubiquitous] The system shall derive the authorization timestamp for the fraud record from the original authorization date (read as YYMMDD) and a time of day computed as 999999999 minus the complemented authorization time key, split into hour, minute, second and a three-digit millisecond part. The timestamp shall be formatted as year-month-day, a space, hour.minute.second, the milliseconds, then a fixed '000' suffix.

REQ-F-147: [Event-driven] When a flagged authorization is submitted for fraud recording, the system shall add a fraud row to the authorization fraud data store (CARDDEMO.AUTHFRDS) containing the card number, card type, expiry date, message type and source, authorization ID, response code and reason, processing code, transaction and approved amounts, merchant category, acquirer country, entry mode, merchant ID, merchant name and its length, merchant city, state and ZIP, transaction ID, match status, authorization timestamp, fraud action indicator, account identifier, customer identifier and the current date as the fraud report date. When the add succeeds, the system shall return status success ('S') with the message 'ADD SUCCESS'.

REQ-F-148: [Unwanted] If the fraud row cannot be added because one already exists for the same card number and authorization timestamp, then the system shall update the existing fraud row instead of adding a new one.

REQ-F-149: [Event-driven] When an existing fraud row is updated, the system shall set the fraud flag to the submitted fraud action indicator and the fraud report date to the current date on the row in the authorization fraud data store matching the card number and authorization timestamp. When the update succeeds, the system shall return status success ('S') with the message 'UPDT SUCCESS'.

REQ-F-150: [Event-driven] When the fraud recording request reports a successful update, the system shall replace the authorization detail with the record returned from fraud recording and, when the latest database status is OK, show 'AUTH FRAUD REMOVED...' if the authorization is now fraud removed ('R') or 'AUTH MARKED FRAUD...' otherwise.

REQ-F-151: [Unwanted] If the database status is not OK after a successful fraud recording update, then the system shall set the error indicator, set the message ' System error while FRAUD Tagging, ROLLBACK||' followed by the status, and show the screen.


### Non-Functional Requirements

REQ-N-002: [State-driven] While a fraud toggle is in progress, the system shall apply the fraud outcome to the authorization detail only when fraud recording reports success ('S'), so that the authorization detail and the authorization fraud data store do not diverge.


### Open Questions

OQ-024: No rule describes the outcome when adding a fraud row fails for a reason other than a duplicate, or when updating an existing fraud row fails; the failure status and message content (including any database diagnostic codes) must be confirmed. — Owner: business analyst

OQ-025: The handling of an abnormal completion of the fraud recording request is not described by the available rules; the expected behavior must be confirmed. — Owner: business analyst

OQ-026: The error message ' System error while FRAUD Tagging, ROLLBACK||' implies a rollback, but no rule states which changes (fraud row and/or authorization detail) are rolled back; the transactional scope must be confirmed. — Owner: technical architect

OQ-027: The approved/declined indicators are specified with green and red display colors; whether these colors are required in the modernized interface must be confirmed. — Owner: UX lead


---


## 9. Pending Authorization Fraud Marking
As an authorization operator, I want to view a selected pending card authorization and toggle its fraud mark so that a confirmed or removed fraud status is recorded for that authorization and shown with its report date.

### Requirements

REQ-F-152: [Complex] While the operator is re-entering the authorization view, when the operator presses PF5, the system shall capture the operator's screen entry, toggle the fraud mark on the selected authorization, and redisplay the view screen with the result.

REQ-F-156: [Event-driven] When the selected authorization is to be loaded, the system shall clear the screen output and read the authorization only when the account number is numeric and the selected authorization key is neither spaces nor low-values. Otherwise the system shall set the error indicator so that no authorization details are displayed.

REQ-F-157: [Event-driven] When a pending authorization must be retrieved for viewing, fraud toggling or paging to the next authorization, the system shall read the pending authorization summary from the authorization summary data store (PAUTSUM0) keyed by account number and, when the read status is blank or 'FW', mark authorizations as still available.

REQ-F-158: [Unwanted] If the authorization summary read returns segment-not-found ('GE') or end-of-database ('GB'), then the system shall mark authorizations as exhausted for the account and skip retrieval of the authorization detail.

REQ-F-159: [Complex] While authorizations are still available for the account, when the detail read returns a blank status or 'FW', the system shall retrieve the pending authorization detail from the authorization detail data store (PAUTDTL1) under the account's summary, keyed by authorization key equal to the selected authorization key, and keep authorizations marked as available.

REQ-F-160: [Unwanted] If the authorization detail read returns segment-not-found ('GE') or end-of-database ('GB'), then the system shall mark authorizations as exhausted because the selected authorization detail does not exist.

REQ-F-161: [Event-driven] When a fraud toggle is requested, the system shall change an authorization whose fraud indicator is 'F' (fraud confirmed) to 'R' (fraud removed) with a remove-fraud action of 'R', and shall change an authorization with any other fraud indicator value to 'F' (fraud confirmed) with a report-fraud action of 'F'.

REQ-F-162: [Event-driven] When the fraud action has been decided for the selected authorization, the system shall submit the full updated authorization detail, the account number, the customer number and the fraud action for fraud recording.

REQ-F-163: [Ubiquitous] For each fraud recording request, the system shall set the fraud report date to the current date formatted as month-day-year with date separators and return it with the outcome.

REQ-F-164: [Ubiquitous] The system shall derive the authorization timestamp for the fraud record from the original authorization date (read as YYMMDD in two-character parts for year, month and day) and a time of day computed as 999999999 minus the complemented authorization time key, split into hour, minute, second and a three-digit millisecond part. The timestamp shall be formatted as year-month-day, a space, hour.minute.second, the milliseconds, then a fixed '000' suffix.

REQ-F-165: [Event-driven] When a flagged authorization is submitted for fraud recording, the system shall add a fraud row to the authorization fraud data store (CARDDEMO.AUTHFRDS) containing the card number, card type, expiry date, message type and source, authorization ID, response code and reason, processing code, transaction and approved amounts, merchant category, acquirer country, entry mode, merchant ID, merchant name with its length, merchant city, state and ZIP, transaction ID, match status, authorization timestamp, fraud action indicator as the fraud flag, account identifier, customer identifier and the current date as the fraud report date. When the add succeeds, the system shall return update status 'S' with action message 'ADD SUCCESS'.

REQ-F-166: [Unwanted] If the fraud row cannot be added because a fraud row already exists for the same card number and authorization timestamp, then the system shall not add a new row and shall update the existing fraud row instead.

REQ-F-167: [Event-driven] When an existing fraud row is updated, the system shall set the fraud flag to the submitted fraud action indicator and the fraud report date to the current date on the row in the authorization fraud data store matching the card number and authorization timestamp. When the update succeeds, the system shall return update status 'S' with action message 'UPDT SUCCESS'.

REQ-F-168: [Event-driven] When fraud recording completes normally and reports update status 'S', the system shall replace the pending authorization detail in the authorization detail data store with the updated authorization record carrying the new fraud status.

REQ-F-169: [Unwanted] If fraud recording completes normally but does not report update status 'S', then the system shall not replace the authorization detail and shall display the returned action message as the screen message.

REQ-F-170: [Event-driven] When fraud recording processing has finished, the system shall prepare the authorization details for display.

REQ-F-171: [Event-driven] When the authorization detail replacement completes with an OK status, the system shall display the message 'AUTH FRAUD REMOVED...' if the authorization is now fraud removed ('R'), and 'AUTH MARKED FRAUD...' otherwise.

REQ-F-172: [Unwanted] If the authorization detail replacement returns a status other than OK, then the system shall set the error indicator, set the message ' System error while FRAUD Tagging, ROLLBACK||' followed by the status, and show the screen.

REQ-F-173: [Event-driven] When the operator requests the next authorization, the system shall re-read the current authorization using the account number and selected authorization key, read the following authorization detail, and prepare the new authorization's details for display.

REQ-F-174: [Unwanted] If no further authorization exists when the operator requests the next authorization, then the system shall redisplay the screen without erasing it and display the message 'Already at the last Authorization...'.

REQ-F-175: [State-driven] While no error has occurred while loading the authorization, the system shall display the card number as stored, the original authorization date as MM/DD/YY (taking the first two characters of the stored date as the year, the next two as the month and the last two as the day), the original authorization time as HH:MM:SS, and the approved amount in signed currency format.

REQ-F-176: [Ubiquitous] The system shall display the authorization response as 'A' in green when the response code is '00', and as 'D' in red for any other response code.

REQ-F-177: [Ubiquitous] The system shall display the response reason as the code, a '-', and the description from the decline reason table ('0000' APPROVED; '3100' INVALID CARD; '4100' INSUFFICNT FUND; '4200' CARD NOT ACTIVE; '4300' ACCOUNT CLOSED; '4400' EXCED DAILY LMT; '5100' CARD FRAUD; '5200' MERCHANT FRAUD; '5300' LOST CARD; '9000' UNKNOWN), and shall display '9999-ERROR' when the code is not in the table.

REQ-F-178: [Ubiquitous] The system shall display the fraud field as the fraud indicator, a '-', and the fraud report date when the fraud indicator is 'F' (fraud confirmed) or 'R' (fraud removed), and as '-' only otherwise.


### Open Questions

OQ-028: The handling of an abnormal (not normally completed) fraud recording request is not defined; what outcome and message should the operator see in that case? — Owner: authorization business owner

OQ-029: Outcomes of the fraud row add other than success or duplicate key, and of the fraud row update other than success, are not defined; what status and action message should be returned? — Owner: authorization business owner

OQ-030: Retrieval outcomes for the authorization summary and detail reads other than '  ', 'FW', 'GE' or 'GB' are not defined; how should they be reported? — Owner: authorization business owner

OQ-031: The system error message references ROLLBACK, but it is not defined whether the fraud row recorded in the authorization fraud data store must be reversed when the authorization detail replacement fails; should both updates succeed or fail together? — Owner: data architecture team

OQ-032: The system error message literal ' System error while FRAUD Tagging, ROLLBACK||' contains a leading space and '||' characters; confirm whether these are intended in the displayed text. — Owner: authorization business owner

OQ-033: PF3 is recognized on re-entry of the authorization view but its handling is not defined for this flow; what should PF3 do? — Owner: authorization business owner


---


## 10. Pending Authorization Database Unload
As a batch operations team, I want the pending authorization database and its index unloaded to a sequential unload file so that a complete copy of the pending authorization data is available for downstream use.

**Category:** interface
**Data flow:** Reads the pending authorization database (OEM.IMS.IMSP.PAUTHDB) and its index (OEM.IMS.IMSP.PAUTHDBX). Writes a new authorization database unload file (AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0).
**Restart/Recovery:** The unload file is deleted if the unload fails. No partial unload is left behind, so the job can be rerun from the beginning.

### Requirements

REQ-F-179: [Event-driven] When the pending authorization database unload job executes, the system shall read the pending authorization database and its index and write the unloaded contents to a new authorization database unload file.

REQ-F-180: [Event-driven] When the unload completes successfully, the system shall retain the newly written authorization database unload file so that it is available for downstream use.


### Non-Functional Requirements

REQ-N-003: [State-driven] While the unload is reading the pending authorization database and its index, the system shall access them in shared mode so that other users keep access to the database during the unload.

REQ-N-004: [Unwanted] If the unload fails, then the system shall delete the authorization database unload file so that no partial unload remains.


### Open Questions

OQ-034: The legacy unload file holds variable-length records of up to 27990 bytes. Do downstream consumers depend on this physical unload layout, or may the modernized system use a different export format? — Owner: data migration team


---


## 11. Pending Authorization Database Unload
As a batch operations team, I want each pending authorization summary and its authorization details unloaded from the pending authorization database into sequential output files so that the pending authorization data is available in sequential form.

**Restart/Recovery:** The pending authorization database and its index remain shared with other users during the run. The root-segment and child-segment sequential files are held exclusively and are kept whether the run ends normally or fails.

### Requirements

REQ-F-181: [Ubiquitous] The system shall run the pending authorization processing as a batch database region with run parameter 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N', sharing the pending authorization database and its index with other users while holding exclusively the existing root-segment sequential file (AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM) and the existing child-segment sequential file (AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM). The system shall keep both sequential files whether the step ends normally or fails.

REQ-F-182: [Event-driven] When a summary is read successfully from the authorization summary data store (read status is spaces) and its account identifier is numeric, the system shall write the summary to the summary output file.

REQ-F-183: [Event-driven] When a summary has been written to the summary output file, the system shall reset the end-of-details indicator and then unload each authorization detail of that summary until the end-of-details indicator is 'Y'.

REQ-F-184: [Unwanted] If a successfully read summary has an account identifier that is not numeric, then the system shall unload neither the summary nor its authorization details and shall move on to the next summary.

REQ-F-185: [Complex] While authorization details of the current summary remain to be read (end-of-details indicator is not 'Y'), when the next authorization detail under the current summary, requested using get-next-within-parent ('GNP ') on the detail segment ('PAUTDTL1'), is read successfully from the authorization detail data store (read status is spaces), the system shall write that authorization detail to the detail output file.

REQ-F-186: [Event-driven] When the outcome of an authorization detail read has been evaluated, the system shall clear the read status before the next authorization detail read.


### Non-Functional Requirements

REQ-N-005: [Ubiquitous] The system shall access the pending authorization database and its index in shared mode so that other users can use them while the unload runs.

REQ-N-006: [Ubiquitous] The system shall hold the Pautdb root GSAM file and the Pautdb child GSAM file for exclusive use for the duration of the unload; both are existing files.

REQ-N-007: [Ubiquitous] The system shall keep both the Pautdb root GSAM file and the Pautdb child GSAM file whether the unload ends normally or fails, so that no file is lost if the run fails.


### Open Questions

OQ-035: The legacy run is configured with the parameter 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N' and program specification DLIGSAMP; which, if any, of these settings carry business meaning that the modernized unload must preserve? — Owner: authorization platform team

OQ-036: The rules refer to a "summary output file" and a "detail output file" in the unload logic and to a root-segment file and a child-segment file in the run configuration; confirm that the summary output file is the Pautdb root GSAM file and the detail output file is the Pautdb child GSAM file. — Owner: authorization platform team

OQ-037: The group description states that any unexpected read or write outcome ends the run abnormally with return code 16, but no rule item defines this behavior or how end of database and end of details are detected; confirm the required error and end-of-data handling. — Owner: batch operations team


---


## 12. Pending Authorization Database Load
As a batch operations team, I want pending authorization summaries and their details loaded from sequential extracts into the hierarchical pending authorization database so that every pending authorization detail is stored beneath the summary for its account.

**Restart/Recovery:** No rule describes checkpointing, rollback or restart behavior. The run ends abnormally on an unexpected database status (see OQ-004).

### Requirements

REQ-F-187: [Ubiquitous] The system shall run pending authorization processing with shared read access to two sequential extracts, so that other jobs can use them at the same time: the pending authorization root-segment extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO); the pending authorization child-segment extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO).

REQ-F-188: [Ubiquitous] The system shall execute the pending authorization load as a batch message processing run attached to the online hierarchical database system, using the run parameter 'BMP,PAUDBLOD,PSBPAUTB', which specifies batch message processing mode, the pending authorization load program, and the program specification PSBPAUTB.

REQ-F-189: [Ubiquitous] The system shall initialize the inputs, then load all pending authorization summaries until the end-of-root-file indicator equals 'Y', and only afterwards load pending authorization details until the end-of-child-file indicator equals 'Y', so that every parent summary exists before any detail is attached to it.

REQ-F-190: [Event-driven] When a pending authorization summary is staged for loading, the system shall insert it using the insert function (ISRT) as a root summary in the authorization summary data store (DBPAUTP0/PAUTSUM0), where the account identifier must be unique, and shall accept a blank status or the status 'II' as a successful outcome.

REQ-F-191: [Unwanted] If the insert of a pending authorization summary returns any status other than blank or 'II', then the system shall end the run abnormally.

REQ-F-192: [Complex] While detail records remain to be loaded, when a detail record is read whose root account identifier is numeric, the system shall stage that account identifier as the parent search key and the record's detail data as the pending authorization details, and submit the detail for insertion.

REQ-F-193: [Unwanted] If a detail record is read whose root account identifier is not numeric, then the system shall not load that detail record.

REQ-F-194: [Event-driven] When the end of the child detail input file is reached while detail records remain to be loaded, the system shall mark the detail file as exhausted by setting the end-of-child-file indicator to 'Y'.

REQ-F-195: [Event-driven] When a detail with a numeric account identifier is ready for insertion, the system shall clear the database status and retrieve the parent summary from the authorization summary data store using a get-unique retrieval (GU) whose account identifier equals the staged account identifier.

REQ-F-196: [Event-driven] When a detail with a numeric account identifier is ready for insertion, the system shall qualify the parent summary retrieval on the summary segment PAUTSUM0.

REQ-F-197: [Event-driven] When a detail with a numeric account identifier is ready for insertion, the system shall qualify the parent summary retrieval on the account identifier key field (ACCNTID).

REQ-F-198: [Event-driven] When a detail with a numeric account identifier is ready for insertion, the system shall qualify the parent summary retrieval with the equals operator (EQ) against the staged account identifier.

REQ-F-199: [State-driven] While the parent summary for a detail has been found (blank status on retrieval), the system shall insert the detail; the system shall not insert the detail when the parent summary is not found.

REQ-F-200: [Event-driven] When the parent summary for a detail has been located, the system shall insert the staged pending authorization details using the insert function (ISRT) as a child beneath that summary in the authorization detail data store (DBPAUTP0/PAUTDTL1), where the detail key must be unique, and shall accept a blank status or the status 'II' as a successful outcome.

REQ-F-201: [Unwanted] If the insert of a pending authorization detail returns any status other than blank or 'II', then the system shall end the run abnormally.


### Non-Functional Requirements

REQ-N-008: [Ubiquitous] The system shall open the pending authorization root-segment extract and the pending authorization child-segment extract for shared read access so that other jobs can use them at the same time.


### Open Questions

OQ-038: When the parent summary for a detail is not found, the detail is not inserted, but no rule states whether this is reported, counted or treated as an error. Should unmatched details be logged or rejected to an exception output? — Owner: authorization business owner

OQ-039: Detail records with a non-numeric account identifier are silently not loaded. Should the modernized load report or reject these records? — Owner: authorization business owner

OQ-040: The status 'II' is tolerated on both summary and detail inserts. Does the business intend that a record already present in the database is silently accepted without update, and should the modernized load preserve that tolerance? — Owner: data migration team

OQ-041: The rules state the run ends abnormally on an unexpected status but do not state the completion code, whether records inserted before the failure are retained or backed out, or how the run should be restarted. What recovery behavior is required? — Owner: batch operations team

OQ-042: No rule describes behavior when either input extract cannot be opened. What outcome is required in that case? — Owner: batch operations team


---


## 13. Pending Authorization Records Unload
As a batch operations team, I want the pending authorization summaries and their details unloaded from the pending authorization database into flat extracts so that a flat-file copy of the pending authorization data is available for downstream processing or migration.

**Data flow:** Reads the authorization summary data store (DBPAUTP0/PAUTSUM0) and the authorization detail data store (DBPAUTP0/PAUTDTL1) from the pending authorization database and its index. Writes the authorization root unload file (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and the authorization child unload file (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO).

**Restart/Recovery:** Both extracts are created new on each run. They are kept on normal completion and deleted on failure, so a failed run leaves no partial unload.

| Element | Legacy value |
|---|---|
| Unload program | PAUDBUNL |
| Program specification | PAUTBUNL |
| Run parameter | 'DLI,PAUDBUNL,PAUTBUNL,,,,,,,,,,,N' |

### Requirements

REQ-F-202: [Ubiquitous] The system shall run the pending authorization unload as a batch database job that reads the pending authorization database and its index and writes a new authorization root unload file and a new authorization child unload file.

REQ-F-203: [Complex] While pending authorization summaries remain to be read (end-of-summaries indicator not 'Y'), when the next summary read completes with a blank status, the system shall retrieve the next summary segment 'PAUTSUM0' sequentially from the authorization summary data store using the get-next ('GN') database function.

REQ-F-204: [Event-driven] When a pending authorization summary is read successfully and its account identifier is numeric, the system shall write that summary as one record to the authorization root unload file.

REQ-F-205: [Event-driven] When a pending authorization summary has been written to the authorization root unload file, the system shall clear the end-of-details indicator and read that summary's detail records from the authorization detail data store until the end-of-details indicator becomes 'Y'.

REQ-F-206: [Unwanted] If a pending authorization summary's account identifier is not numeric, then the system shall skip that summary, writing no record and reading none of its detail records.

REQ-F-207: [State-driven] While the end-of-summaries indicator is not 'Y', the system shall continue reading and unloading pending authorization summaries, and shall stop when the indicator is 'Y'.


### Non-Functional Requirements

REQ-N-009: [Ubiquitous] The system shall read the pending authorization database and its index under shared access so that other jobs can read them at the same time.

REQ-N-010: [Unwanted] If the unload fails, then the system shall delete both the authorization root unload file and the authorization child unload file so that no partial unload survives a failed run, and shall keep both extracts only when the run ends normally.


### Open Questions

OQ-043: The job creates the authorization child unload file, and each written summary's detail records are read, but no rule states that the detail records are written to the child extract. Should each detail record be written to the authorization child unload file, and in what form? — Owner: authorization domain team

OQ-044: The summary write targets an unload file that the job defines as the root extract; confirm that the authorization root unload file is the intended destination for summary records. — Owner: batch operations team

OQ-045: No rule defines the behavior when a summary or detail read returns a non-blank status other than end of data. Should the run end abnormally, and should skipped summaries with non-numeric account identifiers be reported? — Owner: authorization domain team


---


## 14. Pending Authorization Detail Segment Unload
As a batch operations team, I want every pending authorization summary and its authorization details unloaded from the pending authorization database to flat extracts, so that a flat-file copy of the pending authorization data is ready for downstream processing or migration.

**Category:** interface
**Data flow:** Reads the pending authorization database and its index. This covers the authorization summary data store (DBPAUTP0/PAUTSUM0) and the authorization detail data store (DBPAUTP0/PAUTDTL1). Writes a new root extract to the authorization root unload file (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and a new child extract to the authorization child unload file (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO).
**Restart/Recovery:** The job keeps both extracts when it ends normally and deletes both if it fails, so no partial unload survives a failed run.

### Requirements

REQ-F-208: [Ubiquitous] The system shall read the pending authorization database and its index, and write a new root extract to the authorization root unload file and a new child extract to the authorization child unload file.

REQ-F-209: [Event-driven] When the unload begins, the system shall prepare the output files once, before it retrieves any pending authorization summary.

REQ-F-210: [State-driven] While the end-of-summaries indicator is not 'Y', the system shall repeatedly retrieve and process the next pending authorization summary from the authorization summary data store, and end the loop once summary retrieval reports that no more summaries remain.

REQ-F-211: [Event-driven] When a pending authorization summary is retrieved successfully and its account identifier is numeric, the system shall clear the detail area of the extract record and set the extract key to the summary's account identifier. It shall then retrieve every authorization detail under that summary from the authorization detail data store until the end-of-details indicator is 'Y'.

REQ-F-212: [Unwanted] If a successfully retrieved pending authorization summary has an account identifier that is not numeric, then the system shall skip that summary's authorization details without reading them.

REQ-F-213: [Event-driven] When an authorization detail is retrieved successfully, the system shall write one extract record to the authorization detail extract file, holding the summary account key and the authorization detail.


### Non-Functional Requirements

REQ-N-011: [Ubiquitous] The system shall read the pending authorization database and its index under shared access, so that other jobs can read them at the same time.

REQ-N-012: [Ubiquitous] The system shall keep both the root extract and the child extract when the unload ends normally, and delete both extracts if the unload fails, so that no partial unload survives a failed run.


### Open Questions

OQ-046: No rule describes what content is written to the root extract (authorization root unload file); only the authorization detail extract record is described. Should each summary record be written to the root extract, and with what content? — Owner: authorization domain team

OQ-047: One rule names the authorization detail extract file as the target of detail records. Another rule names the child extract written to the authorization child unload file. Confirm that these are the same output. — Owner: batch operations team

OQ-048: No rule states how unexpected database retrieval outcomes or output-file open failures are handled, beyond the deletion of both extracts on failure. Confirm the required failure behavior. — Owner: batch operations team

OQ-049: Summaries with a non-numeric account identifier are silently skipped. Should skipped summaries be counted or reported? — Owner: authorization domain team


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
