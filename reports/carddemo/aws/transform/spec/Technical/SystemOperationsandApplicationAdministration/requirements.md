# System Operations and Application Administration — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Administrator Menu Display and Navigation
As an administrator, I want to see the administration menu, select an option by number, and be taken to the selected administration function so that I can reach security and transaction type maintenance functions from one place.

**Configured administrator options:**

| Option | Label | Target function |
|---|---|---|
| 1 | User List (Security) | COUSR00C |
| 2 | User Add (Security) | COUSR01C |
| 3 | User Update (Security) | COUSR02C |
| 4 | User Delete (Security) | COUSR03C |
| 5 | Transaction Type List/Update (Db2) | COTRTLIC |
| 6 | Transaction Type Maintenance (Db2) | COTRTUPC |

### Requirements

REQ-F-001: [Event-driven] When the administrator menu starts, the system shall reset the error indicator to no error ('N') and clear the message text and the on-screen error message.

REQ-F-002: [Event-driven] When the administrator menu is invoked with caller context present and the context does not indicate a re-entry, the system shall restore the caller's session context, clear the screen content, and display the administrator menu with empty input and no message.

REQ-F-003: [Complex] While the administrator menu is being re-entered, when the operator presses Enter, the system shall capture the operator's entry from the menu screen and process the selected administration option.

REQ-F-004: [Unwanted] If the operator presses a key other than Enter or PF3 on the re-entered administrator menu, then the system shall not process the request and shall redisplay the menu with the message 'Invalid key pressed. Please see below...'.

REQ-F-005: [Event-driven] When the operator submits an option selection with Enter, the system shall normalize the 2-character option entry by ignoring trailing blanks, right-justifying the significant characters, and replacing any blanks with '0'.

REQ-F-006: [Event-driven] When the option entry has been normalized, the system shall convert it to the option number and echo that option number back in the menu's option field.

REQ-F-007: [Unwanted] If the option number is not numeric, is greater than the administrator option count of 6, or equals zero, then the system shall set the error indicator to 'Y' and redisplay the menu with the message 'Please enter a valid option number...'.

REQ-F-008: [Complex] While the option selection has no error, when the selected option's target function name does not begin with 'DUMMY', the system shall transfer control to that option's target function as configured in the administrator options table, passing the caller's session context and ending the administrator menu.

REQ-F-009: [Event-driven] When a valid option is selected whose target function name begins with 'DUMMY', the system shall not transfer control, shall clear the message text, and shall redisplay the menu with the message 'This option is not installed ...' shown in green.


### Open Questions

OQ-001: The PF3 key is recognised on the re-entered administrator menu, but its handling is not described; what should happen when the operator presses PF3 (e.g., return to a prior menu or sign-off)? — Owner: business analyst

OQ-002: The behaviour when the administrator menu is invoked with no caller context is not described; how should the modernized system handle this case? — Owner: business analyst

OQ-003: The menu is described as handling the case where a selected target function is missing, but no rule states the resulting behaviour or message; what should the system do if a configured target function cannot be reached? — Owner: application architect


---


## 2. Main Menu Display and Navigation
As a signed-on regular user, I want to see a numbered list of the available functions and choose one by number so that I am taken to the function I need, or told clearly why I cannot go there.

**Option configuration (from rules):**

| Option No. | Option Name | Target Program |
|---|---|---|
| 1 | Account View | COACTVWC |
| 2 | Account Update | COACTUPC |
| 3 | Credit Card List | COCRDLIC |
| 4 | Credit Card View | COCRDSLC |
| 5 | Credit Card Update | COCRDUPC |
| 6 | Transaction List | COTRN00C |
| 7 | Transaction View | COTRN01C |
| 8 | Transaction Add | COTRN02C |
| 9 | Transaction Reports | CORPT00C |
| 10 | Bill Payment | COBIL00C |
| 11 | Pending Authorization View | COPAUS0C |

### Requirements

REQ-F-010: [Ubiquitous] On each invocation of the main menu, the system shall start with no error flagged and with a blank status message and a blank screen error message.

REQ-F-011: [Event-driven] When the main menu is reached with session context present and it is not being re-entered, the system shall take the session context from the caller, clear the menu screen and display the main menu fresh.

REQ-F-012: [Event-driven] When the main menu is reached with session context present and it is being re-entered, the system shall receive the user's response from the menu screen and process it.

REQ-F-013: [State-driven] While options remain from 1 up to the option count of 11, the system shall compose each option's display line as the option number, followed by '. ', followed by the option name, for the configured options 1 Account View; 2 Account Update; 3 Credit Card List; 4 Credit Card View; 5 Credit Card Update; 6 Transaction List; 7 Transaction View; 8 Transaction Add; 9 Transaction Reports; 10 Bill Payment; 11 Pending Authorization View.

REQ-F-014: [Unwanted] If the user presses a key other than Enter or PF3 on the main menu, then the system shall redisplay the main menu with the message 'Invalid key pressed. Please see below...'.

REQ-F-015: [Event-driven] When the user submits an option with Enter, the system shall scan the entered option from its last position backwards to the last non-blank character, right-justify that portion, replace any remaining blanks with '0', convert the result to a two-digit numeric option number and echo that number back in the option field on the screen.

REQ-F-016: [Unwanted] If the option number is not numeric, is greater than the option count of 11, or is zero, then the system shall flag an error and redisplay the main menu with the message 'Please enter a valid option number...'.

REQ-F-017: [Unwanted] If a regular user (user type 'U') selects an option whose user type is 'A' (admin only), then the system shall deny access, flag an error and redisplay the main menu with the message 'No access - Admin Only option... '.

REQ-F-018: [Complex] While no error has been flagged for the selection, when the selected option is the Pending Authorization View and the installation check for that function succeeds, the system shall transfer control to the Pending Authorization View with the session context and end the main menu.

REQ-F-019: [Unwanted] If the Pending Authorization View option is selected and the installation check for that function fails, then the system shall set the message colour to red and redisplay the main menu with the message 'This option ' followed by the option name followed by ' is not installed...'.

REQ-F-020: [Complex] While no error has been flagged for the selection, when the selected option is not the Pending Authorization View and the first five characters of its target program are 'DUMMY', the system shall set the message colour to green and redisplay the main menu with the message 'This option ' plus the option name up to its first space, followed by 'is coming soon ...'.

REQ-F-021: [Complex] While no error has been flagged for the selection, when the selected option's target program is neither the Pending Authorization View nor prefixed 'DUMMY', the system shall transfer control to the selected option's function with the session context and end the main menu.


### Open Questions

OQ-004: The handling when the main menu is entered with no session context (zero-length caller data) is not defined by the provided rules; what should happen in that case? — Owner: application product owner

OQ-005: PF3 is excluded from the invalid-key handling, but no rule defines what PF3 does on the main menu; what is the required PF3 behavior? — Owner: application product owner

OQ-006: The coming-soon message uses the option name only up to its first space (e.g. a multi-word name would be truncated) and the rule text shows no space before 'is coming soon ...'; is this truncation and spacing intended or a legacy defect to correct? — Owner: application product owner

OQ-007: The rules do not state which, if any, of the 11 configured options carry user type 'A'; which options should be admin-only in the modernized system? — Owner: security team

OQ-008: The rules state only that "session context" is passed on transfer and do not enumerate its contents; which specific data entities must be carried to the target function? — Owner: application architect

OQ-009: The rules do not describe how the installation check for the Pending Authorization View is performed; what mechanism should determine whether an optional function is installed? — Owner: application architect


---


## 3. Transaction Report Request Submission
As an operator, I want to request a monthly, yearly or custom date-range transaction report and confirm its submission so that the report job is submitted for printing with the correct report period.

### Requirements

REQ-F-022: [Unwanted] If the operator submits the report request without selecting the monthly, yearly or custom report option, then the system shall reject the request, redisplay the report request screen with 'Select a report type to print report...' with input focus on the monthly option, and end processing for this interaction.

REQ-F-023: [Event-driven] When the operator selects the monthly report option, the system shall name the report 'Monthly', set the report start date to the current year and month with day '01' and the report end date to the last day of the current month in YYYY-MM-DD form, place both dates into the report job parameters, and request job submission.

REQ-F-024: [Ubiquitous] The system shall derive the last day of the current month by setting the day to 1, increasing the month by one (rolling to month 1 of the next year when the month exceeds 12), and subtracting one day from that date.

REQ-F-025: [Event-driven] When the operator selects the yearly report option without the monthly option, the system shall name the report 'Yearly', set the report start date to January 1 (month '01', day '01') and the report end date to December 31 (month '12', day '31') of the current year, place both dates into the report job parameters, and request job submission.

REQ-F-026: [Unwanted] If a custom report is requested without the monthly or yearly option and any date component is blank, then the system shall check the components in the order start month, start day, start year, end month, end day, end year and, at the first blank component, redisplay the screen with input focus on that field and the matching message 'Start Date - Month can NOT be empty...'; 'Start Date - Day can NOT be empty...'; 'Start Date - Year can NOT be empty...'; 'End Date - Month can NOT be empty...'; 'End Date - Day can NOT be empty...'; or 'End Date - Year can NOT be empty...', and end processing for this interaction.

REQ-F-027: [Event-driven] When all six custom date components have been supplied, the system shall convert each entered start and end month and day to a zero-padded two-digit numeric value and each entered start and end year to a zero-padded four-digit numeric value.

REQ-F-028: [Unwanted] If, after normalization, a custom month is non-numeric or greater than '12', a custom day is non-numeric or greater than '31', or a custom year is non-numeric, then the system shall, at the first failing component in the order start month, start day, start year, end month, end day, end year, redisplay the screen with input focus on that field and the matching message 'Start Date - Not a valid Month...'; 'Start Date - Not a valid Day...'; 'Start Date - Not a valid Year...'; 'End Date - Not a valid Month...'; 'End Date - Not a valid Day...'; or 'End Date - Not a valid Year...', and end processing for this interaction.

REQ-F-029: [Event-driven] When the custom date components pass the range checks, the system shall assemble the start date and end date in YYYY-MM-DD form and submit the start date with the format 'YYYY-MM-DD' to the date validation service, accepting the start date when the result severity is '0000' or, for any other severity, when the result message number is '2513'.

REQ-F-030: [Unwanted] If the date validation service result for the custom start date has a severity other than '0000' and a message number other than '2513', then the system shall reject the request with 'Start Date - Not a valid date...', set input focus on the start month, and end processing for this interaction.

REQ-F-031: [Event-driven] When the custom start date has been accepted, the system shall submit the end date with the format 'YYYY-MM-DD' to the date validation service, accepting the end date when the result severity is '0000' or, for any other severity, when the result message number is '2513'.

REQ-F-032: [Unwanted] If the date validation service result for the custom end date has a severity other than '0000' and a message number other than '2513', then the system shall reject the request with 'End Date - Not a valid date...', set input focus on the end month, and end processing for this interaction.

REQ-F-033: [Event-driven] When both custom dates are validated, the system shall place the entered start date and end date into the report job parameters, name the report 'Custom', and request job submission only when no error is flagged.

REQ-F-034: [Unwanted] If job submission is requested and the confirmation value is blank, then the system shall redisplay the screen with 'Please confirm to print the ' followed by the report name and ' report...', set input focus on the confirmation field, and end processing for this interaction.

REQ-F-035: [Event-driven] When no error is flagged and the operator supplies a confirmation value of 'Y' or 'y', the system shall proceed with submission of the report job.

REQ-F-036: [Event-driven] When no error is flagged and the operator supplies a confirmation value of 'N' or 'n', the system shall reset all entry fields, redisplay the screen, and end processing for this interaction without submitting the report job.

REQ-F-037: [Unwanted] If the operator supplies a confirmation value other than 'Y', 'y', 'N' or 'n', then the system shall reject it with the entered value in quotes followed by ' is not a valid value to confirm...', set input focus on the confirmation field, and end processing for this interaction.

REQ-F-038: [State-driven] While prepared report job lines remain, fewer than 1000 lines have been sent, the end marker '/*EOF' or a blank line has not been reached, and no error is flagged, the system shall write each prepared report job line, carrying the report start and end dates, to the job submission queue, including the end marker or blank line itself.

REQ-F-039: [Event-driven] When a report request completes with no error flagged, the system shall reset all entry fields, display in green the report name followed by ' report submitted for printing ...', redisplay the screen with input focus on the monthly option, and end processing for this interaction.


### Open Questions

OQ-010: Custom date validation accepts a date whenever the date validation service returns message number '2513', regardless of severity; the business meaning of '2513' and whether this acceptance should be preserved is not stated. — Owner: business analyst

OQ-011: No rule checks that the custom end date is on or after the custom start date; should the modernized system enforce this ordering? — Owner: business analyst

OQ-012: Job line writing stops after 1000 lines with no stated outcome if the end marker '/*EOF' or a blank line was not reached; should this be treated as an error? — Owner: operations team


---


## 4. Calendar Date Validation Service
As a calling function, I want a date validated against a supplied format mask and a readable verdict returned so that I can accept or reject the date.

### Requirements

REQ-F-040: [Event-driven] When a caller supplies a date value, a date format mask and a result area, the system shall reset the validation message, blank the tested date, perform the date validation, and return the completed validation message containing the severity, the message number, the verdict text, the tested date and the mask used to the caller's result area.

REQ-F-041: [Event-driven] When date validation is performed, the system shall prepare the date to test and the format mask from the caller's values, record both in the validation message as the tested date and the mask used, set the Lillian day number to 0, and submit the date, mask, Lillian output and feedback area to the external date conversion service.

REQ-F-042: [Event-driven] When the external date conversion service returns, the system shall overwrite the tested date in the validation message with the prepared date and copy the returned feedback severity and message number into the validation message's severity and message number.

REQ-F-043: [Event-driven] When the conversion feedback token is all zeros (X'0000000000000000'), the system shall set the 15-character validation verdict to 'Date is valid'.

REQ-F-044: [Unwanted] If the conversion feedback token is the insufficient-data condition X'000309CB59C3C5C5', then the system shall set the validation verdict to 'Insufficient'.

REQ-F-045: [Unwanted] If the conversion feedback token is the bad-date-value condition X'000309CC59C3C5C5', then the system shall set the validation verdict to 'Datevalue error'.

REQ-F-046: [Unwanted] If the conversion feedback token is the invalid-era condition X'000309CD59C3C5C5', then the system shall set the validation verdict to 'Invalid Era    '.

REQ-F-047: [Unwanted] If the conversion feedback token is the unsupported-range condition X'000309D159C3C5C5', then the system shall set the validation verdict to 'Unsupp. Range  '.

REQ-F-048: [Unwanted] If the conversion feedback token is the invalid-month condition X'000309D559C3C5C5', then the system shall set the validation verdict to 'Invalid month  '.

REQ-F-049: [Unwanted] If the conversion feedback token is the bad-picture-string condition X'000309D659C3C5C5', then the system shall set the validation verdict to 'Bad Pic String ', indicating that the supplied date format mask is not acceptable.

REQ-F-050: [Unwanted] If the conversion feedback token is the non-numeric-data condition X'000309D859C3C5C5', then the system shall set the validation verdict to 'Nonnumeric data'.

REQ-F-051: [Unwanted] If the conversion feedback token is the year-in-era-zero condition X'000309D959C3C5C5', then the system shall set the validation verdict to 'YearInEra is 0 '.

REQ-F-052: [Unwanted] If the conversion feedback token matches neither the all-zero valid condition nor any of the eight recognised error conditions, then the system shall set the validation verdict to 'Date is invalid'.


---


## 5. Outbound Test File Delivery to Remote Server
As a system operations team, I want the test dataset delivered to a remote server folder so that a text copy of it is available to the receiving system.

**Category:** interface
**Data flow:** Reads the FTP test file (AWS.M2.CARDEMO.FTP.TEST) and sends it to the remote server folder `/ftpfolder` as the remote file `welcome.txt`.
**Modern equivalent:** The delivery itself must be preserved: the same source file, the same remote folder and the same remote file name. The transfer mechanism is implementation-specific.

### Requirements

REQ-F-053: [Event-driven] When the authenticated session to the remote server is open in folder `/ftpfolder`, the system shall send the FTP test file (`AWS.M2.CARDEMO.FTP.TEST`) to the remote server and store it there as the file `welcome.txt`, so that a text copy of the file is in the remote folder for the receiving system.

REQ-F-054: [Event-driven] When the FTP test file has been sent to the remote server as `welcome.txt`, the system shall end the session with the remote server.


### Open Questions

OQ-013: The rules do not say how the session to the remote server is opened, authenticated or pointed at folder `/ftpfolder`. These connection and authentication requirements, including how credentials are managed, need to be defined for the modernized delivery. — Owner: system operations / security team

OQ-014: The rules do not say what happens if the session cannot be opened, the folder cannot be selected or the send of `welcome.txt` fails. Retry, alerting and job-failure behavior must be defined. — Owner: system operations team

OQ-015: The rules do not say whether an existing `welcome.txt` in `/ftpfolder` should be overwritten or preserved on repeated runs. — Owner: receiving system owner

OQ-016: The source is a test file. Confirm whether this delivery is needed in the modernized system or exists only for connectivity testing. — Owner: application administration team


---


## 6. FTP Test Data Backup
As a batch operations team, I want every record of the FTP test file copied into its backup file so that a backup holding the FTP test file's records is available.

**Restart/Recovery:** No rule describes restart or recovery behavior for this job; see open questions.

### Requirements

REQ-F-055: [Event-driven] When the FTP test data backup job executes, the system shall read every record of the FTP test file (AWS.M2.CARDEMO.FTP.TEST) as the source and copy each record into the existing FTP test backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP), so that the FTP test backup file holds the records of the FTP test file.

REQ-F-056: [Event-driven] When the FTP test data backup job performs the copy, the system shall write a copy activity report to the job's printed output.


### Non-Functional Requirements

REQ-N-001: [State-driven] While the FTP test data backup job is copying records, the system shall keep the FTP test file and the FTP test backup file open in shared mode without taking exclusive control, so that other jobs can read or update both files during the copy.


### Open Questions

OQ-017: The job is documented as an internal-reader job that triggers another job, but the only operation described is the record copy. Should the modernized flow trigger a downstream job, and if so, which one and under what conditions? — Owner: batch operations team

OQ-018: The copy writes into an existing FTP test backup file, but no rule states whether existing backup records are replaced or retained alongside the new copy. Which behavior is required? — Owner: application administration team

OQ-019: Because both files remain open in shared mode, other jobs may update the FTP test file or the FTP test backup file during the copy. Is a backup that reflects concurrent updates acceptable, or must the modernized system guarantee a consistent point-in-time copy? — Owner: application administration team


---


## 7. Batch Job Stream Generation
As a batch operations team, I want the stored follow-on job definition submitted automatically for execution so that the next job in the batch flow is queued to run without manual intervention.

**Category:** setup
**Purpose:** Chains the batch flow by submitting a stored job definition as a new job.

### Requirements

REQ-F-057: [Ubiquitous] The system shall copy the stored job definition from the internal reader JCL file (AWS.M2.CARDDEMO.JCL(INTRDRJ2)) in the shared job library unchanged, applying no transformation, and submit it in output class A for execution as a new job.

REQ-F-058: [Ubiquitous] The system shall write the processing messages produced while copying and submitting the stored job definition to the job's printed output.


### Non-Functional Requirements

REQ-N-002: [Ubiquitous] The system shall read the internal reader JCL file under shared access so that other jobs can read the shared job library at the same time.


### Open Questions

OQ-020: Output class A is how the follow-on job is designated for submission. What is the equivalent class, queue or scheduling designation for submitted jobs on the target platform? — Owner: batch operations team


---


## 8. FTP Test Backup Internal-Reader Replication
As a system operations team, I want every record of the FTP test backup copied into its internal-reader copy so that the same records are available under the internal-reader name.

**Category:** setup
**Data flow:** Reads the FTP test backup file and writes its records to the FTP backup intrdr file. Both data sets must already exist.

### Requirements

REQ-F-059: [Event-driven] When the FTP test backup replication job executes, the system shall copy all records of the FTP test backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP) into the existing FTP backup intrdr file (AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR).

REQ-F-060: [Ubiquitous] The system shall read the FTP test backup file as the source of the copy and write to the FTP backup intrdr file as the target.

REQ-F-061: [Event-driven] When the copy runs, the system shall write the copy's processing report to the job's printed output.


### Non-Functional Requirements

REQ-N-003: [State-driven] While the copy is running, the system shall hold both the FTP test backup file and the FTP backup intrdr file in shared access, so that other jobs may read or use them during the copy.


### Open Questions

OQ-021: The job's header comment describes the job as creating a physical file for the IMS database DEMODB and its index DEMODX, but the job only copies the FTP test backup file into the FTP backup intrdr file. Should the modernized job carry only the copy, or is the IMS database file creation an intended but missing function? — Owner: system operations team

OQ-022: The rule states that records are copied into the existing FTP backup intrdr file but does not state whether existing records in the target are replaced or retained. Which behavior should the modernized job implement? — Owner: system operations team

OQ-023: Shared access allows other jobs to use both data sets while the copy runs. Is it acceptable for a concurrent job to read a partially written FTP backup intrdr file, or should the modernized job protect readers from a partial copy? — Owner: system operations team


---


## 9. Security Access Administration for the Card Application
As a security administrator, I want the card application's security authorizations maintained in bulk so that the card transaction group covers transaction CT02 and the developer user belongs to the application development group.

**Category:** setup
**Purpose:** Applies security authorization changes for the card application through a batch security-command session.

### Requirements

REQ-F-062: [Ubiquitous] The system shall add the online transaction `CT02` as a member of the transaction-group profile `CARD` in the grouped online-transaction resource class (`GCICSTRN`).

REQ-F-063: [Event-driven] When the online transaction `CT02` has been added as a member of the transaction-group profile `CARD`, the system shall authorize every user or group permitted to the `CARD` profile to run `CT02`.

REQ-F-064: [Ubiquitous] The system shall write the results of the security commands to the job's printed output.

REQ-F-065: [Ubiquitous] The system shall connect the user `AWSCODR` to the group `M2APPDEV`.

REQ-F-066: [Event-driven] When the user `AWSCODR` has been connected to the group `M2APPDEV`, the system shall grant the user the access already granted to the group `M2APPDEV`.


### Open Questions

OQ-024: The command that connects user `AWSCODR` to group `M2APPDEV` is placed after the job's end-of-job marker and is a second command-input definition for the same processing step, so in the legacy job it may never be applied. Should the modernized process apply this group connection as part of the same administration run, as a separate run, or not at all? — Owner: security administration team

OQ-025: The user `AWSCODR`, group `M2APPDEV`, transaction `CT02`, and profile `CARD` are fixed values in the legacy job. Should the modernized process keep these values fixed or accept them as administration inputs? — Owner: security administration team


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
