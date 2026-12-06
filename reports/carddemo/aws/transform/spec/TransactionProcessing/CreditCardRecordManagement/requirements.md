# Credit Card Record Management — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Credit Card List Browsing and Selection
As a card operations user, I want to browse a paged list of credit cards, optionally filtered by account and card number, and select one card to view or update, so that I can find and act on the card records I need.

### Requirements

REQ-F-001: [Event-driven] When the user presses PF3 on the card list screen and the session originates from the card list function (COCRDLIC), the system shall transfer the user to the main menu (COMEN01C) with the session context and end card list processing.

REQ-F-002: [Event-driven] When the key is PF3 and no earlier dispatch case applies, or the card list function is re-entered from a function other than the card list function (COCRDLIC), the system shall reset the shared context to originating function card list (COCRDLIC), first-entry context, first page (1) and last page not shown (9). It shall then load the page forward from the first card key and display it.

REQ-F-003: [Event-driven] When the user presses any key other than PF8, the system shall reset the last-page indicator to not shown (9); when the user presses PF8, the system shall leave the last-page indicator unchanged.

REQ-F-004: [Complex] While the screen input passed validation, when the user presses PF7 while on the first page (1), the system shall set the browse starting key to the first card number shown, re-read the first page forward and redisplay the list.

REQ-F-005: [Complex] While the screen input passed validation, when the user presses PF8 and a next page exists ('Y'), the system shall set the browse starting key to the last card number shown, increase the page number by 1, read the next page forward and display it.

REQ-F-006: [Complex] While the screen input passed validation, when the user presses PF7 while not on the first page, the system shall set the browse starting key to the first card number shown, decrease the page number by 1, read the previous page backward and display it.

REQ-F-007: [Complex] While the screen input passed validation, when the request matches none of the paging, exit or selection cases (for example Enter with no row selected), the system shall read cards forward from the first card number shown, applying any account and card filters, and display the card list.

REQ-F-008: [Event-driven] When input validation failed ('1'), the system shall set the originating function to the card list function (COCRDLIC) and, if neither the account filter nor the card filter is invalid ('0'), reload the page forward from the current browse start key before redisplaying the screen with the errors.

REQ-F-009: [Unwanted] If input validation failed ('1') and either the account filter or the card filter is invalid ('0'), then the system shall not reload the page and shall redisplay the screen with the errors.

REQ-F-010: [Ubiquitous] The system shall begin input validation by assuming valid input and unprotected selection rows, and shall validate the account filter, the card filter and the row selections in that order.

REQ-F-011: [Event-driven] When the entered account filter is blank, low-values or all zeros, the system shall treat the account filter as not supplied and set the stored account to 0, so that no account filtering is applied.

REQ-F-012: [Unwanted] If a supplied account filter is not numeric, then the system shall flag the input in error ('1'), mark the account filter invalid ('0'), protect the selection rows, record the message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' and set the stored account to zero.

REQ-F-013: [Event-driven] When a supplied account filter is numeric, the system shall store the value as the stored account and mark the account filter valid ('1').

REQ-F-014: [Event-driven] When the entered card filter is blank, low-values or all zeros, the system shall treat the card filter as not supplied and set the stored card number to 0, so that no card filtering is applied.

REQ-F-015: [Unwanted] If a supplied card filter is not numeric, then the system shall flag the input in error ('1'), mark the card filter invalid ('0'), protect the selection rows and set the stored card number to zero, recording the message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' only if no earlier error message is set.

REQ-F-016: [Event-driven] When a supplied card filter is numeric, the system shall store the value as the stored card number and mark the card filter valid ('1').

REQ-F-017: [State-driven] While the account and card filters raised no input error, the system shall count the view ('S') and update ('U') codes across the seven row selections.

REQ-F-018: [Unwanted] If more than one row carries 'S' or 'U', then the system shall flag the input in error, record the message 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE', mark each selected row in error ('1') and mark every other row not in error ('0').

REQ-F-019: [State-driven] While rows 1 through 7 are being checked, the system shall record a row carrying 'S' or 'U' as the selected row and accept a blank or low-values code with no action.

REQ-F-020: [Unwanted] If a row carries an action code other than 'S', 'U', blank or low-values, then the system shall flag the input in error, mark the row in error ('1') and, if no earlier message is set, record the message 'INVALID ACTION CODE'.

REQ-F-021: [Event-driven] When a card record is read during the browse, the system shall include it by default ('1') and exclude it ('0') when a valid account filter was entered and the card's account differs from the filter account, or when a valid card filter was entered and the card number differs from the filter card number.

REQ-F-022: [Complex] While a forward page of cards is being built, when a card is read successfully (including a duplicate-key read) and the filter keeps it ('1'), the system shall increase the filled-row count by 1 and store the card number, account identifier and active status in that page row; a card the filter excludes ('0') fills no row.

REQ-F-023: [Event-driven] When a kept card fills the first page row (filled-row count = 1) and no page number is assigned (page number = 0), the system shall increase the page number by 1 so that the listing becomes page 1; otherwise the page number shall stay as it is.

REQ-F-024: [Complex] While the page is being loaded forward, when the seventh row has been filled, the system shall stop forward reading and read one more card ahead, indicating a next page exists ('Y') if a card is found.

REQ-F-025: [Unwanted] If the look-ahead read after the seventh row finds no more cards, then the system shall indicate no next page and, provided no other error message is already set, record the message 'NO MORE RECORDS (CARDDAT) TO SHOW'.

REQ-F-026: [Unwanted] If the end of the card data is reached while loading the page forward, then the system shall stop reading, indicate no next page and, if no other error message is set, record the message 'NO MORE RECORDS TO SHOW'.

REQ-F-027: [Unwanted] If the end of the card data is reached while loading forward and the page number is 1 and no rows were filled (filled-row count = 0), then the system shall record the message 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.'.

REQ-F-028: [Event-driven] When the user requests the previous page while not on the first page, the system shall clear all seven display rows, position the Carddat file (CARDDAT) at the current page's first card number or the next higher one, mark that a next page exists ('Y') and that more records remain, and set the row slot counter to the maximum screen lines (7) plus one (8).

REQ-F-029: [Event-driven] When the first backward read from the Carddat file for the previous page succeeds, the system shall reduce the row slot counter by one to 7, so that the record at the starting position is skipped and subsequent backward reads fill rows 7 down to 1.

REQ-F-030: [State-driven] While previous-page rows remain to be filled and reading has not been told to stop, the system shall read the preceding card record from the Carddat file and place each card that passes the account and card filters into the row the slot counter points to, with its card number, account number and active status, then decrease the counter by one.

REQ-F-031: [Ubiquitous] The system shall treat a card read backward as passing the filters when the account filter is not valid or matches the card's account, and the card filter is not valid or matches the card number; cards the filters exclude shall take no row.

REQ-F-032: [Event-driven] When the row slot counter reaches 0 during previous-page filling, the system shall stop reading because all seven rows are full.

REQ-F-033: [State-driven] While either the account filter or the card filter is invalid ('0'), the system shall keep the validation error message in place when preparing the card list screen for display.

REQ-F-034: [Event-driven] When the card list screen is prepared for display with no filter error and the user pressed PF7 on the first page, the system shall set the error message to 'NO PREVIOUS PAGES TO DISPLAY'.

REQ-F-035: [Event-driven] When the card list screen is prepared for display with no filter error and the user pressed PF8 with no next page and the last page already shown (0), the system shall set the message 'NO MORE PAGES TO DISPLAY'.

REQ-F-036: [Event-driven] When the card list screen is prepared for display with no filter error and no earlier message case applies, and the user pressed PF8 with no next page, or no information message is present, or a next page exists ('Y'), the system shall show the guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD'.

REQ-F-037: [Event-driven] When the card list screen is prepared for display with no filter error and none of the PF7, PF8 or guidance cases applies, the system shall show no information message.

REQ-F-038: [Ubiquitous] The system shall always display the error message on the card list screen, and shall display the information message only when it is present and the result is not 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.'.


### Open Questions

OQ-001: PF3 transfers to the main menu only when the session originates from the card list function; otherwise PF3 restarts the list at the first page. Is this asymmetry intended business behavior to preserve? — Owner: product owner

OQ-002: Two end-of-data messages exist: 'NO MORE RECORDS (CARDDAT) TO SHOW' after a full page look-ahead and 'NO MORE RECORDS TO SHOW' at end of data during forward loading. Should the modernized system unify these messages and remove the embedded store name? — Owner: product owner

OQ-003: Failed initial backward reads and other read outcomes during paging are handled by a separate error branch not described here; what user-facing behavior is required for those failures? — Owner: application team

OQ-004: Transfer to card view or update functions after a valid 'S' or 'U' selection is not described by the provided rules; what data must be passed and under what conditions? — Owner: application team


---


## 2. Card Detail Request Routing by Key and Entry Context
As a card record management user, I want each card detail request routed by the key I pressed and how I entered the function, so that exit, first entry and re-entry are each passed to the right handling.

| Logical name | Legacy identifier |
|---|---|
| Card list function | COCRDLIC |
| Triggering transaction | CCDL |

### Requirements

REQ-F-039: [Event-driven] When the action code and entry context are established, the system shall determine the route for the card detail request from those two values and recognise four cases: exit; first entry from the card list function ('COCRDLIC'); first entry from any other program; re-entry.

REQ-F-040: [Event-driven] When the action code is exit ('PFK03'), the system shall route the request to the exit handling outside this capability.

REQ-F-041: [Event-driven] When the entry context is first entry (0) and the request comes from the card list function, the system shall route the request to the first-entry-from-card-list handling outside this capability.

REQ-F-042: [Event-driven] When the entry context is first entry (0) and the request comes from any program other than the card list function, the system shall route the request to the first-entry-from-other-program handling outside this capability.

REQ-F-043: [Event-driven] When the entry context is re-entry (1), the system shall route the request to the re-entry handling outside this capability.


### Open Questions

OQ-005: The routing rule does not state the order of precedence among the four cases, for example whether exit ('PFK03') takes priority over the entry context. What evaluation order should the modernized router use? — Owner: card record management business analyst

OQ-006: The routing rule does not state what happens when none of the four recognised cases applies. The data path name ("Unexpected Condition Alert") suggests an alert is shown in that case, but no rule states the message text or the follow-on behavior. Should a fallback alert requirement be defined, and what should it contain? — Owner: card record management business analyst

OQ-007: The routing rule does not state which action codes are accepted apart from exit ('PFK03'), or how an unrecognised key is treated before routing. Confirm the accepted key set and its handling. — Owner: card record management business analyst


---


## 3. Credit Card Detail Lookup
As an operator, I want to look up a credit card by account and card number and see its details so that I can confirm the card's embossed name, expiry and active status.

### Requirements

REQ-F-044: [Event-driven] When the inquiry is first entered from the card list function (caller identifier 'COCRDLIC') and PF3 was not pressed, the system shall use the account and card number passed by the card list as the search criteria, look up the card, and display the card detail screen with the result.

REQ-F-045: [Event-driven] When the inquiry is first entered from any context other than the card list function, the system shall display the card detail screen without performing a card lookup so that the operator can enter account and card search criteria.

REQ-F-046: [Event-driven] When the operator submits the inquiry screen on re-entry, the system shall receive and validate the operator's account and card input.

REQ-F-047: [Unwanted] If validation of the operator's re-entry input fails, then the system shall redisplay the screen with the error messages and shall not perform a card lookup.

REQ-F-048: [Event-driven] When validation of the operator's re-entry input passes, the system shall look up the card and display the screen with the result.

REQ-F-049: [Event-driven] When the card detail screen is prepared and no caller data exists, the system shall prompt the operator for input.

REQ-F-050: [Event-driven] When the card detail screen is prepared, the system shall show the account field blank when the context account is 0 and show the searched account when it is not 0.

REQ-F-051: [Event-driven] When the card detail screen is prepared, the system shall show the card field blank when the context card number is 0 and show the searched card number when it is not 0.

REQ-F-052: [Event-driven] When the card detail screen is prepared and a card was found, the system shall show the card's embossed name, the expiry month and expiry year taken from the card's expiration date, and the card's active status.

REQ-F-053: [Event-driven] When the card detail screen is prepared and no informational message has been set, the system shall default the information line to 'Please enter Account and Card Number'.

REQ-F-054: [Event-driven] When the card detail screen is prepared, the system shall show the pending return message in the error line and the informational message in the information line.

REQ-F-055: [Event-driven] When the operator enters '*' or leaves the account field blank, the system shall treat the account criterion as not supplied and clear it; any other account entry shall be staged as the account criterion.

REQ-F-056: [Event-driven] When the operator enters '*' or leaves the card field blank, the system shall treat the card criterion as not supplied and clear it; any other card entry shall be staged as the card criterion.

REQ-F-057: [Event-driven] When both the account criterion and the card criterion were not supplied, the system shall set the message 'No input received'.

REQ-F-058: [Unwanted] If the account criterion is empty, blank or numerically zero, then the system shall flag an input error, mark the account criterion as not supplied, set the message 'Account number not provided' if no message is already pending, set the context account to zero, and stop account validation.

REQ-F-059: [Unwanted] If a supplied account criterion is not numeric, then the system shall flag an input error, mark the account criterion invalid, set the message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' if no message is already pending, and set the context account to zero.

REQ-F-060: [Event-driven] When a supplied account criterion is numeric, the system shall store it as the context account and mark the account criterion valid.

REQ-F-061: [Unwanted] If the card criterion is empty, blank or numerically zero, then the system shall flag an input error, mark the card criterion as not supplied, set the message 'Card number not provided' if no message is already pending, set the context card number to zero, and stop card validation.

REQ-F-062: [Unwanted] If a supplied card criterion is not numeric, then the system shall flag an input error, mark the card criterion invalid, set the message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' if no message is already pending, and set the context card number to zero.

REQ-F-063: [Event-driven] When a supplied card criterion is numeric, the system shall store it as the context card number and mark the card criterion valid.

REQ-F-064: [Event-driven] When a card lookup is requested, the system shall read the card record from the Carddat file (CARDDAT) using the card number as the record key, without using the account criterion as part of the key.

REQ-F-065: [Event-driven] When the card lookup finds the card record, the system shall set the informational message to 'Displaying requested details'.

REQ-F-066: [Unwanted] If the card lookup does not find the card record, then the system shall mark both the account and card criteria invalid and set the message 'Did not find cards for this search condition' if no message is already pending.

REQ-F-067: [Event-driven] When the operator presses PF3, the system shall end card selection processing and transfer control to the target function named in the navigation context, passing the navigation context with it.

REQ-F-068: [Unwanted] If an input validation error remains after the processing decision step, then the system shall redisplay the card selection screen and continue to the common return point.


### Open Questions

OQ-008: The card lookup uses only the card number as the key; the account criterion was removed from the key, so a card can be found regardless of whether the entered account matches. Should the modernized lookup also verify the account and card combination? — Owner: card management business owner

OQ-009: The validation messages state the account must be an 11 digit number and the card must be a 16 digit number, but the stated checks only test for numeric content. Should the modernized system enforce exact lengths of 11 and 16 digits? — Owner: card management business owner


---


## 4. Credit Card Details Update — Key Handling and Navigation
As a card operations operator, I want the card update function to accept only the keys that make sense at each stage and to route me correctly on entry so that I always see the right starting screen for my task.

### Requirements

REQ-F-069: [Ubiquitous] The system shall treat a pressed key as valid only when it is one of the following: Enter; PF3; PF5 while the update state is changes validated awaiting confirmation ('N'); PF12 while card details have already been fetched.

REQ-F-070: [Unwanted] If any key other than the valid keys is pressed, the system shall mark the key as invalid and process the request as though Enter had been pressed.

REQ-F-071: [Event-driven] When F3 was not pressed, the function is not returning to the card list after a completed or failed update, and either the function is first entered from the card list function or F12 is pressed with the card list function as the originating function, the system shall treat the account and card filters as valid, retrieve the card for the account and card number passed from the list, set the update state to show details ('S'), and display the card update screen.

REQ-F-072: [Event-driven] When no earlier routing case applies and either card details are not fetched on a first entry or the caller is the main menu and this is not a re-entry, the system shall clear the card update state and display the empty search screen so the operator can enter search keys.

REQ-F-073: [Event-driven] When no earlier routing case applies and the previous save completed ('C') or failed ('L' or 'F'), the system shall clear the update state, the work fields, and the selected account and card number, mark the function as freshly entered, and display the screen so the operator starts a new search.

REQ-F-074: [Event-driven] When none of the navigation cases apply, the system shall collect and validate the operator's entered card details, decide the next update action from the current update state and the key pressed, and display the resulting screen.


---


## 5. Credit Card Details Update — Input Interpretation
As a card operations operator, I want an asterisk or blank entry to mean "not supplied" so that the system can tell which values I actually provided.

### Requirements

REQ-F-075: [Event-driven] When the operator submits the card update screen and the entered account number is an asterisk ('*') or blank, the system shall treat the account as not supplied by clearing both the working account identifier and the updated account identifier; otherwise the system shall stage the entered account number into both.

REQ-F-076: [Event-driven] When the operator submits the card update screen and the entered card number is an asterisk ('*') or blank, the system shall treat the card number as not supplied by clearing both the working card number and the updated card number; otherwise the system shall stage the entered card number into both for use as the card lookup key.

REQ-F-077: [Event-driven] When the operator submits the card update screen and the entered card name is an asterisk ('*') or blank, the system shall treat the name as not supplied by clearing the updated embossed name; otherwise the system shall stage the entered name as the updated embossed name.

REQ-F-078: [Event-driven] When the operator submits the card update screen and the entered card status is an asterisk ('*') or blank, the system shall treat the status as not supplied by clearing the updated card status; otherwise the system shall stage the entered status as the updated card status.

REQ-F-079: [Ubiquitous] The system shall stage the entered expiry day unchanged as the updated expiration day, without applying the asterisk or blank convention.

REQ-F-080: [Event-driven] When the operator submits the card update screen and the entered expiry month is an asterisk ('*') or blank, the system shall treat the month as not supplied by clearing the updated expiration month; otherwise the system shall stage the entered month as the updated expiration month.

REQ-F-081: [Event-driven] When the operator submits the card update screen and the entered expiry year is an asterisk ('*') or blank, the system shall treat the year as not supplied by clearing the updated expiration year; otherwise the system shall stage the entered year as the updated expiration year, which the subsequent year edit requires to be from 1950 to 2099.


---


## 6. Credit Card Details Update — Input Validation
As a card operations operator, I want my search keys and card changes validated with clear messages so that only correct card details can be saved.

### Requirements

REQ-F-082: [State-driven] While card details are not yet fetched, the system shall start editing with input marked OK, validate only the account and card number search keys, clear the new card data, and skip all other edits.

REQ-F-083: [Complex] While card details are not yet fetched, when both the account filter and the card filter are blank, the system shall set the message 'No input received'.

REQ-F-084: [Unwanted] If the account is not supplied, spaces or zero, the system shall raise an input error, mark the account filter blank, and set 'Account number not provided' when no other message is pending.

REQ-F-085: [Unwanted] If the account is not numeric, the system shall raise an input error, mark the account filter invalid, and set 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' when no other message is pending; otherwise the system shall mark the account filter valid.

REQ-F-086: [Unwanted] If the card number is not supplied, spaces or zero, the system shall raise an input error, mark the card filter blank, set 'Card number not provided' when no other message is pending, and set the card id and new card number to zero.

REQ-F-087: [Unwanted] If the card number is not numeric, the system shall raise an input error, mark the card filter invalid, set 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' when no other message is pending, and clear the new card number; otherwise the system shall stage the number as the new card number and mark the card filter valid.

REQ-F-088: [Complex] While card details have been fetched, when the operator's input is edited, the system shall treat the search keys as valid, set the message 'Details of selected card shown above', and, when the new card data equals the original card data ignoring letter case, set the message 'No change detected with respect to values fetched.'

REQ-F-089: [Event-driven] When no change was detected, or the update state is awaiting confirmation ('N') or saved ('C'), the system shall mark the name, status, expiry month and expiry year as valid and skip the detailed field validations.

REQ-F-090: [Event-driven] When changed card data requires validation, the system shall set the update state to changes-with-errors ('E'), run the name, status, expiry month and expiry year edits in sequence, leave the state as 'E' if any edit flagged an input error, and otherwise set the state to validated-not-confirmed ('N').

REQ-F-091: [Unwanted] If the new embossed name is not supplied, spaces or zeros, the system shall raise an input error, mark the name blank, and set 'Card name not provided' when no other message is pending.

REQ-F-092: [Unwanted] If the new embossed name contains any character other than letters and spaces, the system shall mark the name invalid and set 'Card name can only contain alphabets and spaces' when no other message is pending; otherwise the system shall mark the name valid.

REQ-F-093: [Unwanted] If the new active status is not supplied, spaces, zeros, or any value other than 'Y' or 'N', the system shall raise an input error, mark the status blank or invalid, and set 'Card Active Status must be Y or N' when no other message is pending; a status of 'Y' or 'N' shall be marked valid.

REQ-F-094: [Unwanted] If the new expiry month is not supplied, spaces, zeros, or outside 1 through 12, the system shall raise an input error, mark the month blank or invalid, and set 'Card expiry month must be between 1 and 12' when no other message is pending; otherwise the system shall mark the month valid.

REQ-F-095: [Unwanted] If the new expiry year is not supplied, spaces, zeros, or outside 1950 through 2099, the system shall raise an input error, mark the year blank or invalid, and set 'Invalid card expiry year' when no other message is pending; otherwise the system shall mark the year valid.


---


## 7. Credit Card Details Update — Update State Decisions
As a card operations operator, I want the system to move through fetch, edit, confirm and save stages based on my input so that changes are only saved after I explicitly confirm them.

### Requirements

REQ-F-096: [Event-driven] When card details are not yet fetched or PF12 is pressed, and both the account and card filters are valid, the system shall retrieve the card details and set the update state to show details ('S') when the card is found, leaving the state unchanged otherwise.

REQ-F-097: [State-driven] While the update state is show details ('S'), the system shall set the update state to changes validated awaiting confirmation ('N') when the edits found neither an input error nor an unchanged entry, and shall leave the state unchanged when there was an input error or no change was detected.

REQ-F-098: [Event-driven] When the update state is edit errors ('E'), or is awaiting confirmation ('N') and PF5 was not pressed, the system shall leave the update state unchanged so the details are presented again.

REQ-F-099: [Complex] While changes await confirmation ('N'), when the operator presses PF5, the system shall perform the card update and set the update state to 'L' when the outcome is 'Could not lock record for update', 'F' when the outcome is 'Update of record failed', 'S' when the outcome is 'Record changed by some one else. Please review', and 'C' for any other outcome.

REQ-F-100: [State-driven] While the update state is saved ('C'), the system shall set the update state back to show details ('S') when deciding the next action.


---


## 8. Credit Card Details Update — Card Retrieval
As a card operations operator, I want the selected card's stored details captured when it is found so that my changes can be compared against what was originally on file.

### Requirements

REQ-F-101: [Event-driven] When card details are retrieved, the system shall clear the original card details and read the card from the Carddat file (CARDDAT) keyed by the card number.

REQ-F-102: [Event-driven] When the card is found in the Carddat file, the system shall set the message 'Details of selected card shown above' and save as the original details the embossed name converted to upper case, the expiry year, month and day taken from characters 1-4, 6-7 and 9-10 of the stored expiration date, and the stored active status.

REQ-F-103: [Unwanted] If no card exists in the Carddat file for the searched card number, the system shall mark both the account and card filters invalid and set 'Did not find cards for this search condition' when no other message is pending.


---


## 9. Credit Card Details Update — Saving Confirmed Changes
As a card operations operator, I want confirmed changes saved only when the record is locked and unchanged since I fetched it so that I never overwrite someone else's update.

### Requirements

REQ-F-104: [Event-driven] When a confirmed card update starts, the system shall read the card from the Carddat file for update by card number, locking it.

REQ-F-105: [Unwanted] If the card cannot be read and locked for update, the system shall set 'Could not lock record for update' when no message is already present and end the update without rewriting the card.

REQ-F-106: [Event-driven] When the card has been locked, the system shall convert the stored embossed name to upper case and compare the stored verification value, name, expiry year, month and day (characters 1-4, 6-7 and 9-10 of the stored expiration date) and active status with the values originally fetched.

REQ-F-107: [Unwanted] If any stored card value differs from the value originally fetched, the system shall set 'Record changed by some one else. Please review', refresh the original name, expiry year, month and day, and status from the stored card, and end the save without updating.

REQ-F-108: [Event-driven] When the card is locked and no concurrent change was detected, the system shall rewrite the card in the Carddat file with the new card number, the account identifier, the new verification value converted to numeric, the new embossed name, an expiry date formed as new year '-' new month '-' new day, and the new active status.

REQ-F-109: [Unwanted] If the rewrite of the card fails, the system shall set the message 'Update of record failed'.


### Non-Functional Requirements

REQ-N-001: [State-driven] While a confirmed card update is being applied, the system shall hold the update lock on the card record from the read through the concurrency comparison and rewrite, so that the record is rewritten only if it matches the originally fetched values at the time of locking.


---


## 10. Credit Card Details Update — Screen Presentation and Guidance Messages
As a card operations operator, I want the card update screen to show the right values and guidance for each stage so that I know what to do next.

### Requirements

REQ-F-110: [Complex] While the function is not on a first entry, when the card update screen is being prepared, the system shall show the account identifier and card number as search keys, leaving each blank when its numeric value is 0; on a first entry the system shall not place the search keys.

REQ-F-111: [Complex] While the function is not on a first entry, when the update state is details-not-fetched (low-values or spaces), the system shall clear the card name, active status, expiry day, expiry month and expiry year on the screen.

REQ-F-112: [Complex] While the function is not on a first entry, when the update state is show details ('S'), the system shall display the original stored embossed name, active status, expiry day, expiry month and expiry year.

REQ-F-113: [Complex] While the function is not on a first entry, when the update state is changes-made ('E', 'N', 'C', 'L' or 'F'), the system shall display the user-entered embossed name, active status, expiry month and expiry year, and display the original stored expiry day.

REQ-F-114: [Complex] While the function is not on a first entry, when the update state is none of details-not-fetched, show details or changes-made, the system shall display the original stored embossed name, active status, expiry day, expiry month and expiry year.

REQ-F-115: [Event-driven] When the card update screen is prepared and the entry context is first entry (0), the system shall set the informational message to 'Please enter Account and Card Number', taking precedence over every other message choice.

REQ-F-116: [Event-driven] When the card update screen is prepared, the entry context is not first entry, and the update state is details-not-fetched (low-values or spaces), the system shall set the informational message to 'Please enter Account and Card Number'.

REQ-F-117: [Event-driven] When the card update screen is prepared, the entry context is not first entry, the update state matches none of not-fetched, 'S', 'E', 'N', 'C', 'L' or 'F', and the informational message is empty, the system shall set the informational message to 'Please enter Account and Card Number'; an informational message already present shall be left as is.

REQ-F-118: [Complex] While the user is not entering for the first time, when the update state is details shown ('S'), the system shall set the guidance message to 'Details of selected card shown above'.

REQ-F-119: [Complex] While the user is not entering for the first time, when the update state is changes not ok ('E'), the system shall set the guidance message to 'Update card details presented above.'

REQ-F-120: [Complex] While the user is not entering for the first time, when the update state is changes validated, not confirmed ('N'), the system shall set the guidance message to 'Changes validated.Press F5 to save'.

REQ-F-121: [Complex] While the user is not entering for the first time, when the update state is changes confirmed and done ('C'), the system shall set the guidance message to 'Changes committed to database'.

REQ-F-122: [Complex] While the user is not entering for the first time, when the update state is lock error ('L') or update failed ('F'), the system shall set the guidance message to 'Changes unsuccessful. Please try again'.


### Open Questions

OQ-010: The lock-failure and rewrite-failure message texts are stated in two forms ('Could not lock record for update' / 'Update of record failed' versus versions embedding the store name); which exact text should the modernized system display? — Owner: business analyst

OQ-011: A saved state ('C') is reset to show details ('S') in the update decision, while navigation separately restarts a new search after a completed save; which behavior governs the operator experience after a successful save? — Owner: product owner

OQ-012: The expiry day is staged verbatim from input and written into the rewritten expiry date, yet the screen always redisplays the original stored day and treats the day as not user-changeable; should the expiry day be editable in the modernized system? — Owner: product owner

OQ-013: The rewrite uses a new verification value, but no rule describes how the operator supplies or validates it; where does the new verification value originate? — Owner: business analyst


---


## 11. Credit Card Update Input Editing and Update-State Routing
As a terminal operator, I want my credit card update entries interpreted, checked for changes, and validated before any save so that only valid, confirmed changes proceed and invalid or unconfirmed changes are shown back to me.

### Requirements

REQ-F-123: [Event-driven] When the card update request is received, the key pressed is not PF3, the changes are not done ('C') or failed ('L', 'F'), the function was not just entered from the card list or the main menu, PF12 was not pressed from the card list, and the card details were not left unfetched on first entry, the system shall process the screen inputs and then decide the next update action from the resulting update state.

REQ-F-124: [Event-driven] When the operator enters the card name, card status, expiry month or expiry year as '*' or blank, the system shall treat that attribute as not supplied by setting its new value to empty.

REQ-F-125: [Event-driven] When the operator enters a card name, card status, expiry month or expiry year value other than '*' or blank, the system shall stage that entry as the attribute's new value.

REQ-F-126: [Ubiquitous] The system shall copy the expiry day entered by the operator to the new expiry day without any placeholder check.

REQ-F-127: [Ubiquitous] The system shall begin editing of the screen entries by marking the input as valid.

REQ-F-128: [State-driven] While the card details are not yet fetched (empty or blank), the system shall keep the input marked valid and skip all field edits.

REQ-F-129: [Event-driven] When the new card data equals the originally fetched card data ignoring letter case, the system shall set the message 'No change detected with respect to values fetched.' and skip the field edits.

REQ-F-130: [State-driven] While the update state is validated-not-confirmed ('N') or done ('C'), the system shall skip the field edits.

REQ-F-131: [Event-driven] When changed card data requires validation, the system shall first set the update state to changes-with-errors ('E') and then run the card name, card status, expiry month and expiry year edits in sequence.

REQ-F-132: [Unwanted] If any of the card name, card status, expiry month or expiry year edits flags an input error, then the system shall leave the update state as changes-with-errors ('E').

REQ-F-133: [Event-driven] When the card name, card status, expiry month and expiry year edits all pass, the system shall set the update state to validated-not-confirmed ('N'), awaiting the operator's confirmation.

REQ-F-134: [Unwanted] If the new card name is empty, blank or zeros, then the system shall flag an input error and end the card name edit.

REQ-F-135: [Unwanted] If the new card name contains characters other than letters and spaces, then the system shall flag an input error.

REQ-F-136: [Unwanted] If the new card status is empty, blank or zeros, then the system shall flag an input error.

REQ-F-137: [Unwanted] If the supplied new card status is not 'Y' (active) or 'N' (inactive), then the system shall flag an input error.

REQ-F-138: [Unwanted] If the new expiry month is empty, blank or zeros, then the system shall flag an input error.

REQ-F-139: [Unwanted] If the supplied new expiry month is not a valid month from 1 to 12, then the system shall flag an input error.

REQ-F-140: [Unwanted] If the new expiry year is empty, blank or zeros, then the system shall flag an input error.

REQ-F-141: [Unwanted] If the supplied new expiry year does not fall between 1950 and 2099, then the system shall flag an input error.

REQ-F-142: [State-driven] While the update state is changes-with-errors ('E'), the system shall take no save action so that the card details are shown again.

REQ-F-143: [State-driven] While the update state is validated-not-confirmed ('N') and the operator has not pressed PF5, the system shall take no save action so that the card details are shown again.


### Open Questions

OQ-014: The data path is named for error notification, and the function description states that any update state outside the recognised ones ends the run with code '0001' and the message 'UNEXPECTED DATA SCENARIO', but no rule item provided defines this behavior; should it be specified as a requirement, and how should it be presented to the operator in the modernized system? — Owner: business analyst

OQ-015: The expiry day is copied as entered with no placeholder check or validation; is the expiry day intended to be operator-updatable, and if so, what validation applies? — Owner: card operations business owner

OQ-016: Changes-failed is represented by two values ('L' and 'F'); what business distinction, if any, exists between them? — Owner: business analyst

OQ-017: The change comparison ignores letter case, so a change that differs only in case (for example, in the card name) is reported as no change; is this intended behavior to retain? — Owner: card operations business owner


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
