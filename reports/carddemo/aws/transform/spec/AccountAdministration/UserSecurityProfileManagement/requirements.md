# User Security Profile Management — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Session Sign-Off
As an application user, I want to receive a farewell message and have my session ended when I press the exit key on returning to the sign-on function, so that I can leave the application cleanly.

### Requirements

REQ-F-001: [Complex] While the sign-on function is re-entered with session data from a previous interaction (session context length is not 0), when the user presses the exit key PF3, the system shall set the message text to the thank-you message 'Thank you for using CardDemo application...', display it, and end the session.


### Open Questions

OQ-001: The rule notes that a first entry (session context length 0), the Enter key, and any other key are routed to processing outside this sign-off capability; the expected behavior for those cases must be confirmed against the sign-on requirements. — Owner: security team


---


## 2. User Sign-On Credential Validation
As an application user, I want my sign-on user ID and password checked for presence and verified against my stored security record so that only users with a matching security record and password can sign on.

### Requirements

REQ-F-002: [Event-driven] When the user submits the sign-on screen by pressing Enter, the system shall process the entered user ID and password credentials.

REQ-F-003: [Unwanted] If the user presses a key other than Enter or PF3 on the sign-on screen, then the system shall not process the request and shall redisplay the sign-on screen with the message 'Invalid key pressed. Please see below...'.

REQ-F-004: [Unwanted] If the entered user ID is blank or low-values, then the system shall flag a sign-on validation error, redisplay the sign-on screen with the message 'Please enter User ID ...', and direct the user to the user ID field.

REQ-F-005: [Unwanted] If a user ID was entered but the entered password is blank or low-values, then the system shall flag a sign-on validation error, redisplay the sign-on screen with the message 'Please enter Password ...', and direct the user to the password field.

REQ-F-006: [Event-driven] When both the user ID and password are present, the system shall convert the entered user ID to upper case and record it as both the sign-on user ID and the executing user of the session, and shall convert the entered password to upper case, so that credentials are compared case-insensitively.

REQ-F-007: [State-driven] While no sign-on validation error has been flagged, the system shall read the user security record from the user security file (USRSEC) keyed by the upper-cased user ID, retrieve the stored password, and use the outcome of the read to decide between the password check, user-not-found handling, and verification failure handling.

REQ-F-008: [Unwanted] If a sign-on validation error for a missing user ID or missing password has been flagged, then the system shall not read the user security file.

REQ-F-009: [Complex] While the user security record for the entered user ID was found, when the stored password does not match the entered upper-cased password, the system shall redisplay the sign-on screen with the message 'Wrong Password. Try again ...' and direct the user to the password field.

REQ-F-010: [Unwanted] If no user security record is found in the user security file for the entered user ID, then the system shall redisplay the sign-on screen with the message 'User not found. Try again ...' and direct the user to the user ID field.


### Open Questions

OQ-002: The user security record read can end in a verification failure other than user-not-found, but no rule states the message text or behavior for that outcome; what message and handling are required? — Owner: security team

OQ-003: When the stored password matches the entered password, processing continues outside this flow; what is the required post-sign-on outcome (destination and session data carried forward)? — Owner: business analyst

OQ-004: PF3 on the sign-on screen is recognized but its handling is outside this flow; what behavior is required for PF3? — Owner: business analyst

OQ-005: The stored password is compared directly to the upper-cased entered password; should the modernized system retain case-insensitive, directly compared passwords, or adopt a different credential verification approach? — Owner: security team


---


## 3. User Security List Navigation and Paging
As a security administrator, I want to browse the user security records ten at a time, starting from a chosen user ID and paging forward and backward, so that I can review security users and pick one for update or deletion.

### Requirements

REQ-F-011: [Event-driven] When the user list function is invoked, the system shall clear the error indicator, reset the end-of-users indicator, clear the displayed message, and take over any caller data that is present.

REQ-F-012: [Event-driven] When the user list function is invoked with caller data and the function is not being re-entered, the system shall mark the function as re-entered, clear the screen, build the first page as for Enter, and display the user list screen.

REQ-F-013: [Event-driven] When the user list function is re-entered, the system shall capture the operator's screen input and process Enter as selection handling followed by display of the first page from the requested user, PF7 as page backward, and PF8 as page forward.

REQ-F-014: [Unwanted] If the operator presses a key other than Enter, PF3, PF7 or PF8, then the system shall display the user list screen again with the message 'Invalid key pressed. Please see below...'.

REQ-F-015: [Event-driven] When a user row is selected with action code 'U', 'u', 'D' or 'd', the system shall transfer control to the destination function together with the selected user's data and end the user list interaction.

REQ-F-016: [Unwanted] If a selected user row carries an action code other than 'U', 'u', 'D' or 'd', then the system shall set the message 'Invalid selection. Valid values are U and D' and continue to display the user list page.

REQ-F-017: [Event-driven] When Enter processing reaches list building, the system shall start the list from the entered user ID, or from the lowest user ID when the user ID input is blank, reset the page number to 0, and build the next page forward.

REQ-F-018: [Event-driven] When Enter list building completes and no error occurred, the system shall clear the user ID input on the screen.

REQ-F-019: [Event-driven] When the operator presses PF7, the system shall set the browse key to the first user ID of the current page, or to the lowest user ID when that is blank, and set the next-page indicator to 'Y'.

REQ-F-020: [Event-driven] When the operator presses PF7 and the current page number is greater than 1, the system shall build the previous page by browsing backward from the first user ID of the current page.

REQ-F-021: [Unwanted] If the operator presses PF7 while the current page number is 1 or lower, then the system shall perform no backward paging and display the message 'You are already at the top of the page...' while retaining the currently displayed list.

REQ-F-022: [Event-driven] When the operator presses PF8, the system shall set the browse key to the last user ID of the current page, or to the highest possible user ID when that is blank, and, if the next-page indicator is 'Y', build the next page.

REQ-F-023: [Unwanted] If the operator presses PF8 when the next-page indicator is not 'Y', then the system shall display the message 'You are already at the bottom of the page...' while retaining the currently displayed list.

REQ-F-024: [Event-driven] When the next page of users is requested, the system shall start a forward browse of the user security data store at the current user key, which is the user ID filter on Enter or the last user shown on PF8.

REQ-F-025: [Event-driven] When the forward browse starts and the key pressed is not Enter, PF7 or PF3, the system shall read and discard one record before filling the page so that the last user of the previous page is not shown twice.

REQ-F-026: [Unwanted] If the forward browse of the user security data store cannot be started, then the system shall build no further page content.

REQ-F-027: [State-driven] While fewer than ten rows have been filled, user records remain, and no lookup error has occurred, the system shall read the next user record and place its user ID, first name, last name and user type into the next list row, starting at row 1.

REQ-F-028: [Event-driven] When the forward page fill ends with records remaining and no error, the system shall add 1 to the page number and read one record ahead to determine whether another page exists.

REQ-F-029: [Event-driven] When the forward page fill ends because the records ran out or an error occurred, the system shall add 1 to the page number only if at least one user row was filled, and otherwise leave the page number unchanged.

REQ-F-030: [Event-driven] When the operator requests the previous page of users and the browse starts without raising the error indicator, the system shall position the backward browse of the user security data store at the first displayed user ID.

REQ-F-031: [Event-driven] When the backward browse is positioned and the key pressed is neither Enter nor PF8, the system shall read one record backwards first so that the previous page starts with the user before the one heading the current page.

REQ-F-032: [State-driven] While rows remain to fill, the top of the user security data store is not reached, and no error has occurred, the system shall read the previous user record, place it into the current row, and move up one row, starting at row 10, so that users appear in ascending user ID order on the screen.

REQ-F-033: [Complex] While the backward page fill ended with records remaining and no error and the next-page indicator is 'Y', when the look-ahead read of one more earlier user finds a record without error and the page number exceeds 1, the system shall decrease the page number by 1.

REQ-F-034: [Complex] While the backward page fill ended with records remaining and no error and the next-page indicator is 'Y', when the look-ahead read of one more earlier user finds no record, encounters an error, or the page number does not exceed 1, the system shall set the page number to 1.

REQ-F-035: [Event-driven] When a user record is read for row position 1, the system shall show the user's ID, first name, last name and user type in the first list row and save that user ID as the first user on the current page, used as the start key for paging backward.

REQ-F-036: [Event-driven] When a user record is read for row position 10, the system shall show the user's ID, first name, last name and user type in the tenth list row and save that user ID as the last user on the current page, used as the start key for paging forward.


### Open Questions

OQ-006: PF3 is recognised as a valid key on the user list, but its handling is not described by the available rules; what outcome should PF3 produce? — Owner: business analyst

OQ-007: The behavior on first entry when no caller data is present is not described by the available rules; what should the user list do in that case? — Owner: business analyst

OQ-008: The rules state that control passes to a destination function for action codes 'U'/'u' and 'D'/'d', but do not state how the destination is chosen for each action; which function receives update and which receives delete? — Owner: business analyst


---


## 4. User List Row Selection Capture
As a security administrator, I want the action I enter against a user row to be captured so that the chosen user can be routed for update or deletion.

### Requirements

REQ-F-037: [Event-driven] When the operator submits the user list or first enters it and the row 1 selection indicator is neither blank nor low-values, the system shall record the row 1 action code as the pending selection action and the row 1 user ID as the selected user, ignoring all later rows.

REQ-F-038: [Complex] While rows 1 to N-1 carry no selection entry, when the selection indicator of row N (for each N from 2 to 10) is neither blank nor low-values, the system shall record the row N action code as the pending selection action and the row N user ID as the selected user, examining no later row.

REQ-F-039: [Event-driven] When every selection indicator on rows 1 to 10 is blank or low-values, the system shall clear the pending selection action and the selected user so that no update or delete routing takes place and any selection carried over from a previous interaction is discarded.


---


## 5. New User Security Account Creation
As an administrator, I want to register a new application user by entering first name, last name, user ID, password and user type so that the user is added to the user security data store and I am told clearly whether the addition succeeded or why it was refused.

### Requirements

REQ-F-040: [Ubiquitous] When the administrator submits a new user, the system shall check the required fields one at a time in this order: first name; last name; user ID; password; user type.

REQ-F-041: [Unwanted] If the first name is blank or empty, then the system shall flag a validation error, display the message 'First Name can NOT be empty...' against the first-name field, redisplay the add-user form, and not add the user.

REQ-F-042: [Unwanted] If the first name is present and the last name is blank or empty, then the system shall flag a validation error, display the message 'Last Name can NOT be empty...' against the last-name field, redisplay the add-user form, and not add the user.

REQ-F-043: [Unwanted] If the first and last names are present and the user ID is blank or empty, then the system shall flag a validation error, display the message 'User ID can NOT be empty...' against the user-ID field, redisplay the add-user form, and not add the user.

REQ-F-044: [Unwanted] If the first name, last name and user ID are present and the password is blank or empty, then the system shall flag a validation error, display the message 'Password can NOT be empty...' against the password field, redisplay the add-user form, and not add the user.

REQ-F-045: [Unwanted] If the first name, last name, user ID and password are present and the user type is blank or empty, then the system shall flag a validation error, display the message 'User Type can NOT be empty...' against the user-type field, redisplay the add-user form, and not add the user.

REQ-F-046: [Event-driven] When first name, last name, user ID, password and user type are all entered and no validation error is flagged, the system shall build a user security record containing the entered user ID, first name, last name, password and user type and add it to the user security data store, keyed by user ID.

REQ-F-047: [Event-driven] When the new user record is stored successfully, the system shall clear the add-user form and display the confirmation message 'User ' followed by the user ID and ' has been added ...', leaving the form ready for another user to be entered.

REQ-F-048: [Unwanted] If the user ID being added already exists in the user security data store, then the system shall reject the addition without adding a user, display the message 'User ID already exist...' against the user-ID field, and redisplay the add-user form.


### Open Questions

OQ-009: The successful-addition confirmation is shown in green in the current system; should a distinct success visual treatment be mandated in the modernized interface, or is this a presentation choice? — Owner: UX / product owner

OQ-010: Validation currently stops at the first missing field and reports only that one; should the modernized system preserve this one-at-a-time reporting or report all missing required fields at once? — Owner: product owner

OQ-011: No rule states length or format limits for user ID, password, names or user type, nor which user type values are permitted; should the modernized system enforce any such constraints? — Owner: security team


---


## 6. User Security Profile Update
As a security administrator, I want to look up an existing user's security profile and update its first name, last name, password and user type so that user records in the user security data store (USRSEC) stay accurate.

### Requirements

REQ-F-049: [Complex] While the caller has passed context data and the function is not being re-entered, when the user update function is invoked for the first time, the system shall set the error indicator to 'N', set the user-modified indicator to 'N', blank the message text, clear the screen, and display the user update screen.

REQ-F-050: [Complex] While the user update function is being displayed for the first time, when a previously selected user ID was supplied by the caller (neither blank nor low-values), the system shall place that user ID in the user ID entry and perform the user lookup immediately before displaying the user update screen.

REQ-F-051: [Complex] While the user update function is being re-entered, when the operator presses Enter, the system shall look up the entered user and display its details.

REQ-F-052: [Complex] While the user update function is being re-entered, when the operator presses PF3, the system shall save the user updates and then return to the previous screen, ending the user update function.

REQ-F-053: [Complex] While the user update function is being re-entered, when the operator presses PF4, the system shall clear the screen.

REQ-F-054: [Complex] While the user update function is being re-entered, when the operator presses PF5, the system shall save the user updates and remain on the user update screen.

REQ-F-055: [Unwanted] If the operator presses a key other than Enter, PF3, PF4, PF5 or PF12, then the system shall redisplay the user update screen with the message 'Invalid key pressed. Please see below...' and perform no user lookup or update.

REQ-F-056: [Unwanted] If a user lookup is requested with a blank or low-values user ID, then the system shall set the error indicator to 'Y' and redisplay the screen with the message 'User ID can NOT be empty...'.

REQ-F-057: [Event-driven] When a user lookup is requested and the user ID passes validation, the system shall blank the first name, last name, password and user type entries and retrieve the user from the user security data store using the entered user ID as the key.

REQ-F-058: [Event-driven] When the user lookup finds the user record, the system shall retrieve the record for update, copy the stored first name, last name, password and user type into the screen entries, and display the screen for editing with the message 'Press PF5 key to save your updates ...' in neutral colour.

REQ-F-059: [Unwanted] If no user exists in the user security data store for the requested user ID during a lookup, then the system shall set the error indicator to 'Y' and redisplay the screen with the message 'User ID NOT found...'.

REQ-F-060: [Unwanted] If a save is requested with a blank or low-values user ID, then the system shall set the error indicator to 'Y' and redisplay the screen with the message 'User ID can NOT be empty...'.

REQ-F-061: [Unwanted] If a save is requested with the user ID present but a blank or low-values first name, then the system shall set the error indicator to 'Y' and redisplay the screen with the message 'First Name can NOT be empty...'.

REQ-F-062: [Unwanted] If a save is requested with the user ID and first name present but a blank or low-values last name, then the system shall set the error indicator to 'Y' and redisplay the screen with the message 'Last Name can NOT be empty...'.

REQ-F-063: [Unwanted] If a save is requested with the user ID, first name and last name present but a blank or low-values password, then the system shall set the error indicator to 'Y' and redisplay the screen with the message 'Password can NOT be empty...'.

REQ-F-064: [Unwanted] If a save is requested with all other fields present but a blank or low-values user type, then the system shall set the error indicator to 'Y' and redisplay the screen with the message 'User Type can NOT be empty...'.

REQ-F-065: [Event-driven] When a save request has all five fields (user ID, first name, last name, password, user type) filled, the system shall continue with change detection for the save.

REQ-F-066: [Event-driven] When a save request passes mandatory-field validation, the system shall retrieve the user by the entered user ID, compare each entered first name, last name, password and user type with the stored value, apply each differing value to the stored record, and set the user-modified indicator to 'Y' for any difference, leaving unchanged attributes at their stored values.

REQ-F-067: [Event-driven] When change detection completes for a valid save request and at least one attribute changed, the system shall rewrite the updated user record to the user security data store.

REQ-F-068: [Event-driven] When change detection completes for a valid save request and no attribute changed, the system shall redisplay the screen without saving and show the message 'Please modify to update ...' in red.

REQ-F-069: [Event-driven] When the modified user record is rewritten successfully, the system shall clear the message and show 'User ' + the user ID + ' has been updated ...' in green.

REQ-F-070: [Unwanted] If the user record is not found in the user security data store when saving, then the system shall redisplay the screen with the message 'User ID NOT found...'.


### Open Questions

OQ-012: PF12 is recognized as a valid key on re-entry, but its handling is not described; what business operation should PF12 perform? — Owner: business analyst

OQ-013: For PF3, it is not stated whether the return to the previous screen still occurs when the save fails mandatory-field validation, finds no changes, or the user is not found. What is the intended behavior? — Owner: business analyst

OQ-014: The function description mentions a failure message, but no rule defines the message text, colour or trigger for save or lookup failures other than "not found". What failure handling is required? — Owner: business analyst

OQ-015: The lookup retrieves the user record for update, but it is not stated how long any hold on the record should last between the lookup display and a later save, or how concurrent updates to the same user should be resolved. What concurrency behavior is required? — Owner: architecture team


---


## 7. User Security Record Deletion
As an administrator, I want to look up a user in the user security data store (USRSEC), review the user's name and type, and delete the user after confirming, so that users who should no longer have access can be removed.

### Requirements

REQ-F-071: [Ubiquitous] Each time the user deletion function runs, the system shall reset the error indicator to no-error and clear the status message.

REQ-F-072: [Event-driven] When the user deletion function is entered with caller data and it is not a re-entry, the system shall clear the delete screen. If a previously selected user ID is supplied that is not spaces or low-values, the system shall place it in the user ID field and run the user lookup immediately.

REQ-F-073: [Event-driven] When the user deletion function is entered with caller data and it is not a re-entry, the system shall show the delete screen after the optional prefill and lookup complete.

REQ-F-074: [Complex] While the user deletion function is re-entered, when the operator presses Enter, the system shall run the user lookup for the entered user ID.

REQ-F-075: [Complex] While the user deletion function is re-entered, when the operator presses PF4, the system shall clear the current delete screen.

REQ-F-076: [Complex] While the user deletion function is re-entered, when the operator presses PF5, the system shall run the deletion of the displayed user.

REQ-F-077: [Unwanted] If, on re-entry, the operator presses any key other than Enter, PF3, PF4, PF5 or PF12, then the system shall show the delete screen again with the message 'Invalid key pressed. Please see below...'.

REQ-F-078: [Unwanted] If a user lookup is requested with a user ID that is spaces or low-values, then the system shall set the error indicator to 'Y', show the message 'User ID can NOT be empty...' on the delete screen, and not perform the lookup.

REQ-F-079: [Event-driven] When a user lookup is requested with a non-empty user ID and no error has been flagged, the system shall clear the first name, last name and user type fields and read the user record for update from the user security data store keyed by the entered user ID.

REQ-F-080: [Event-driven] When the user lookup read succeeds, the system shall show the message 'Press PF5 key to delete this user ...' on the delete screen.

REQ-F-081: [Event-driven] When the user lookup completes with no error flagged, the system shall display the user's first name, last name and user type on the delete screen.

REQ-F-082: [Unwanted] If no user exists in the user security data store for the requested user ID during lookup, then the system shall set the error indicator to 'Y' and show the message 'User ID NOT found...'.

REQ-F-083: [Unwanted] If the user lookup read fails for any reason other than the user not being found, then the system shall set the error indicator to 'Y' and show the message 'Unable to lookup User...'.

REQ-F-084: [Unwanted] If a deletion is requested with PF5 and the user ID is spaces or low-values, then the system shall set the error indicator to 'Y', show the message 'User ID can NOT be empty...' on the delete screen, and not delete any record.

REQ-F-085: [Event-driven] When a deletion is requested with a non-empty user ID and no error has been flagged, the system shall read the user record for update from the user security data store keyed by the entered user ID and then request deletion of that user record.

REQ-F-086: [Event-driven] When deletion of the user record from the user security data store succeeds, the system shall clear all delete screen fields and show the message 'User <user ID> has been deleted ...', where <user ID> is the deleted user's ID.

REQ-F-087: [Unwanted] If the user record to delete is not found in the user security data store, then the system shall show the message 'User ID NOT found...'.

REQ-F-088: [Unwanted] If deletion of the user record fails for any reason other than the user not being found, then the system shall show the message 'Unable to Update User...'.


### Non-Functional Requirements

REQ-N-001: [Ubiquitous] The system shall read the user record with update intent before deleting it, so that the record targeted by the deletion is the one read for that user ID within the same unit of work.


### Open Questions

OQ-016: On deletion, the delete request follows the read-for-update without re-checking the read's outcome. Should the modernized system skip the delete when the read fails, and which message should then be shown? — Owner: security team

OQ-017: The deletion failure message reads 'Unable to Update User...' rather than referring to deletion. Should the wording be preserved verbatim or corrected? — Owner: business analyst

OQ-018: The behavior when the user deletion function is invoked without caller data (first invocation) is not covered. What should happen in that case? — Owner: business analyst

OQ-019: PF3 and PF12 are recognized keys on re-entry but their handling is outside this flow. Where is their behavior defined? — Owner: business analyst

OQ-020: The not-found outcome on deletion shows 'User ID NOT found...' but does not state that the error indicator is set to 'Y', unlike the lookup path. Should both paths flag the error identically? — Owner: business analyst


---


## 8. User Security Seed Data Provisioning
As a batch operations team, I want the seed administrator and regular user accounts written to a user security file and loaded into the keyed user security data store so that those accounts are available for sign-on validation.

**Category:** setup
**Purpose:** Builds the user security file (AWS.M2.CARDDEMO.USRSEC.PS) from ten seed user security records supplied with the job. Then loads every record into the keyed user security data store (AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS) used for sign-on validation.
**Restart/Recovery:** If creation of the user security file fails, no partial user security file is kept. The load phase does not depend on the outcome of the creation phase.

### Requirements

REQ-F-089: [Ubiquitous] The system shall create a new user security file holding exactly ten seed user security records, each carrying a user ID, first name, last name and password, copied unchanged from the seed data supplied with the job.

REQ-F-090: [Ubiquitous] The system shall include five administrator records in the user security file, all with password `PASSWORDA`: `ADMIN001` MARGARET GOLD; `ADMIN002` RUSSELL RUSSELL; `ADMIN003` RAYMOND WHITMORE; `ADMIN004` EMMANUEL CASGRAIN; `ADMIN005` GRANVILLE LACHAPELLE.

REQ-F-091: [Ubiquitous] The system shall include five regular user records in the user security file, all with password `PASSWORDU`: `USER0001` LAWRENCE THOMAS; `USER0002` AJITH KUMAR; `USER0003` LAURITZ ALME; `USER0004` AVERARDO MAZZI; `USER0005` LEE TING.

REQ-F-092: [Event-driven] When the user security file is created, the system shall produce a run listing.

REQ-F-093: [Event-driven] When the load executes, the system shall copy every record of the user security file into the user security data store, so the seed administrator and regular user accounts are available for sign-on validation.

REQ-F-094: [Ubiquitous] The system shall require the user security data store to exist before the load executes, because the load does not define the data store.


### Non-Functional Requirements

REQ-N-002: [Unwanted] If creation of the user security file fails, the system shall delete the user security file so that no partial user security file remains.


### Open Questions

OQ-021: The load into the user security data store has no condition on the outcome of the user security file creation. Should the load be prevented when file creation fails? — Owner: batch operations team

OQ-022: The load opens both the user security file and the user security data store for shared access. Must the modernized load prevent concurrent sign-on reads or other updates while the data store is being populated? — Owner: batch operations team

OQ-023: No rule states what happens when records with the same user IDs already exist in the user security data store. Should the load replace them, reject them, or fail? — Owner: batch operations team

OQ-024: The seed records carry passwords `PASSWORDA` and `PASSWORDU` as stored values. Should the modernized system keep these seed accounts and store their passwords as-is? — Owner: security team


---


## 9. User Security File Load and Refresh
As a batch operations team, I want the user security files seeded with a standard set of administrator and regular-user sign-on credentials so that the application's user security data is populated and ready for sign-on use.

**Category:** setup
**Purpose:** Builds a user security staging file from ten seed credential records embedded in the job. It then copies every staged record into the user security file.
**Restart/Recovery:** The staging file is deleted if its creation fails, so no partial staging file survives a failed run.

### Requirements

REQ-F-095: [Ubiquitous] The system shall create a new user security staging file, the Esdsrrds data store (AWS.M2.CARDDEMO.ESDSRRDS.PS), containing ten seed credential records, each holding a user ID, first name, last name and password.

REQ-F-096: [Ubiquitous] The system shall include in the Esdsrrds data store five administrator credentials, all with password `PASSWORDA`: `ADMIN001` MARGARET GOLD; `ADMIN002` RUSSELL RUSSELL; `ADMIN003` RAYMOND WHITMORE; `ADMIN004` EMMANUEL CASGRAIN; `ADMIN005` GRANVILLE LACHAPELLE.

REQ-F-097: [Ubiquitous] The system shall include in the Esdsrrds data store five regular-user credentials, all with password `PASSWORDU`: `USER0001` LAWRENCE THOMAS; `USER0002` AJITH KUMAR; `USER0003` LAURITZ ALME; `USER0004` AVERARDO MAZZI; `USER0005` LEE TING.

REQ-F-098: [Event-driven] When the step that creates the user security staging file completes successfully, the system shall catalog the user security staging file, which holds the five administrator credentials (ADMIN001-ADMIN005, password PASSWORDA) and the five regular-user credentials (USER0001-USER0005, password PASSWORDU).

REQ-F-099: [Unwanted] If creation of the Esdsrrds data store fails, then the system shall delete the staging file so that no partial staging file survives the failed run.

REQ-F-100: [Event-driven] When the Esdsrrds data store has been created, the system shall copy all credential records from the Esdsrrds data store into the existing User security ESDS file (AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS), so that the User security ESDS file contains the staged administrator and regular-user credentials.

REQ-F-101: [Event-driven] When the Esdsrrds data store has been built, the system shall copy all user security records from the Esdsrrds data store into the User security RRDS file (AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS), so that the User security RRDS file holds the seeded administrator and user credentials.


### Non-Functional Requirements

REQ-N-003: [Ubiquitous] The system shall open both the Esdsrrds data store and the target user security file for shared access while copying the staged credential records.


### Open Questions

OQ-025: One load step's description refers to the target as an entry-sequenced user security file, but the dataset it names is the User security RRDS file. A separate load is described as targeting the User security ESDS file. Should the job load the User security ESDS file, the User security RRDS file, or both? — Owner: application data owner

OQ-026: The seed credentials use shared default passwords (`PASSWORDA` for all administrators, `PASSWORDU` for all regular users). Should these seed records and default passwords be carried into the modernized system as stated, or be restricted to non-production environments? — Owner: security team


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
