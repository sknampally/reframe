# Transaction Type Reference Data Maintenance — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Transaction Type Reference Data Maintenance
As a batch operations team, I want a file of maintenance requests applied to the transaction type data store so that transaction types are added, have their descriptions updated, or are removed as each run's requests direct.

**Restart/Recovery:** No rule describes restart, checkpoint or rollback behaviour for this run (see OQ-002).

### Requirements

REQ-F-001: [Event-driven] When the transaction type maintenance run executes, the system shall read each request from the maintenance requests file. Each request carries an action of add (`A`), delete (`D`), update (`U`) or comment (`*`) in column 1, a numeric transaction type in columns 2-3, and a transaction description in columns 4-53.

REQ-F-002: [Event-driven] When a maintenance request with action type `'A'` is read, the system shall run the add step for that request.

REQ-F-003: [Event-driven] When a maintenance request with action type `'U'` is read, the system shall run the update step for that request.

REQ-F-004: [Event-driven] When a maintenance request with action type `'D'` is read, the system shall run the delete step for that request.

REQ-F-005: [Event-driven] When a maintenance request with action type `'*'` is read, the system shall recognize it as a comment record and shall not route it to the add, update or delete step.

REQ-F-006: [Unwanted] If a maintenance request's action type is not `'A'`, `'U'`, `'D'` or `'*'`, then the system shall run the abnormal-ending routine instead of applying any change to the transaction type data store (`CARDDEMO.TRANSACTION_TYPE`).

REQ-F-007: [Event-driven] When an add request (`'A'`) is processed, the system shall insert a new row into the transaction type data store with the type code set to the request's transaction type and the description set to the request's transaction description.

REQ-F-008: [Unwanted] If the insert for an add request fails with a database error, then the system shall run the abnormal-ending routine.

REQ-F-009: [Event-driven] When an update request (`'U'`) is processed, the system shall set the description to the request's transaction description only on the transaction type data store row whose type code equals the request's transaction type.

REQ-F-010: [Unwanted] If no row in the transaction type data store has a type code equal to the update request's transaction type, then the system shall run the abnormal-ending routine.

REQ-F-011: [Unwanted] If a database error occurs while processing an update request against the transaction type data store, then the system shall run the abnormal-ending routine.

REQ-F-012: [Event-driven] When a delete request (`'D'`) is processed, the system shall remove the row from the transaction type data store whose type code equals the request's transaction type.

REQ-F-013: [Unwanted] If no row in the transaction type data store has a type code equal to the delete request's transaction type, then the system shall run the abnormal-ending routine.

REQ-F-014: [Unwanted] If a database error occurs while processing a delete request against the transaction type data store, then the system shall run the abnormal-ending routine.


### Non-Functional Requirements

REQ-N-001: [State-driven] While the transaction type maintenance run is executing, the system shall open the maintenance requests file with shared read access, so that other jobs may read the file during the run.


### Open Questions

OQ-001: Comment records (`'*'`) are recognized, but their handling is not described. Confirm whether they are simply skipped or whether any logging or counting is required. — Owner: business analyst

OQ-002: The effect of the abnormal-ending routine on the run is not stated by the rules. Open points are whether remaining requests are still processed and whether changes already applied in the run are kept or rolled back. Supplementary documentation indicates the routine sets completion code 4; this needs confirmation. — Owner: batch operations / technical lead

OQ-003: Handling of a successful add (for example confirmation output or counts) is not described. Behaviour when an add request's type code already exists is also not described beyond "database error". — Owner: business analyst

OQ-004: The legacy run targets database subsystem `DAZ1` under application plan `CARDDEMO`. Confirm the equivalent target environment and access binding in the modernized system. — Owner: infrastructure team


---


## 2. Transaction Type List Entry and Navigation
As an operator, I want the transaction type list to start in a predictable state and to let me leave it or open the add/update function so that I can move between transaction type maintenance functions.

### Requirements

REQ-F-015: [Event-driven] When the operator presses F3, the system shall transfer control to the designated destination function with the application context and end the list interaction.

REQ-F-016: [Event-driven] When the operator presses F2 and the originating function is the transaction type list function itself (COTRTLIC), the system shall transfer control to the transaction type add/update function (COTRTUPC) with the application context and end the list interaction.

REQ-F-017: [Event-driven] When the list is entered for the first time from a function other than the transaction type list function (COTRTLIC), or when F3 is pressed while the originating transaction is the transaction type add/update transaction (CTTU), the system shall discard the previous listing state, treat the request as Enter, and restart the list at the first page with the last page marked as not shown.

REQ-F-018: [Event-driven] When there is no input error and either F3 was pressed or the list is re-entered from a function other than the transaction type list function (COTRTLIC), the system shall clear all shared, listing and work state, set the origin to the transaction type list function, set first entry, first page and last page not shown, then read the list forward from the first type code of the page and display it.


### Open Questions

OQ-005: The destination function reached on F3 is taken from the application context and is not named by any rule; which function(s) the modernized system should return to must be confirmed. — Owner: product owner


---


## 3. List Input Capture and Validation
As an operator, I want my filters and row actions validated before anything is applied so that only a single, well-formed action against an existing transaction type proceeds.

### Requirements

REQ-F-019: [Event-driven] When the operator submits the transaction type list screen, the system shall capture the type code filter, the description filter, and the action code and type code for each of the 7 rows, treating a row description entered as '*' or blank as not supplied and capturing any other row description trimmed.

REQ-F-020: [Event-driven] When the type code filter is empty, spaces or zeros, the system shall treat the type filter as not supplied, set the type filter value to zeros, and skip the numeric check.

REQ-F-021: [Event-driven] When a type code filter is supplied and is numeric, the system shall use it as the type filter and mark the type filter valid.

REQ-F-022: [Unwanted] If a supplied type code filter is not numeric, then the system shall mark the input in error, mark the type filter invalid, protect row selections, and set the message 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'.

REQ-F-023: [Event-driven] When the entered type filter differs from the previous type filter (treating a blank entry as equal to a previous filter of zeros, empty or spaces), the system shall clear the paging state and mark the type filter as changed; otherwise it shall mark the type filter unchanged.

REQ-F-024: [Event-driven] When the operator submits a description filter, the system shall treat an empty or blank value as not supplied, and otherwise mark the description filter valid and build a contains-match search pattern consisting of the trimmed text surrounded by '%' wildcards.

REQ-F-025: [Event-driven] When the entered description filter differs from the previous description filter (treating a blank entry as equal to a previous filter that was empty or spaces), the system shall clear the paging state and mark the description filter as changed; otherwise it shall mark the description filter unchanged.

REQ-F-026: [Event-driven] When neither the type filter nor the description filter is valid, the system shall skip the check that the filters match existing records.

REQ-F-027: [Event-driven] When at least one filter is valid, the system shall count the transaction types in the transaction type data store (CARDDEMO.TRANSACTION_TYPE) whose type equals the type filter (when the type filter is valid) and whose description is LIKE the description pattern (when the description filter is valid).

REQ-F-028: [Unwanted] If counting matching transaction types fails, then the system shall mark the input in error and set the message 'Error reading TRANSACTION_TYPE table ' formatted with the database error.

REQ-F-029: [Unwanted] If the count of transaction types matching the filters is 0, then the system shall mark the input in error, mark each valid filter invalid, protect row selections, and set the message 'No Records found for these filter conditions'.

REQ-F-030: [Event-driven] When row actions are evaluated, the system shall reset the action counters to zero and, if the type filter or the description filter changed, discard all row selections and skip selection validation.

REQ-F-031: [Event-driven] When the row action codes are submitted with unchanged filters, the system shall count blank rows, delete ('D') rows and update ('U') rows, compute total actions as 7 minus blank rows, and compute valid actions as deletes plus updates.

REQ-F-032: [Event-driven] When the row action codes are examined from row 7 down to row 1, the system shall make each row with 'D' or 'U' the selected row, flag that row in error as a bad selection if 2 to 7 actions were requested, edit the description of a 'U' row, and skip blank rows.

REQ-F-033: [Unwanted] If a row action code is other than 'D', 'U' or blank, then the system shall mark the input in error, flag the row, and set the message 'Action code selected is invalid'.

REQ-F-034: [Unwanted] If between 2 and 7 row actions are requested, then the system shall mark the input in error and set the message 'Please select only 1 action'.

REQ-F-035: [Event-driven] When the selected row differs from the row selected on the previous interaction, the system shall mark the row selection as changed; otherwise it shall mark the row selection unchanged.

REQ-F-036: [Event-driven] When a row is marked for update and its entered description equals the stored description shown on the page, ignoring case and surrounding spaces and with equal trimmed length, the system shall set the message 'No change detected with respect to database values.' and perform no further description edits.

REQ-F-037: [Event-driven] When a row is marked for update and its entered description differs from the stored description, the system shall record that changes have occurred and validate the description as a required alphanumeric field named 'Transaction Desc' over its 50-character length, keeping the result as the row's description validity for highlighting a blank or invalid description.

REQ-F-038: [Unwanted] If a required text field is empty, spaces or zero length after trimming, then the system shall mark the input in error, flag the field as blank, and set the message '<field name> must be supplied.' when no other message is already set.

REQ-F-039: [Unwanted] If a required text field contains any character other than uppercase letters, lowercase letters, digits and spaces, then the system shall mark the input in error, flag the field invalid, and set the message '<field name> can have numbers or alphabets only.' when no other message is already set.

REQ-F-040: [Event-driven] When the submitted screen input contains an error, the system shall set the origin to the transaction type list function (COTRTLIC), re-read the current page forward from its first type code only when neither the type filter nor the description filter is invalid, and redisplay the screen with the error, ending processing for the request.


### Open Questions

OQ-006: The type code filter error message states the filter must be a 2 digit number, but the rule only checks that the value is numeric; confirm whether the modernized system should also enforce a length of exactly 2 digits. — Owner: business analyst


---


## 4. Transaction Type List Retrieval and Paging
As an operator, I want to page forward and backward through filtered transaction types, 7 rows at a time, so that I can locate the type I want to maintain.

### Requirements

REQ-F-041: [State-driven] While a forward page of transaction types is being built, the system shall clear the page rows and retrieve the type code and description from the transaction type data store for codes at or above the start key in ascending type-code order, applying the type-code equality filter when the type filter is valid and the description LIKE filter when the description filter is valid.

REQ-F-042: [State-driven] While a forward page is being built, the system shall start the row counter at zero, preset the next-page indicator to 'Y', fetch one row per iteration until the read is told to stop, and then finish the retrieval.

REQ-F-043: [Unwanted] If the forward retrieval cannot be started, then the system shall abandon the page read and load no rows.

REQ-F-044: [Complex] While the forward page load is reading transaction types, when a row is retrieved successfully, the system shall increment the row counter, store the fetched type code and description in that screen row, and, for the first row of the page, set the page number to 1 only if it is still 0.

REQ-F-045: [Complex] While the page holds the maximum of 7 rows, when a look-ahead read finds another transaction type, the system shall stop loading the page and mark that a next page exists ('Y').

REQ-F-046: [Complex] While the page holds the maximum of 7 rows, when the look-ahead read finds no further transaction types, the system shall mark that no next page exists and, if the operator pressed page down (F8) and no message is yet set, set the message 'No more pages for these search conditions'.

REQ-F-047: [Unwanted] If no more matching transaction types remain before the page is full, then the system shall stop the read, mark that no next page exists, and set the message 'No more pages for these search conditions' when the operator pressed page down (F8) and no message is yet set.

REQ-F-048: [Unwanted] If no more matching transaction types remain while on page 1 and zero rows were loaded, then the system shall set the message 'No records found for this search condition.'.

REQ-F-049: [State-driven] While previous-page retrieval is active, the system shall clear all page rows, set the row position to 7, mark that a next page exists, and retrieve type codes and descriptions from the transaction type data store strictly below the start key in descending type-code order, applying the type-code filter when the type filter is valid and the description LIKE filter when the description filter is valid.

REQ-F-050: [State-driven] While previous-page retrieval is active, the system shall place each retrieved row at the current row position starting at row 7 and moving upward, stop when the position reaches 0 or no records remain so that the page displays in ascending order, and then finish the retrieval.

REQ-F-051: [Event-driven] When F8 is pressed with no input errors and a next page exists, the system shall set the start key to the last type code of the current page, add one to the page number, load the next rows forward, clear all row selections, and display the screen.

REQ-F-052: [Event-driven] When F7 is pressed with no input errors and the list is not on the first page, the system shall set the start key to the first type code of the current page, subtract one from the page number, load the preceding rows backward, clear all row selections, and display the screen.

REQ-F-053: [Event-driven] When F7 is pressed with no input errors while page 1 is displayed, the system shall reload the list forward from the first type code of the page and display the screen without paging back.

REQ-F-054: [Event-driven] When page up (F7) is requested while on page 1 and no earlier message case applies, the system shall set the return message to 'No previous pages to display'.

REQ-F-055: [Event-driven] When page down (F8) is requested, no next page exists, the last page was already shown, and no earlier message case applies, the system shall set the return message to 'No more pages to display'.

REQ-F-056: [Event-driven] When page down (F8) is requested, no next page exists, the last page was not previously shown, no earlier message case applies, and no informational message is yet set, the system shall set the informational message to 'Type U to update, D to delete any record'.

REQ-F-057: [Event-driven] When a request matches none of the specific paging or maintenance cases, such as Enter with no row actions marked, the system shall load the list forward from the first type code of the current page and display the screen.


---


## 5. Transaction Type Update and Deletion with Confirmation
As an operator, I want to update a transaction type's description or delete a transaction type only after an explicit F10 confirmation so that reference data is not changed by accident.

### Requirements

REQ-F-058: [Event-driven] When Enter is pressed with at least one row marked for delete, the system shall reload the page from its first type code (skipping the reload if a filter was rejected) and display the screen with the delete awaiting F10 confirmation, without deleting anything.

REQ-F-059: [Event-driven] When Enter is pressed with at least one row marked for update, the system shall reload the page from its first type code (skipping the reload if a filter was rejected) and display the screen with the update awaiting F10 confirmation, without changing anything.

REQ-F-060: [Event-driven] When Enter is pressed with at least one delete requested, exactly one action selected and exactly one valid action, and no completion or filter-error message applies, the system shall set the informational message to 'Delete HIGHLIGHTED row ? Press F10 to confirm' when no informational message is yet set and neither filter changed; otherwise it shall leave the message as it is.

REQ-F-061: [Event-driven] When Enter is pressed with at least one update requested, exactly one action selected and exactly one valid action, and no earlier message case applies, the system shall set the informational message to 'Update HIGHLIGHTED row. Press F10 to save' when no informational message is yet set and neither filter changed; otherwise it shall leave the message as it is.

REQ-F-062: [Unwanted] If F10 is pressed while no delete or update is pending ('Y'), or the type filter, the description filter, or the row selection changed, then the system shall treat F10 as Enter so that no delete or update is applied.

REQ-F-063: [Event-driven] When F10 confirms a pending update, the system shall set the description in the transaction type data store, for the row whose type equals the selected row's type code, to the operator's entered description for that row with surrounding spaces removed, and mark the update as succeeded.

REQ-F-064: [Event-driven] When a confirmed update succeeds, the system shall set the update-completed indicator to 'Y', reload the page from its first type code, display it, and continue to the final error check.

REQ-F-065: [Unwanted] If the selected transaction type no longer exists when its description is saved, then the system shall keep the update pending ('Y') and, when no message is already set, report 'Record not found. Deleted by others ? ' to the operator, ending update processing.

REQ-F-066: [Event-driven] When F10 confirms a pending delete on the transaction type list function (COTRTLIC), the system shall delete the row with the selected type code from the transaction type data store, record the deletion as done ('Y') if it succeeded or as not done otherwise, and display the screen.

REQ-F-067: [Unwanted] If the delete is refused because dependent child records still reference the transaction type, then the system shall keep the delete pending ('Y') and set the message 'Please delete associated child records first:' formatted with the database error.

REQ-F-068: [Unwanted] If the delete fails for any reason other than dependent child records, then the system shall set the message 'Delete failed with message:' formatted with the database error.

REQ-F-069: [Complex] While a row is selected for update ('U') as the single valid action and its description was changed, when the edited description is not blank, the system shall display the operator's entered description in the row's description field instead of the stored value.

REQ-F-070: [Event-driven] When a row is selected for update as the single valid action but its description was not changed, or an occupied row is not a valid single update selection, the system shall display the stored transaction type description from the retrieved page in the row's description field.


### Non-Functional Requirements

REQ-N-002: [Event-driven] When the description update of the selected transaction type succeeds, the system shall commit the change before marking the update as succeeded.


### Open Questions

OQ-007: The rules state that a successful description update is committed, but no rule states commit or rollback behavior for a confirmed delete or for a failed update/delete; transaction boundaries for these outcomes must be confirmed. — Owner: data architect


---


## 6. Transaction Type List Messaging
As an operator, I want clear informational and error messages after each interaction so that I know the outcome of my action and what to do next.

### Requirements

REQ-F-071: [Event-driven] When the list screen is prepared and the selected transaction type row has just been deleted ('Y'), the system shall set the informational message to 'HIGHLIGHTED row deleted.Hit Enter to continue', taking precedence over every other message choice.

REQ-F-072: [Event-driven] When no deletion has just completed and the selected row was just updated ('Y'), the system shall set the informational message to 'HIGHLIGHTED row was updated'.

REQ-F-073: [Event-driven] When no delete or update has just completed and the type code filter or the description filter is invalid ('0'), the system shall choose no informational prompt so that the filter error message prepared during validation is shown.

REQ-F-074: [Event-driven] When no earlier message case applies and either the informational message is empty or a next page exists ('Y'), the system shall set the informational message to 'Type U to update, D to delete any record'.

REQ-F-075: [Event-driven] When no message case applies, the system shall clear the informational message.

REQ-F-076: [Ubiquitous] The system shall, after message selection in every case, place the accumulated return message holding any paging, validation or database error text in the screen's error message field.


---


## 7. Transaction Type List Navigation and Filter/Selection Validation
As an operator maintaining transaction type reference data, I want the transaction type list to restart cleanly, validate my filters and row selections, and let me navigate to the add/update function or back to the caller, so that only valid list requests and row actions are processed.

### Requirements

REQ-F-077: [Event-driven] When the transaction type list function is freshly entered from a different function, the system shall discard the prior screen context and process the request as a fresh Enter.

REQ-F-078: [Event-driven] When PF3 is pressed and the calling transaction is the transaction type add/update transaction, the system shall discard the prior screen context and process the request as a fresh Enter.

REQ-F-079: [Event-driven] When the operator presses PF3, the system shall transfer control to the destination function named in the application context, passing the application context, and end the current list interaction.

REQ-F-080: [Event-driven] When the operator presses PF2 and the origin function is the transaction type list function, the system shall transfer control to the transaction type add/update function, passing the application context, and end the current list interaction.

REQ-F-081: [State-driven] While screen rows 1 through 7 remain to be processed, the system shall copy each row's action selection into the row selection flags, clear the staged row description, and stage the trimmed entered description, treating an entered description of an asterisk ('*') or blank as not supplied so that the staged description stays empty.

REQ-F-083: [Unwanted] If a supplied type code filter is not numeric, then the system shall mark the type filter invalid, set the message 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', and end the type code edit.

REQ-F-084: [Event-driven] When a supplied type code filter is numeric, the system shall store the type code as the active type code filter and mark the type filter valid.

REQ-F-085: [Event-driven] When the description filter is empty or spaces, the system shall mark the description filter as not supplied and end the description filter edit.

REQ-F-086: [Event-driven] When a description filter is supplied, the system shall mark the description filter valid and build a contains-match search pattern of '%' plus the trimmed entered text plus '%', so that the list matches descriptions containing the entered text.

REQ-F-087: [Event-driven] When at least one of the type code filter or the description filter is valid, the system shall check how many transaction types match the filters; when neither filter is valid, the system shall end the cross-field filter edit without checking.

REQ-F-088: [Event-driven] When a valid filter is to be checked, the system shall count the rows in the transaction type data store (CARDDEMO.TRANSACTION_TYPE) whose type code equals the type code filter only when the type filter is valid and whose description matches the contains-match pattern only when the description filter is valid.

REQ-F-089: [Unwanted] If reading the transaction type data store to count matching transaction types fails and no message is already set, then the system shall record the action text 'Error reading TRANSACTION_TYPE table ' and build a diagnostic message.

REQ-F-090: [Event-driven] When the screen is submitted with neither the type filter nor the description filter changed, the system shall reset the action tallies to zero, count blank or empty row selections as no-action rows, delete ('D') selections as delete requests and update ('U') selections as update requests, and compute total actions requested as 7 minus the number of no-action rows.

REQ-F-091: [Complex] While rows are being examined from row 7 down to row 1, when a row carries a 'D' or 'U' selection or is blank, the system shall validate the row's new description for an update ('U') selection and accept a delete ('D') selection or blank row without further checks.

REQ-F-092: [Unwanted] If a row's action selection is not 'D', 'U', space or empty, then the system shall set the message 'Action code selected is invalid'.

REQ-F-093: [Unwanted] If between 2 and 7 rows carry an action selection, then the system shall set the message 'Please select only 1 action'.

REQ-F-094: [Unwanted] If an update is requested for a row and the newly entered description matches the previously displayed description, ignoring case and surrounding spaces and with equal trimmed length, then the system shall set the message 'No change detected with respect to database values.' and stop further description edits for that row.

REQ-F-095: [Unwanted] If an updated row description, checked as the field 'Transaction Desc' over its first 50 characters, is empty, all spaces, or zero length once trimmed, then the system shall set the message 'Transaction Desc must be supplied.' provided no earlier message is already set, and end the description check.

REQ-F-096: [Unwanted] If an updated row description contains any characters other than upper-case letters, lower-case letters, digits and spaces, then the system shall set the message 'Transaction Desc can have numbers or alphabets only.' provided no earlier message is already set, and end the check; otherwise the system shall accept the description.


### Open Questions

OQ-008: PF3 both restarts the list as a fresh Enter when the caller is the transaction type add/update transaction (REQ-F-002) and transfers control to the destination function (REQ-F-003); the precedence between these two PF3 behaviors is not stated. — Owner: business analyst

OQ-009: The outcome when the count of transaction types matching the active filters is zero is not stated by any rule; confirm whether a message must be shown and its wording. — Owner: business analyst

OQ-010: The content and display of the diagnostic message built on a transaction type data store read failure is not specified. — Owner: application architect


---


## 8. Transaction Type Update Input Validation and Error Notification
As a transaction type maintenance operator, I want my entered transaction type code and description captured, validated and checked against the current update state, with clear error messages when input or keys are invalid, so that only valid, confirmed changes proceed and I can restart a new search after finishing or cancelling work.

### Requirements

REQ-F-097: [Event-driven] When the operator presses cancel (PF12) while the change action is 'S', 'R' or 'X', or the change action is 'C', 'L', 'F', '7' or '6', or the change action is 'B' and the prior transaction type details are empty (low-values or spaces), the system shall treat the interaction as a first entry and set the change action to details-not-fetched so that the operator starts a new search.

REQ-F-098: [Event-driven] When the operator presses cancel (PF12) while the change action is 'N', '9' or 'S', the system shall proceed directly to deciding the next action without capturing or editing the screen input.

REQ-F-099: [Event-driven] When a request matches none of the recognized key and update-state combinations, the system shall capture and edit the entered screen input and then decide the next action.

REQ-F-100: [Event-driven] When the change action is 'E', 'K' or 'N' and no earlier action decision applies, the system shall take no further processing action so that the current transaction type details are presented again.

REQ-F-101: [Ubiquitous] The system shall accept only the following key and change-action combinations: exit (PF3) at any time; Enter unless the change action is '9'; PF4 while the change action is 'S' or '9'; PF5 while the change action is 'N', 'X', '9', '8', '7' or '6'; PF12 while the change action is 'N', 'S', 'X', '9' or 'R'.

REQ-F-102: [Unwanted] If the pressed key is not one of the combinations allowed for the current change action and no message is already set, then the system shall set the return message to 'Invalid key pressed'.

REQ-F-103: [Event-driven] When the change action is 'X', PF5 was not pressed, and the trimmed entered transaction type code equals the staged new code, the system shall skip staging the screen values and keep the previously staged values unchanged.

REQ-F-104: [Event-driven] When the entered transaction type code is '*' or blank, the system shall stage the new code as not supplied (low-values); otherwise the system shall stage the trimmed entered code.

REQ-F-105: [Event-driven] When the entered transaction type description is '*' or blank, the system shall stage the new description as not supplied (low-values); otherwise the system shall stage the trimmed entered description.

REQ-F-106: [Event-driven] When the change action is 'X', PF5 was pressed, and the trimmed entered transaction type code equals the staged new code, the system shall skip the remaining input edits and keep the change action at 'X' so the save of a new record can proceed.

REQ-F-107: [Event-driven] When the change action is 'X', PF5 was not pressed, and the trimmed entered transaction type code equals the staged new code, the system shall skip the remaining input edits and reset the change action to details-not-fetched.

REQ-F-108: [Event-driven] When the change action is neither 'R' nor 'N', the system shall edit the transaction type code; if the code validation result is blank ('B') or invalid ('0'), the system shall set the change action to details-not-fetched and stop editing.

REQ-F-109: [State-driven] While the change action is details-not-fetched after the transaction type code edit, the system shall stop further input editing.

REQ-F-110: [Event-driven] When the transaction type code is edited, the system shall validate it as a required, non-zero 2-character number under the field name 'Tran Type code' and, when valid, restage it as a 2-digit code with leading spaces replaced by zeros.

REQ-F-111: [Unwanted] If the transaction type code under edit is low-values, spaces, or empty after trimming over its edit length of 2, then the system shall mark the input in error, flag the code as blank ('B'), set the message 'Tran Type code must be supplied.' when no message is pending, and skip the remaining numeric checks.

REQ-F-112: [Unwanted] If a supplied transaction type code under edit is not a valid number, then the system shall mark the input in error, flag the code as not acceptable ('0'), set the message 'Tran Type code must be numeric.' when no message is pending, and skip the remaining checks.

REQ-F-113: [Unwanted] If a supplied numeric transaction type code evaluates to 0, then the system shall mark the input in error, flag the code as not acceptable ('0'), set the message 'Tran Type code must not be zero.' when no message is pending, and skip the remaining step.

REQ-F-114: [Event-driven] When the transaction type code is supplied, numeric and non-zero, the system shall mark the code as valid by setting the code validation flag to low-values.

REQ-F-115: [Event-driven] When the new transaction type code differs case-insensitively from the old code, or the trimmed new description differs case-insensitively in content or length from the trimmed old description, and no message is pending, the system shall record that a change has occurred; otherwise the system shall keep the default no-changes indication ('0').

REQ-F-116: [Event-driven] When no changes were found between the staged new details and the old details, or the change action is 'N' or 'C', the system shall end the input edit without validating the description.

REQ-F-117: [Event-driven] When the transaction type details were changed, the system shall set the change action to 'E' and validate the new description over 50 characters as required and alphanumeric.

REQ-F-118: [Event-driven] When the description validation of changed transaction type details produces no input error, the system shall set the change action to 'N' (changes valid, awaiting confirmation); when it produces an input error, the system shall keep the change action at 'E'.

REQ-F-119: [Unwanted] If text under alphanumeric edit is low-values, spaces, or empty after trimming over its edit length, or contains any characters other than upper-case letters, lower-case letters, digits and spaces, then the system shall raise an input error.


### Open Questions

OQ-011: The alphanumeric text edit raises an input error for a missing or non-alphanumeric description, but no rule states the message text shown to the operator for this failure; what message should be displayed? — Owner: business analyst

OQ-012: Change actions 'L' and 'F' are both described only as "changes failed"; what distinct business outcomes do they represent, and should they be distinguished in the modernized system? — Owner: business analyst


---


## 9. Transaction Type Search and Entry
As a reference data operator, I want to enter a transaction type code and have the matching record retrieved so that I can maintain an existing transaction type or add a missing one.

### Requirements

REQ-F-120: [Event-driven] When the PF3 key was not pressed and the maintenance function is entered fresh from the administration menu or from the transaction type list without re-entry, or is on first entry with details not fetched, the system shall clear the maintenance context, the work areas and the account id, show the empty search screen, and end the interaction.

REQ-F-121: [Event-driven] When PF12 is pressed while the maintenance status is 'S', 'R' or 'X', or the status is 'C', 'L', 'F', '7' or '6', or the status is 'B' with no original details (low-values or spaces), the system shall reset the interaction to first entry with the status set to details not fetched so that the operator is prompted for a new search key.

REQ-F-122: [Event-driven] When the maintenance function is entered fresh (first entry), the system shall set the informational message to 'Enter transaction type to be maintained', taking precedence over every state-based message.

REQ-F-123: [Complex] While the maintenance function is not on a fresh entry, when the maintenance status is details not fetched (low-values or spaces) or invalid search keys ('K'), the system shall set the informational message to 'Enter transaction type to be maintained'.

REQ-F-124: [Complex] While the maintenance function is not on a fresh entry and the details are not unfetched, invalid or not found, when the maintenance status is show details ('S'), or changes backed out ('B') with the previous transaction type code blank (low-values or spaces), the system shall set the informational message to 'Enter transaction type to be maintained'.

REQ-F-125: [Unwanted] If no earlier message condition applies and the informational message is empty (spaces or low-values), then the system shall default the informational message to 'Enter transaction type to be maintained'.

REQ-F-126: [Event-driven] When the screen is prepared on first entry, the system shall leave the transaction type code and description unpopulated; otherwise the system shall select the values to show from the maintenance status.

REQ-F-127: [Complex] While the function is being re-entered, when the maintenance status is details not fetched (low-values or spaces), the system shall show an empty transaction type code so that a search key can be entered.

REQ-F-128: [Event-driven] When details are not fetched or PF12 is pressed and the search key is valid, the system shall clear the message, look up the transaction type, and set the status to details shown ('S') when found or to not found ('X') when not found.

REQ-F-129: [Unwanted] If details are not fetched or PF12 is pressed and the search key is not valid while a delete awaits confirmation ('9'), then the system shall set the message 'Delete was cancelled' and return the status to details not fetched.

REQ-F-130: [Unwanted] If details are not fetched or PF12 is pressed and the search key is not valid while changes are unconfirmed ('N'), then the system shall set the message 'Update was cancelled' and set the status to backed out ('B').

REQ-F-131: [Unwanted] If details are not fetched or PF12 is pressed and the search key is not valid in any status other than '9' or 'N', then the system shall return the status to details not fetched.

REQ-F-132: [Event-driven] When a transaction type code is submitted for retrieval, the system shall clear the previously stored transaction type details and the informational message and retrieve the type code and description from the transaction type data store (CARDDEMO.TRANSACTION_TYPE) for the entered code. The system shall store the fetched details only when the search key was not marked unusable ('0').

REQ-F-133: [Event-driven] When the transaction type lookup finds a matching row, the system shall mark the transaction type as found ('1') and retain the fetched code and description text, limited to its stored length, as the previous transaction type details that serve as the baseline for comparing later edits.

REQ-F-134: [Unwanted] If the transaction type lookup finds no row for the entered code, then the system shall mark the search key as not usable ('0') and, when no message is already pending, set the return message to 'No record found for this key in database'.

REQ-F-135: [Event-driven] When the maintenance status is details not found ('X'), the system shall set the informational message to 'Press F05 to add. F12 to cancel'.


### Open Questions

OQ-013: When the transaction type lookup returns an error other than found or not found, no stated behavior defines the outcome for the operator. Should the modernized system define one? — Owner: business analyst


---


## 10. Adding a New Transaction Type
As a reference data operator, I want to add a transaction type when the searched code does not exist so that new types can be introduced into the reference data.

### Requirements

REQ-F-136: [Event-driven] When PF5 is pressed after the searched type code was not found ('X'), the system shall set the maintenance status to create new record ('R') and show the screen so that the operator can enter the new type's details.

REQ-F-137: [Event-driven] When none of the earlier decision cases matched and PF5 is pressed with a not-found type ('X'), the system shall set the status to creating a new record ('R'); when changes are validated but unconfirmed ('N'), the system shall keep the status unchanged so the details are shown again.

REQ-F-138: [Event-driven] When the maintenance status is create new record ('R'), the system shall set the informational message to 'Enter new transaction type details.'.

REQ-F-139: [Event-driven] When the transaction type to save does not yet exist in the transaction type data store, the system shall insert a new row with the type code and description taken from the prepared values.

REQ-F-140: [Unwanted] If the insert of a new transaction type fails, then the system shall set the return message to 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:' followed by the error code and text.


---


## 11. Key Handling
As a reference data operator, I want only keys meaningful in the current maintenance stage to be acted on so that I cannot trigger an action out of sequence.

### Requirements

REQ-F-141: [Ubiquitous] The system shall accept only these key/status combinations: PF3 at any time; Enter unless a delete awaits confirmation ('9'); PF4 while the status is 'S' or '9'; PF5 while the status is 'N', 'X', '9', '8', '7' or '6'; PF12 while the status is 'N', 'S', 'X', '9' or 'R'.

REQ-F-142: [Unwanted] If the pressed key is not one of the allowed combinations for the current maintenance status and no message is already set, then the system shall set the return message to 'Invalid key pressed'.

REQ-F-143: [Unwanted] If the invalid-key message has been set, then the system shall redisplay the screen with that message without performing any maintenance action.


---


## 12. Input Capture and Validation
As a reference data operator, I want my entries captured and validated so that only well-formed transaction type codes and descriptions are saved.

### Requirements

REQ-F-144: [Event-driven] When no special key/status combination applies, the system shall collect, stage and validate the entered transaction type data, decide the next status, and redisplay the screen.

REQ-F-145: [Event-driven] When the maintenance status is not found ('X'), PF5 was not pressed, and the trimmed entered code equals the staged new code, the system shall skip staging the screen values and keep the previously staged values unchanged.

REQ-F-146: [Event-driven] When the entered transaction type code or description is '*' or blank, the system shall stage that value as not supplied (low-values); otherwise the system shall stage the trimmed entered value.

REQ-F-147: [Event-driven] When the status is not found ('X') and the trimmed entered code equals the staged code, the system shall mark the search key valid, keep the status unchanged if PF5 was pressed or set it to details not fetched otherwise, and skip further validation checks.

REQ-F-148: [Unwanted] If the status is neither create new record ('R') nor changes unconfirmed ('N') and the entered type code is blank ('B'), then the system shall set the message 'No input received' when no other message is pending, set the status to details not fetched, and stop validation.

REQ-F-149: [Unwanted] If the status is neither 'R' nor 'N' and the entered type code is invalid ('0'), then the system shall set the status to details not fetched and stop validation; validation shall also stop when the status is details not fetched at that point.

REQ-F-150: [Event-driven] When the transaction type code is edited, the system shall validate it under the label 'Tran Type code' as a required, non-zero, 2-character number and copy the result to the search key validation flag. When the code is valid, the system shall restage it as a 2-digit code with leading spaces replaced by zeros.

REQ-F-151: [Unwanted] If the transaction type code under edit is low-values, spaces or empty after trimming over its edit length of 2, then the system shall mark the input in error, flag the code as blank ('B'), set the message '<field name> must be supplied.' if no message is pending, and skip the remaining numeric checks.

REQ-F-152: [Unwanted] If a supplied transaction type code is not a valid number, then the system shall mark the input in error, flag the code as not acceptable ('0'), set the message '<field name> must be numeric.' if no message is pending, and skip the remaining checks.

REQ-F-153: [Unwanted] If a supplied numeric transaction type code equals zero, then the system shall mark the input in error, set the validation flag to not-ok ('0'), and set the message '<field label> must not be zero.' when no other message is pending; a non-zero value shall be flagged valid.

REQ-F-154: [Event-driven] When the new and original transaction type values are compared, the system shall treat the data as unchanged when the new code equals the original code ignoring case, the trimmed new description equals the trimmed original description ignoring case, and both trimmed descriptions have the same length.

REQ-F-155: [Event-driven] When the compared values are unchanged and no message is pending, the system shall set the message 'No change detected with respect to values fetched.'; when they differ and no message is pending, the system shall record that a change has occurred.

REQ-F-156: [Event-driven] When the search key is accepted and no change was found or the status is 'N' or 'C', the system shall clear the description validation flags and end validation.

REQ-F-157: [Event-driven] When the search key is accepted and a change to the transaction type data is detected in any other status, the system shall set the status to changes not OK ('E'), validate the description as required alphanumeric text named 'Transaction Desc' with length 50, and set the status to changes validated awaiting confirmation ('N') if no input error results.

REQ-F-158: [Unwanted] If a required text field under validation is low-values, spaces or empty after trimming, then the system shall mark the input in error, flag it blank ('B'), and set the message '<field name> must be supplied.' when no message is pending.

REQ-F-159: [Unwanted] If a supplied required text field contains any character other than letters and digits, then the system shall mark the input in error, flag it invalid ('0'), and set the message '<field name> can have numbers or alphabets only.' when no message is pending; otherwise the field shall be flagged valid.

REQ-F-160: [Complex] While details are shown ('S'), when the input has no error, no 'No change detected with respect to values fetched.' message and no 'Invalid key pressed.' message, the system shall set the status to changes valid awaiting confirmation ('N'); otherwise the status shall remain unchanged.

REQ-F-161: [Event-driven] When none of the earlier decision cases matched and the status is changes not OK ('E') or invalid search keys ('K'), the system shall keep the status unchanged; when the status is backed out ('B'), the system shall set it to changes not OK ('E').

REQ-F-162: [Event-driven] When the maintenance status is backed out ('B') with a previous transaction type code present, or changes not OK ('E'), the system shall set the informational message to 'Update transaction type details shown.'.

REQ-F-163: [Event-driven] When the maintenance status is changes OK not confirmed ('N'), the system shall set the informational message to 'Changes validated.Press F5 to save'.


---


## 13. Saving Transaction Type Changes
As a reference data operator, I want validated changes saved only after I confirm them so that the transaction type data store is updated deliberately.

### Requirements

REQ-F-164: [Complex] While the transaction type changes are valid but not yet confirmed ('N') and no earlier key/status case matched, when the operator presses PF5, the system shall save the edited transaction type, redisplay the screen with the save outcome, and await the next interaction.

REQ-F-165: [Event-driven] When the operator confirms validated changes, the system shall use the staged code as the key and update the description in the transaction type data store to the trimmed new description, with the description length set to the length of the full new-description field.

REQ-F-166: [Event-driven] When the description update finds no row matching the type code, the system shall insert a new transaction type record instead.

REQ-F-167: [Unwanted] If the record to update is locked, then the system shall set the message 'Could not lock record for update' when no message is pending and set the status to lock error ('L').

REQ-F-168: [Unwanted] If the update returns any other database error, then the system shall set the message 'Error updating: TRANSACTION_TYPE Table. SQLCODE:' with the code and error text.

REQ-F-169: [Event-driven] When the update completes, the system shall set the status to update failed ('F') for the 'Update of record failed' message, to details shown ('S') for the changed-by-someone-else message, and to committed ('C') otherwise.

REQ-F-170: [Event-driven] When changes were committed ('C') and none of the earlier decision cases matched, the system shall set the status to details shown ('S').

REQ-F-171: [Event-driven] When the maintenance status is changes okayed and done ('C'), the system shall set the informational message to 'Changes committed to database'.

REQ-F-172: [Event-driven] When the maintenance status is lock error ('L') and no earlier message status applies, the system shall set the informational message to 'Changes unsuccessful'.

REQ-F-173: [Event-driven] When the maintenance status is update failed ('F') and no earlier message status applies, the system shall set the informational message to 'Changes unsuccessful'.


### Non-Functional Requirements

REQ-N-003: [Unwanted] If the transaction type record cannot be locked for update or was changed by another user, the system shall not commit the operator's change and shall report the outcome through status 'L' or 'S' respectively.


### Open Questions

OQ-014: The update outcome refers to an 'Update of record failed' message and a changed-by-someone-else message, but no stated behavior defines when these are produced or the exact changed-by-someone-else text. What detection and wording should apply? — Owner: business analyst

OQ-015: The saved description length is set to the length of the full new-description field rather than the trimmed text length. Is this intended? — Owner: data owner


---


## 14. Deleting a Transaction Type
As a reference data operator, I want to delete a transaction type only after confirming so that reference data is not removed accidentally.

### Requirements

REQ-F-174: [Event-driven] When PF4 is pressed while details are shown ('S'), the system shall set the status to awaiting delete confirmation ('9') and redisplay the details without deleting.

REQ-F-175: [Event-driven] When the maintenance status is confirm delete ('9'), the system shall set the informational message to 'Delete this record ? Press F4 to confirm'.

REQ-F-176: [Event-driven] When PF4 is pressed while a delete awaits confirmation ('9'), the system shall set the status to delete started ('8'), delete the transaction type, show the result, and end the interaction.

REQ-F-177: [Event-driven] When the operator confirms deletion, the system shall delete the row from the transaction type data store whose type code matches the original code and, on success, set the status to delete done ('7').

REQ-F-178: [Unwanted] If the delete fails because child records exist, then the system shall set the message 'Please delete associated child records first:' with the code and error text and leave the status unchanged.

REQ-F-179: [Unwanted] If the delete fails for any other reason, then the system shall set the status to delete failed ('6') and set the message 'Delete failed with message:' with the code and error text.

REQ-F-180: [Event-driven] When the maintenance status is delete done ('7'), the system shall set the informational message to 'Delete successful.'.

REQ-F-181: [Event-driven] When the maintenance status is delete failed ('6'), the system shall set the informational message to 'Changes unsuccessful'.


### Open Questions

OQ-016: When the delete is blocked by child records, the status is left unchanged (delete started '8'), and the next action available to the operator is not stated. What should the operator see and be able to do next? — Owner: business analyst


---


## 15. Cancelling Pending Work
As a reference data operator, I want to cancel a pending change or delete so that I can abandon work without affecting stored data.

### Requirements

REQ-F-182: [Event-driven] When PF12 is pressed while the status is 'N', '9' or 'S', the system shall mark the transaction type as found, decide the cancellation outcome, and redisplay the screen.


---


## 16. Screen Value Display
As a reference data operator, I want the screen to show either stored or entered values appropriate to the maintenance stage so that I always see the relevant data.

### Requirements

REQ-F-183: [Complex] While the function is being re-entered, when the maintenance status is 'S', '9', '6', '7' or 'B', the system shall clear the non-key validation indicators and show the previously stored transaction type code and description.

REQ-F-184: [Complex] While the function is being re-entered, when the maintenance status is 'E', 'N', 'L', 'F', 'X', 'K', 'R' or 'C', the system shall show the newly entered transaction type code and description.

REQ-F-185: [Complex] While the function is being re-entered, when the maintenance status is none of the explicitly handled statuses (for example delete started '8'), the system shall clear the non-key validation indicators and show the previously stored transaction type code and description.


### Open Questions

OQ-017: Behavior when the maintenance status combination is not one the function expects is not defined by any stated rule. Should the modernized system terminate with a diagnostic or recover to the search screen? — Owner: business analyst


---


## 17. Transaction Type Reference Data Creation
As a batch operations team, I want the transaction type reference database created and loaded with its transaction types and categories so that a populated transaction type catalogue exists, keyed by type code, with every category tied to an existing type.

**Category:** setup
**Purpose:** Creates the transaction type reference database, its storage areas and its two tables, grants access to them, and loads the initial transaction types and transaction type categories.
**Migration relevance:** Defines the initial structure, integrity constraints, access rights and reference data state of the transaction type catalogue.

### Requirements

REQ-F-186: [Ubiquitous] Under the SQL authority `SYSADM`, the system shall create the database `CARDDEMO` with the storage areas `CARDSPC1` and `CARDSTTC`.

REQ-F-187: [Ubiquitous] The system shall create the transaction type data store (`CARDDEMO.TRANSACTION_TYPE`) uniquely keyed on a 2-character type code and holding a description of up to 50 characters.

REQ-F-188: [Ubiquitous] The system shall create the type category data store (`CARDDEMO.TRANSACTION_TYPE_CATEGORY`) uniquely keyed on the type code plus a 4-character category and holding category text of up to 50 characters.

REQ-F-189: [Ubiquitous] The system shall require every type code in the type category data store to match an existing type code in the transaction type data store.

REQ-F-190: [Unwanted] If a deletion targets a transaction type in the transaction type data store that still has categories in the type category data store, then the system shall block the deletion.

REQ-F-191: [Ubiquitous] The system shall grant to the public database administration rights on the database, use of both storage areas `CARDSPC1` and `CARDSTTC`, and read, insert, update and delete rights on both the transaction type data store and the type category data store.

REQ-F-192: [Event-driven] When the transaction type database has been created, the system shall insert and commit the following type codes with descriptions into the transaction type data store: '01' PURCHASE; '02' PAYMENT; '03' CREDIT; '04' AUTHORIZATION; '05' REFUND; '06' REVERAL; '07' ADJUSTMENT.

REQ-F-193: [Ubiquitous] The system shall perform the transaction type load into the transaction type data store regardless of the completion codes with which earlier steps of the job ended.

REQ-F-194: [Event-driven] When every earlier step of the job that ran ended with return code 0, the system shall insert and commit the following eighteen type code, category and description rows into the type category data store: '01' '0001' REGULAR SALES DRAFT; '01' '0002' REGULAR CASH ADVANCE; '01' '0003' CONVENIENCE CHECK DEBIT; '01' '0004' ATM CASH ADVANCE; '01' '0005' INTEREST AMOUNT; '02' '0001' CASH PAYMENT; '02' '0002' ELECTRONIC PAYMENT; '02' '0003' CHECK PAYMENT; '03' '0001' CREDIT TO ACCOUNT; '03' '0002' CREDIT TO PURCHASE BALANCE; '03' '0003' CREDIT TO CASH BALANCE; '04' '0001' ZERO DOLLAR AUTHORIZATION; '04' '0002' ONLINE PURCHASE AUTHORIZATION; '04' '0003' TRAVEL BOOKING AUTHORIZATION; '05' '0001' REFUND CREDIT; '06' '0001' FRAUD REVERSAL; '06' '0002' NON FRAUD REVERSAL; '07' '0001' SALES DRAFT CREDIT ADJUSTMENT.

REQ-F-195: [Unwanted] If any earlier step of the job ended with a return code other than 0, then the system shall skip the load of transaction type categories into the type category data store.


### Open Questions

OQ-018: The description for type code '06' is stored as 'REVERAL'; should the modernized system preserve this value verbatim or correct it to 'REVERSAL' (the categories under '06' are FRAUD REVERSAL and NON FRAUD REVERSAL)? — Owner: business reference data owner

OQ-019: The transaction type load runs regardless of earlier step outcomes, including when database creation did not complete cleanly, while the category load is gated on all earlier steps ending with return code 0; is this asymmetry intended, or should the type load also be gated on successful database creation? — Owner: batch operations team

OQ-020: Public is granted database administration rights and read, insert, update and delete rights on both tables; should the modernized system retain public access or restrict these rights to specific roles? — Owner: security team


---


## 18. Transaction Reference Data Backup
As a batch operations team, I want the current transaction type, transaction category and disclosure group reference data copied into the first generation of each one's backup history, so that each reference file has a baseline backup for later history retention.

**Category:** setup
**Purpose:** Creates the first backup generation for three reference files: transaction types, transaction categories and disclosure groups. Each copy runs only when every earlier step of the job ended with return code 0.
**Migration relevance:** Defines the initial backup baseline state for the three reference files.

### Requirements

REQ-F-196: [Event-driven] When every earlier step of the job has ended with return code 0, the system shall copy the transaction type file (`AWS.M2.CARDDEMO.TRANTYPE.PS`) into a new generation of the transaction type backup file (`AWS.M2.CARDDEMO.TRANTYPE.BKUP`), and the new generation shall be retained as a backup generation when the copy ends.

REQ-F-197: [Unwanted] If any earlier step of the job ended with a return code other than 0, then the system shall skip the copy of the transaction type file and shall not create a new generation of the transaction type backup file.

REQ-F-198: [Event-driven] When every earlier step of the job has ended with return code 0, the system shall copy the transaction category file (`AWS.M2.CARDDEMO.TRANCATG.PS`) into a new generation of the transaction category backup file (`AWS.M2.CARDDEMO.TRANCATG.PS.BKUP`), and the new generation shall be retained as a backup generation when the copy ends.

REQ-F-199: [Unwanted] If any earlier step of the job ended with a return code other than 0, then the system shall skip the copy of the transaction category file and shall not create a new generation of the transaction category backup file.

REQ-F-200: [Event-driven] When every earlier step of the job has ended with return code 0, the system shall copy the disclosure group file (`AWS.M2.CARDDEMO.DISCGRP.PS`) into a new generation of the disclosure group backup file (`AWS.M2.CARDDEMO.DISCGRP.BKUP`), and the new generation shall be retained as a backup generation when the copy ends.

REQ-F-201: [Unwanted] If any earlier step of the job ended with a return code other than 0, then the system shall skip the copy of the disclosure group file and shall not create a new generation of the disclosure group backup file.


### Non-Functional Requirements

REQ-N-004: [Ubiquitous] The system shall read the transaction type file, the transaction category file and the disclosure group file in shared mode during the backup copies, without requiring exclusive access to those source files.


### Open Questions

OQ-021: The steps that define each backup history are documented only as defining the backup history, and their definition statements are not available. The number of generations to retain and the expiry behaviour for each backup history are therefore not stated. What retention policy should apply to the transaction type, transaction category and disclosure group backup histories? — Owner: batch operations / data retention owner

OQ-022: The copy steps are gated on every earlier step ending with return code 0. Should the modernized job keep a single job-wide success gate? The alternative is to gate each reference file's copy only on the set-up of that file's own backup history. — Owner: batch operations team


---


## 19. Transaction Category Reference Data Loading
As a batch operations team, I want the transaction category reference data copied from its flat-file source into the keyed transaction category store so that the keyed store holds the transaction category reference data from the flat-file source.

### Requirements

REQ-F-202: [Ubiquitous] The system shall copy all transaction category records from the transaction category file (AWS.M2.CARDDEMO.TRANCATG.PS) into the keyed transaction category data store (AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS).

REQ-F-203: [Event-driven] When the transaction category load runs, the system shall write a processing report for the copy to the job's printed output.


### Non-Functional Requirements

REQ-N-005: [State-driven] While the transaction category load is reading the transaction category file, the system shall read it with shared access so that other readers can use it at the same time.

REQ-N-006: [State-driven] While the transaction category load is writing to the transaction category data store, the system shall hold the transaction category data store for exclusive use so that no other process can change it during the load.


### Open Questions

OQ-023: The rule does not state whether the transaction category data store is emptied before the load or whether loaded records are added to or replace existing contents; the intended handling of records already present in the store needs to be confirmed. — Owner: reference data owner

OQ-024: The rule does not state the expected outcome when the copy fails partway through or encounters a record whose key already exists in the transaction category data store, nor whether the load can be safely rerun. — Owner: batch operations team


---


## 20. Transaction Type Reference Data Extraction and Backup
As a batch operations team, I want the previous transaction type and transaction category reference files kept as backup versions and then rebuilt from the transaction type and type category data stores, so that downstream processing receives fresh, ordered reference files and the prior versions remain available.

**Category:** migrate
**Restart/Recovery:** Each backup writes a new backup version, and each extract writes a new reference file. A new reference file is kept only when its extract succeeds and is removed when its extract fails. Later steps are skipped when earlier steps do not complete with the required return codes.

### Requirements

REQ-F-204: [Ubiquitous] As the first step of the job, before the reference data is refreshed, the system shall copy the previous transaction type file (AWS.M2.CARDDEMO.TRANTYPE.PS) into a new, retained version of the transaction type backup file (AWS.M2.CARDDEMO.TRANTYPE.BKUP).

REQ-F-205: [Event-driven] When every earlier step, including the transaction type backup, has ended with return code 0, the system shall copy the previous transaction category file (AWS.M2.CARDDEMO.TRANCATG.PS) into a new, retained version of the transaction category backup file (AWS.M2.CARDDEMO.TRANCATG.PS.BKUP).

REQ-F-206: [Unwanted] If the transaction type backup ends with any return code other than 0, then the system shall bypass the transaction category backup.

REQ-F-207: [Event-driven] When every earlier step, including the removal of the previous files, has ended with return code 0, the system shall run the database unload with parameter 'SQL' to read the transaction type data store (CARDDEMO.TRANSACTION_TYPE) ordered by type code and write a new transaction type file with one record per transaction type. Each record shall contain the type code, then the description padded to 50 characters, then eight '0' characters.

REQ-F-208: [Event-driven] When the transaction type extract completes successfully, the system shall retain the new transaction type file.

REQ-F-209: [Unwanted] If the transaction type extract fails, then the system shall delete the new transaction type file.

REQ-F-210: [Event-driven] When no earlier step has ended with a return code above 4, the system shall run the database unload with parameter 'SQL' to read the type category data store (CARDDEMO.TRANSACTION_TYPE_CATEGORY) ordered by type code and then by category, and write a new transaction category file with one record per category. Each record shall contain the type code, then the category, then the category description padded to 50 characters, then four '0' characters.

REQ-F-211: [Unwanted] If any earlier step has ended with a return code above 4, then the system shall skip the transaction category extract.

REQ-F-212: [Event-driven] When the transaction category extract completes successfully, the system shall retain the new transaction category file.

REQ-F-213: [Unwanted] If the transaction category extract fails, then the system shall delete the new transaction category file.


### Non-Functional Requirements

REQ-N-007: [Ubiquitous] The system shall read the previous transaction type file and the previous transaction category file in shared mode while creating their backup versions.

REQ-N-008: [Ubiquitous] The system shall make each new reference file produced by an extract either complete and retained on success, or deleted on failure.


### Open Questions

OQ-025: The transaction category extract runs when no earlier step ended with a return code above 4. The transaction type extract and the transaction category backup require return code 0 from every earlier step. Should the category extract use the same return code 0 condition, or is the less strict threshold intended? — Owner: batch operations / reference data owner

OQ-026: The transaction type extract's run condition refers to a step that removes the previous files. No rule describes that removal step, including which files it removes and how it behaves when a file is absent. What behavior is required for the removal step? — Owner: batch operations

OQ-027: The comment on the category extract step calls it the transaction type table extract. The job header comment describes the whole job as a database unload. Should these labels be corrected, or do they reflect a different intended scope? — Owner: application team


---


## 21. Transaction Type Reference Data Load
As a batch operations team, I want the transaction type reference data loaded from its flat file into the keyed transaction type master so that downstream processing can look up transaction type records by key.

### Requirements

REQ-F-214: [Event-driven] When the transaction type reference load executes, the system shall copy every record of the transaction type file (TRANTYPE) into the transaction type data store (TTYPVSAM).

REQ-F-215: [Ubiquitous] The system shall load the transaction type records into a transaction type data store that already exists at the time of the load.

REQ-F-216: [Event-driven] When the transaction type reference load completes, the system shall leave the transaction type data store populated with the transaction type file's records and available for keyed lookup by downstream processing.


### Non-Functional Requirements

REQ-N-009: [State-driven] While the transaction type reference load is reading the transaction type file, the system shall access the file in shared mode so that other jobs may read it at the same time.

REQ-N-010: [State-driven] While the transaction type reference load is running, the system shall hold the transaction type data store for exclusive use until the load completes.


### Open Questions

OQ-028: The load copies records into an already-existing transaction type data store, but no rule states whether records already present in the store are replaced, retained, or cause the load to fail when a key from the transaction type file already exists. What is the intended behavior for duplicate or pre-existing keys? — Owner: reference data owner

OQ-029: No rule states the expected behavior if the transaction type data store does not exist or is unavailable for exclusive use when the load starts. Should the load fail, wait, or create the store? — Owner: batch operations team

OQ-030: The same name ("Transaction type file") is assigned to both the sequential source and the keyed master. Which canonical name should be used for each in the modernized system? — Owner: data architecture team


---



## Job Dependencies

Batch processing schedules and execution dependencies (source: Control-M).

### WEEKLY-TransactionTypesDBRefresh

**Schedule:** Weekly, completes by 23:00
**Recovery:** RERUN

| Step | Job |
|------|-----|
| 1 | MNTTRDB2 |
| 2 | TRANEXTR |

### Cross-Schedule Dependencies

- WEEKLY-TransactionTypesDBRefresh/MNTTRDB2 → WEEKLY-DisclosureGroupsRefresh/CLOSEFIL




## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
