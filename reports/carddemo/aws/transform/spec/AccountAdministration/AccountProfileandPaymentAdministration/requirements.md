# Account Profile and Payment Administration — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Account Update Dialogue Control
As an operator, I want the account update dialogue to move through search, edit, confirmation and save stages so that I can update an account and its customer in a controlled sequence.

### Requirements

REQ-F-001: [Event-driven] When PF3 was not pressed and either the account details are not yet fetched on a fresh entry or the operator arrived from the menu function without a re-entry, the system shall clear the function context, display the account update screen for account search, and end the interaction.

REQ-F-002: [Event-driven] When the previous save completed ('C') or failed ('L' lock error or 'F' update failure), the system shall clear the function context, its work areas and the selected account number, mark the function as freshly entered, display the account update screen so a new account can be selected, and end the interaction.

REQ-F-003: [Event-driven] When the key is not PF3 and none of the first-entry, menu-arrival or post-save cases apply, the system shall capture and validate the operator's screen input, decide the next dialogue step from the update stage and key pressed, and redisplay the account update screen reflecting the outcome.

REQ-F-004: [Ubiquitous] The system shall accept a pressed key only when it is Enter, PF3, PF5 while changes are validated but not yet confirmed ('N'), or PF12 after the account details have been fetched, and shall treat any other key as if Enter had been pressed.

REQ-F-005: [Event-driven] When details have not yet been fetched or the operator presses PF12, and the account number filter is valid, the system shall clear the message, retrieve the account and its customer, and set the update stage to show details for editing ('S') when the customer was found.

REQ-F-006: [Unwanted] If details have not yet been fetched or PF12 was pressed and the account number filter is not valid, then the system shall not fetch any details.

REQ-F-007: [Complex] While details are shown for editing ('S'), when the input has no errors and a change was detected, the system shall mark the changes as validated and awaiting confirmation ('N').

REQ-F-008: [Complex] While details are shown for editing ('S'), when the input had an error or no change was detected, the system shall leave the update stage unchanged.

REQ-F-009: [State-driven] While the changes have failed validation ('E'), the system shall take no further action at this step and keep the stage unchanged so the operator can correct the flagged fields.

REQ-F-010: [Complex] While validated changes are awaiting confirmation ('N'), when the operator presses a key other than PF5, the system shall keep the changes unsaved and redisplay the details for confirmation.

REQ-F-011: [Complex] While validated changes are awaiting confirmation ('N'), when the operator presses PF5, the system shall run the save and set the update stage to lock error ('L') for 'Could not lock account record for update', to update failed ('F') for 'Update of record failed', to show details ('S') for 'Record changed by some one else. Please review', and to saved ('C') for any other outcome.

REQ-F-012: [Event-driven] When the save has been completed ('C'), the system shall return the dialogue to showing details ('S').

REQ-F-013: [Unwanted] If the update stage matches none of the recognised cases, then the system shall end the program abnormally.


---


## 2. Account and Customer Retrieval
As an operator, I want the account, its cross-reference and its customer retrieved by account number so that I can review and edit the current details.

### Requirements

REQ-F-014: [Event-driven] When a valid account number is submitted for retrieval, the system shall clear the previously held snapshot and the information message, then look up the Account cross-reference index (CXACAIX), then the Acctdat file (ACCTDAT), then the Custdat file (CUSTDAT), stopping when the account filter is invalid, the account is not found, or the customer is not found.

REQ-F-015: [Event-driven] When the cross-reference, account and customer have all been retrieved, the system shall store the fetched account and customer data as the update snapshot used to detect operator changes and concurrent updates.

REQ-F-016: [Event-driven] When the snapshot is stored, the system shall copy account active status, current balance, credit limit, cash credit limit, cycle credit, cycle debit and group id directly, split the open, expiry and reissue dates into year (characters 1-4), month (6-7) and day (9-10), copy customer id, SSN, FICO score, names, three address lines, state, country, zip, both phone numbers, government id, EFT account id and primary card holder indicator, and split date of birth into year, month and day the same way.

REQ-F-017: [Event-driven] When the Account cross-reference index is read successfully by account number, the system shall keep the linked customer id as the current customer and use it as the key for the customer read.

REQ-F-018: [Unwanted] If the account is not found in the Account cross-reference index, then the system shall mark the account filter invalid and, when no message is already set, record 'Account:' + account + ' not found in Cross ref file.  Resp:' + response + ' Reas:' + reason.

REQ-F-019: [Unwanted] If the Account cross-reference index read fails for any other reason, then the system shall mark the account filter invalid and build a file error message with operation 'READ', the store name and the response details.

REQ-F-020: [Event-driven] When the Acctdat file is read successfully by account number, the system shall flag the account as found.

REQ-F-021: [Unwanted] If the account is not found in the Acctdat file, then the system shall mark the account filter invalid and, when no message exists, record 'Account:' + account + ' not found in Acct Master file.Resp:' + response + ' Reas:' + reason.

REQ-F-022: [Unwanted] If the Acctdat file read fails for any other reason, then the system shall mark the account filter invalid and build a file error message with operation 'READ' and the account store name.

REQ-F-023: [Event-driven] When the Custdat file is read successfully by customer id, the system shall mark the customer as found.

REQ-F-024: [Unwanted] If the customer is not found in the Custdat file, then the system shall capture the response codes and, when no message is pending, record 'CustId:<id> not found in customer master.Resp: <resp> REAS:<reas>'.

REQ-F-025: [Unwanted] If the Custdat file read fails for any other reason, then the system shall set the return message to a file error message with operation 'READ' and the store name.

REQ-F-026: [State-driven] While details have not yet been fetched, the system shall validate only the account number search key, clear the previously fetched account data, set 'No input received' when the account number is blank, and validate nothing further.

REQ-F-027: [Unwanted] If the account number is empty or blank, then the system shall flag an input error and a blank filter, record 'Account number not provided' when no message is set yet, and set the account ids to zero.

REQ-F-028: [Unwanted] If the account number is not numeric or is zero, then the system shall flag an input error with 'Account Number if supplied must be a 11 digit Non-Zero Number'.

REQ-F-029: [Event-driven] When the account number is supplied, numeric and non-zero, the system shall accept it as a valid account filter.


---


## 3. Operator Entry Capture
As an operator, I want '*' or a blank entry to mean "not supplied" so that I can indicate which values I am providing.

### Requirements

REQ-F-030: [Event-driven] When the operator submits the account update screen, the system shall clear the new-details area and treat an account number of '*' or blank as not supplied (setting both the working and staged account id to empty), otherwise staging the entered value as the account being searched for and the new account id.

REQ-F-031: [State-driven] While account details have not yet been fetched, the system shall capture no screen fields other than the account number.

REQ-F-032: [Event-driven] When the operator submits the account update screen after details were fetched, the system shall, for each of the account status, the open date year, month and day, the expiry date year, month and day, the reissue date year, month and day, and the account group code, clear the staged new value when the entry is '*' or blank and otherwise stage the entered value.

REQ-F-033: [Event-driven] When the operator submits the account update screen after details were fetched, the system shall, for each of the customer identifier, the three social security number parts, the date of birth year, month and day, the first, middle and last names, the government identifier, the funds transfer account identifier, the primary holder indicator and the credit score, clear the staged new value when the entry is '*' or blank and otherwise stage the entered value.

REQ-F-034: [Event-driven] When the operator submits the account update screen after details were fetched, the system shall, for each of address line one, address line two, city (held in address line three), state code, country code, ZIP code and each area code, exchange and line number part of phone 1 and phone 2, set the staged new value to empty when the entry is '*' or blank and otherwise stage the entered value.

REQ-F-035: [Event-driven] When the operator submits a credit limit, cash credit limit, current balance, current cycle credit or current cycle debit entry of '*' or blank, the system shall treat the amount as not supplied and clear its staged text to empty.

REQ-F-036: [Event-driven] When the operator submits a credit limit, cash credit limit, current balance, current cycle credit or current cycle debit entry that is neither '*' nor blank, the system shall stage the entry as text and set the new numeric amount from it when it is a valid currency-formatted number, otherwise leaving the numeric amount unset.


---


## 4. Change Detection
As an operator, I want my entries compared with the fetched values so that only real changes proceed to validation and confirmation.

### Requirements

REQ-F-037: [Event-driven] When the new values are compared with the fetched values, the system shall start by assuming no changes and compare the account values first, requiring account id, current balance, credit limit, cash credit limit, open, expiry and reissue dates, cycle credit and cycle debit to match exactly, active status to match ignoring case, and group id to match ignoring case and surrounding spaces, marking a change and ending the comparison on any difference.

REQ-F-038: [Event-driven] When the account values all match, the system shall compare customer id, first, middle and last names, address lines 1-3, state, country, ZIP, government id and primary holder indicator ignoring case and surrounding spaces, and the six phone number parts, SSN, date of birth, EFT account id and FICO score exactly, marking a change on any difference.

REQ-F-039: [Event-driven] When all account and customer values match the fetched values, the system shall record that no changes were found and set the message 'No change detected with respect to values fetched.'.


---


## 5. Account and Customer Field Validation
As an operator, I want each changed field validated with a specific message so that I can correct invalid entries before saving.

### Requirements

REQ-F-040: [State-driven] While details have been fetched, when input is validated the system shall mark the account data as found with 'Details of selected account shown above', mark the account and customer as found, treat the account filter as valid, and compare the new values with the old ones.

REQ-F-041: [Event-driven] When no changes were found, or changes are already awaiting confirmation ('N') or already saved ('C'), the system shall clear all field error flags and run no field edits.

REQ-F-042: [State-driven] While account details have not yet been fetched, the system shall not edit any account or customer field.

REQ-F-043: [Event-driven] When the entered values differ from the fetched values, the system shall set the stage to changes not ok ('E') and validate 'Account Status' as Y or N, 'Open Date', 'Expiry Date' and 'Reissue Date' as valid calendar dates, and 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit' as supplied valid signed amounts, recording each field's outcome in its own field flag for later highlighting.

REQ-F-044: [Event-driven] When the entered customer values differ from the fetched values, the system shall validate the SSN in its three parts, require 'Date of Birth' to be a valid date and, when valid, not in the future, and require 'FICO Score' to be a supplied, all-numeric, non-zero value of length 3 that, when so, falls between 300 and 850.

REQ-F-045: [Event-driven] When the entered customer values differ from the fetched values, the system shall require 'First Name' and 'Last Name' (25) supplied and alphabetic, 'Middle Name' (25) alphabetic if given, 'Address Line 1' (50) supplied, 'State' (2) alphabetic and then a valid US state code, 'Zip' (5) numeric and non-zero, 'City' (50) and 'Country' (3) supplied and alphabetic, 'Phone Number 1' and 'Phone Number 2' valid US phone numbers, 'EFT Account Id' (10) numeric and non-zero, and 'Primary Card Holder' Y or N, and shall not validate address line 2.

REQ-F-046: [Event-driven] When all field edits are complete and both the state and the zip passed their own edits, the system shall cross-check the combination of state and zip prefix.

REQ-F-047: [Event-driven] When all field edits are complete and no input error was found, the system shall mark the changes as validated and awaiting confirmation ('N'); otherwise the stage shall remain changes not ok ('E').

REQ-F-048: [Unwanted] If a mandatory text field is empty, blank or only spaces over its given length, then the system shall flag an input error, flag the field blank, and record '<field> must be supplied.' when no message is set yet; otherwise the field shall be accepted.

REQ-F-049: [Unwanted] If a yes/no indicator is empty, blank or zero, then the system shall flag an input error, flag the indicator blank, and record '<field> must be supplied.' when no message is set yet.

REQ-F-050: [Unwanted] If a supplied yes/no indicator (account status or primary card holder) is neither 'Y' nor 'N', then the system shall flag an input error, mark the field not ok, record '<field> must be Y or N.' when no message is set yet, and stop the indicator check; 'Y' and 'N' shall be accepted.

REQ-F-051: [Unwanted] If a required alphabetic field (first name, last name, state, city, country) is empty or blank over its stated length, then the system shall flag an input error, set the alphabetic status to blank ('B'), and record '<field> must be supplied.' when no message is pending.

REQ-F-052: [Unwanted] If a supplied required alphabetic field contains any character other than upper- or lower-case letters and spaces, then the system shall flag an input error, set the alphabetic status to not-ok ('0'), and record '<field> can have alphabets only.'; otherwise the field shall be marked valid.

REQ-F-053: [Event-driven] When the customer middle name is validated, the system shall mark it valid when empty or blank, and when it contains any character other than letters and spaces shall flag an input error, mark the field invalid ('0'), and record '<field name> can have alphabets only.' when no message is pending; letters and spaces only shall be accepted as valid.

REQ-F-054: [Unwanted] If a required numeric field (FICO Score length 3, Zip length 5, EFT Account Id length 10, SSN parts lengths 3, 2 and 4) is low-values, all spaces or empty after trimming over its length, then the system shall flag an input error, set the field status to blank ('B'), record '<field name> must be supplied.' when no message is pending, and skip the numeric and zero checks for that field.

REQ-F-055: [Unwanted] If a supplied required numeric field contains any non-digit character within its declared length, then the system shall flag an input error, set the field status to not-ok ('0'), record '<field name> must be all numeric.' when no message is pending, and stop checking that field.

REQ-F-056: [Unwanted] If the numeric value of an all-digit required numeric field equals 0, then the system shall flag an input error, set the field status to not-ok ('0'), record '<field> must not be zero.' when no prior message exists, and stop checking that field.

REQ-F-057: [Event-driven] When a required numeric entry is supplied, all digits and non-zero, the system shall mark the field's validation status as valid for use by downstream checks such as the FICO score range check.

REQ-F-058: [Unwanted] If a credit limit, cash credit limit, current balance, current cycle credit or current cycle debit amount is blank or low-values, then the system shall flag an input error, mark the amount not supplied ('B'), and record '<field name> must be supplied.' when no message is pending.

REQ-F-059: [Unwanted] If a supplied monetary amount is not a valid currency-formatted number, then the system shall mark the amount invalid ('0') and record '<field name> is not valid' when no message is pending; otherwise the amount shall be marked valid.

REQ-F-060: [Unwanted] If the entered state code is not one of 'AL', 'AK', 'AZ', 'AR', 'CA', 'CO', 'CT', 'DE', 'FL', 'GA', 'HI', 'ID', 'IL', 'IN', 'IA', 'KS', 'KY', 'LA', 'ME', 'MD', 'MA', 'MI', 'MN', 'MS', 'MO', 'MT', 'NE', 'NV', 'NH', 'NJ', 'NM', 'NY', 'NC', 'ND', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VT', 'VA', 'WA', 'WV', 'WI', 'WY', 'DC', 'AS', 'GU', 'MP', 'PR', 'VI', then the system shall flag an input error, set the state status to not-ok ('0'), and record ': is not a valid state code' when no message is pending.

REQ-F-061: [Unwanted] If the four-character key formed from the state code and the first two ZIP digits is not in the valid state/ZIP prefix list (which includes entries such as 'AA34', 'CA90', 'NY10', 'TX75' and 'WY83'), then the system shall flag an input error, mark both the state and the ZIP code invalid, and record 'Invalid zip code for state' when no message is pending.

REQ-F-062: [Event-driven] When the customer SSN is validated, the system shall check the first three digits as a mandatory 3-digit non-zero number labelled 'SSN: First 3 chars' and, when that check passes, flag an input error and mark part 1 invalid with ': should not be 000, 666, or between 900 and 999' when the value is 0, 666 or 900 through 999.

REQ-F-063: [Event-driven] When the first SSN part has passed its numeric check, the system shall check the middle two digits as a mandatory 2-digit non-zero number labelled 'SSN 4th & 5th chars' and the last four digits as a mandatory 4-digit non-zero number labelled 'SSN Last 4 chars'.

REQ-F-064: [Unwanted] If the numeric FICO score is below 300 or above 850, then the system shall flag an input error, mark the FICO score invalid ('0'), and record '<field>: should be between 300 and 850' when no message is pending.

REQ-F-065: [Unwanted] If a date of birth that passed the date edits is today or later than the current date, then the system shall raise an input error, flag the birth day, month and year as invalid, and record '<field>:cannot be in the future ' when no message exists.

REQ-F-066: [Event-driven] When a primary or secondary phone number is validated, the system shall start it flagged invalid ('000') and, when the area code, prefix and line number parts are all blank or low-values, mark the phone number valid and skip the remaining phone checks.

REQ-F-067: [Unwanted] If the phone area code is blank or empty, then the system shall flag an input error, mark the area code not supplied, record '<field name>: Area code must be supplied.' when no message is pending, and continue with the prefix check.

REQ-F-068: [Unwanted] If the supplied phone area code is not numeric, then the system shall flag an input error, mark the area code invalid, record '<field name>: Area code must be A 3 digit number.' when no message is pending, and continue with the prefix check.

REQ-F-069: [Unwanted] If the numeric phone area code equals 0, then the system shall flag an input error, mark the area code invalid, record '<field name>: Area code cannot be zero' when no message is pending, and continue with the prefix check.

REQ-F-070: [Event-driven] When a supplied, numeric, non-zero phone area code is checked against the valid North American general purpose area code list (running from '201', '202', '203' up to '985', '986', '989'), the system shall mark it valid when listed, and otherwise flag an input error, mark it invalid, record '<field name>: Not valid North America general purpose area code' when no message is pending, and continue with the prefix check.

REQ-F-071: [Unwanted] If the phone prefix is spaces or low-values, then the system shall flag an input error, flag the prefix as blank, record '<field name>: Prefix code must be supplied.' when no message is pending, and continue with the line-number check.

REQ-F-072: [Unwanted] If the supplied phone prefix is not all numeric, then the system shall flag an input error, flag the prefix not valid ('0'), record '<field name>: Prefix code must be A 3 digit number.' when no message is pending, and continue with the line-number check.

REQ-F-073: [Unwanted] If the numeric phone prefix equals 0, then the system shall flag an input error, flag the prefix not valid, record '<field name>: Prefix code cannot be zero' when no message is pending, and continue with the line-number check.

REQ-F-074: [Event-driven] When the phone prefix is supplied, all numeric and non-zero, the system shall mark the prefix valid and continue with the line-number check.

REQ-F-075: [Unwanted] If the phone line number is spaces or low-values, then the system shall flag an input error, flag the line number blank ('B'), record '<field>: Line number code must be supplied.' when no message is pending, and end the check for that phone number.

REQ-F-076: [Unwanted] If the supplied phone line number is not numeric, then the system shall flag an input error, flag the line number not ok ('0'), record '<field>: Line number code must be A 4 digit number.' when no message is pending, and end the check for that phone number.

REQ-F-077: [Unwanted] If the numeric phone line number equals 0, then the system shall flag an input error, flag the line number not ok ('0'), record '<field>: Line number code cannot be zero' when no message is pending, and end the check for that phone number.

REQ-F-078: [Event-driven] When the phone line number is supplied, numeric and non-zero, the system shall mark the line number valid and include that result in the primary or secondary phone validation outcome.


---


## 6. Date Field Validation
As an operator, I want the open, expiry, reissue and birth dates checked for completeness and calendar consistency so that only real dates are saved.

### Requirements

REQ-F-079: [Event-driven] When changed account data requires editing, the system shall validate the new open date, new expiry date, new reissue date and new customer date of birth one after another using the common date edit.

REQ-F-080: [Unwanted] If the year part of a date is blank or unfilled, then the system shall start the date as invalid ('000'), flag an input error, mark the year blank ('B'), record '<field> : Year must be supplied.' when no message is pending, and skip the remaining year checks.

REQ-F-081: [Unwanted] If the supplied year part of a date is not numeric, then the system shall flag an input error, mark the year not valid ('0'), record '<field> must be 4 digit number.' when no message is pending, and skip the remaining year checks.

REQ-F-082: [Event-driven] When the numeric year's century is checked, the system shall mark the year valid when the century is 20 or 19, and otherwise flag an input error, mark the year not valid ('0'), record '<field> : Century is not valid.' when no message is pending, and skip the rest of the year check.

REQ-F-083: [Unwanted] If the month part of a date is empty or blank, then the system shall flag an input error, mark the month blank ('B'), record '<field name> : Month must be supplied.' when no other message is pending, and skip the remaining month checks.

REQ-F-084: [Unwanted] If the supplied month is outside 1 through 12 or its text is not numeric, then the system shall flag an input error, mark the month invalid ('0'), record '<field name>: Month must be a number between 1 and 12.' when no earlier message exists, and skip the remaining month checks.

REQ-F-085: [Event-driven] When the supplied month is within 1 through 12 and its text converts to a number, the system shall store the numeric month for the later day-in-month and leap-year checks and flag the month as valid.

REQ-F-086: [Unwanted] If the day part of a date is low-values or spaces, then the system shall flag an input error, set the day status to blank ('B'), record '<field name> : Day must be supplied.' when no earlier message is pending, and skip the remaining day checks.

REQ-F-087: [Unwanted] If the supplied day part of a date is not numeric, then the system shall flag an input error, set the day status to not-ok ('0'), record '<field name>:day must be a number between 1 and 31.' when no earlier message is pending, and skip the remaining day checks; a numeric day shall be stored as the day number.

REQ-F-088: [Event-driven] When the numeric day is checked against 1 through 31, the system shall mark the day valid when within range, and otherwise flag an input error, set the day status to not-ok ('0'), and record '<field name>:day must be a number between 1 and 31.' when no earlier message is pending.

REQ-F-089: [Unwanted] If the month is not 1, 3, 5, 7, 8, 10 or 12 and the day is 31, then the system shall flag an input error, mark the day and month invalid, record the field name followed by ':Cannot have 31 days in this month.' when no message is already set, and end the date edit.

REQ-F-090: [Unwanted] If the month is February (2) and the day is 30, then the system shall flag an input error, mark the day and month invalid, record the field name followed by ':Cannot have 30 days in this month.' when no message is already set, and end the date edit.

REQ-F-091: [Event-driven] When the month is February (2) and the day is 29, the system shall divide the four-digit year by 400 when the year within the century is 0 and by 4 otherwise, and accept the date when the remainder is zero.

REQ-F-092: [Unwanted] If the remainder of the 29 February leap-year division is not zero, then the system shall flag an input error, mark the day, month and year invalid, record the field name followed by ':Not a leap year.Cannot have 29 days in this month.' when no message is already set, and end the date edit.

REQ-F-093: [Unwanted] If the combined date validity flags are not all valid after the day-month-year consistency checks, then the system shall end the date check without further verification; otherwise it shall continue to the next date verification step.

REQ-F-094: [Event-driven] When a date has passed the year, month and day edits, the system shall clear the validation result area and submit the date with the format mask 'YYYYMMDD' to the date validation service, receiving the validation result.

REQ-F-095: [Unwanted] If the severity returned by the date validation service is not 0, then the system shall flag the input in error and record '<field> validation error Sev code: <severity> Message code: <message number>' when no message is pending.


---


## 7. Calendar Date Validation Service
As a calling function, I want a date checked against a format mask and a readable verdict returned so that date errors can be reported consistently.

### Requirements

REQ-F-096: [Ubiquitous] The system shall, on each call, reset the validation message and blank its tested-date portion, perform the date validation, and return the completed message holding the severity, message number, verdict text, tested date and mask used to the caller's result area.

REQ-F-097: [Ubiquitous] The system shall prepare the caller's date and format mask, copy both into the message as the tested date and mask used, set the Lillian day number to 0, submit the date and mask to the external date conversion service, and record the returned severity and message number in the validation message.

REQ-F-098: [Event-driven] When the conversion feedback token is all zeros (X'0000000000000000'), the system shall set the 15-character validation verdict to 'Date is valid'.

REQ-F-099: [Unwanted] If the conversion feedback is the insufficient-data condition (X'000309CB59C3C5C5'), then the system shall set the validation verdict to 'Insufficient'.

REQ-F-100: [Unwanted] If the conversion feedback is the bad-date-value condition (X'000309CC59C3C5C5'), then the system shall set the validation verdict to 'Datevalue error'.

REQ-F-101: [Unwanted] If the conversion feedback is the invalid-era condition (X'000309CD59C3C5C5'), then the system shall set the validation verdict to 'Invalid Era    '.

REQ-F-102: [Unwanted] If the conversion feedback is the unsupported-range condition (X'000309D159C3C5C5'), then the system shall set the validation verdict to 'Unsupp. Range  '.

REQ-F-103: [Unwanted] If the conversion feedback is the invalid-month condition (X'000309D559C3C5C5'), then the system shall set the validation verdict to 'Invalid month  '.

REQ-F-104: [Unwanted] If the conversion feedback is the bad-picture-string condition (X'000309D659C3C5C5'), then the system shall set the validation verdict to 'Bad Pic String '.

REQ-F-105: [Unwanted] If the conversion feedback is the non-numeric-data condition (X'000309D859C3C5C5'), then the system shall set the validation verdict to 'Nonnumeric data'.

REQ-F-106: [Unwanted] If the conversion feedback is the year-in-era-zero condition (X'000309D959C3C5C5'), then the system shall set the validation verdict to 'YearInEra is 0 '.

REQ-F-107: [Unwanted] If the conversion feedback matches neither the all-zero valid condition nor any of the eight recognised error conditions, then the system shall set the validation verdict to 'Date is invalid'.


---


## 8. Confirmed Save of Account and Customer
As an operator, I want confirmed changes written to both the account and customer records only when nobody else changed them so that updates are not lost or overwritten.

### Requirements

REQ-F-108: [Unwanted] If the account record cannot be read from the Acctdat file with an update lock using the account identifier as key, then the system shall record 'Could not lock account record for update' when no other message is pending and stop the save.

REQ-F-109: [Unwanted] If the customer record cannot be read from the Custdat file with an update lock using the customer identifier held in the context as key, then the system shall record 'Could not lock customer record for update' when no other message is pending and stop the save.

REQ-F-110: [Unwanted] If any stored account or customer value differs from the originally fetched snapshot value, then the system shall set 'Record changed by some one else. Please review' and stop the save without writing.

REQ-F-111: [Event-driven] When no concurrent change was detected after both records were locked, the system shall assemble the updated account record (account ID, active status, current balance, credit limit, cash credit limit, cycle credit, cycle debit, group ID, and open, expiry and reissue dates formatted as year '-' month '-' day) and the updated customer record (ID, names, address lines, state, country, ZIP, SSN, government ID, EFT account, primary holder indicator, FICO score, phone numbers formatted as '(' area code ')' exchange '-' line number, and date of birth formatted as year '-' month '-' day).

REQ-F-112: [Unwanted] If writing the updated account record to the Acctdat file does not succeed, then the system shall record 'Update of record failed' and stop the save before the customer is written; otherwise it shall continue to update the customer.

REQ-F-113: [Unwanted] If writing the updated customer record to the Custdat file does not succeed, then the system shall record 'Update of record failed' and end the save; otherwise the save shall complete with the customer updated.


### Non-Functional Requirements

REQ-N-001: [State-driven] While both the account and customer records are held for update, the system shall compare the stored account active status, current balance, credit limit, cash credit limit, cycle credit and debit, open, expiry and reissue date parts, and group identifier (ignoring case), and the stored customer names, address lines 1-3, state and country (ignoring case), ZIP, both phone numbers, SSN, government ID (ignoring case), date of birth parts, EFT account, primary holder indicator and FICO score against the originally fetched values before any write.

REQ-N-002: [Ubiquitous] The system shall obtain an update lock on the account record and then on the customer record before comparing or writing either record.


---


## 9. Screen Messaging and Presentation
As an operator, I want the screen to show the right values and guidance message for each stage so that I know what to do next.

### Requirements

REQ-F-114: [Event-driven] When the account update screen is prepared on first entry, the system shall place no values on the screen; on re-entry it shall show the account id blank when the account id is zero and the account filter is valid, and otherwise show the entered id.

REQ-F-115: [Event-driven] When the account update screen is prepared on re-entry, the system shall blank all fields when details are not yet fetched or the account id is zero, display the originally fetched values when details are being shown ('S') or in any other state, and display the operator's updated values when changes were made ('E', 'N', 'C', 'L' or 'F').

REQ-F-116: [Event-driven] When the account update function is entered for the first time, the system shall set the information message to 'Enter or update id of account to update'.

REQ-F-117: [Complex] While the function is not on its first entry, when the account details have not yet been retrieved, the system shall set the information message to 'Enter or update id of account to update'.

REQ-F-118: [Event-driven] When it is not a first entry, details are fetched, and the update stage is show details ('S') or changes not ok ('E'), the system shall set the information message to 'Update account details presented above.'.

REQ-F-119: [Event-driven] When it is not a first entry and the update stage is changes validated but not confirmed ('N'), the system shall set the information message to 'Changes validated.Press F5 to save'.

REQ-F-120: [Event-driven] When it is not a first entry and the update stage is changes saved ('C'), the system shall set the information message to 'Changes committed to database'.

REQ-F-121: [Unwanted] If it is not a first entry and the update stage is lock error ('L') or update failed ('F'), then the system shall set the information message to 'Changes unsuccessful. Please try again'.

REQ-F-122: [Complex] While the function is not on first entry, details have been fetched, and the update stage is not 'S', 'E', 'N', 'C', 'L' or 'F', when no information message is pending, the system shall default the information message to 'Enter or update id of account to update'.


### Open Questions

OQ-001: The customer read records a not-found message but its not-found indicator assignment is disabled in the legacy logic, while retrieval is stated to stop when the customer is not found; should a missing customer explicitly halt retrieval and block editing? — Owner: business analyst, account servicing

OQ-002: The account record is written before the customer record, and a failed customer write ends the save with no stated reversal of the account write; must the modernized save treat both writes as a single all-or-nothing unit? — Owner: solution architect

OQ-003: Only sample entries of the valid state/ZIP prefix list are stated ('AA34', 'CA90', 'NY10', 'TX75', 'WY83'); what is the authoritative full list and its maintenance source? — Owner: data governance

OQ-004: The valid North American general purpose area code list is stated only by its endpoints ('201', '202', '203' ... '985', '986', '989'); what is the authoritative full list and how is it kept current? — Owner: data governance

OQ-005: After the date validation service returns a non-zero severity, the date is still stated to be marked valid at the common exit; is the date intended to be treated as valid in that case, or is this a legacy defect? — Owner: business analyst, account servicing

OQ-006: The customer identifier entry is captured and compared for changes although it is stated to be not editable; should the modernized screen allow the customer identifier to be changed? — Owner: product owner

OQ-007: The account number error message states 'must be a 11 digit Non-Zero Number' but the stated checks cover only blank, non-numeric and zero values; should an 11-digit length be enforced? — Owner: business analyst, account servicing


---


## 10. Account Update Request Handling
As an account administration operator, I want the account update interaction to accept only keys that make sense in the current update state and to route my submissions to input processing so that I can correct or confirm account and customer changes safely.

### Requirements

REQ-F-123: [Event-driven] When the operator presses a key during an account update, the system shall accept the key as pressed only in these cases: Enter; PF3; PF5 while changes are validated but not yet confirmed ('N'); or PF12 after the account details have been fetched.

REQ-F-124: [Unwanted] If the operator presses a key other than Enter or PF3, presses PF5 while changes are not awaiting confirmation ('N'), or presses PF12 before the account details are fetched, then the system shall treat the key as Enter.

REQ-F-125: [Event-driven] When the key is not PF3, the session is not a first entry with details not fetched, the session is not an arrival from the menu without re-entry, and the changes are neither saved ('C') nor failed ('L' or 'F'), the system shall capture the operator's screen entries, edit the entered account and customer data, and then decide the next update action from the update state.

REQ-F-126: [Complex] While the account details are fetched, PF12 was not pressed, and the details are not merely being shown ('S'), when the update state is changes-not-OK ('E') or changes-OK-not-confirmed ('N') without PF5, the system shall take no further action so that the details are shown again for correction or confirmation.


---


## 11. Account Update Entry Capture
As an account administration operator, I want my entries interpreted with a consistent "not supplied" convention so that I can leave fields untouched or blank and have only real entries staged as new values.

### Requirements

REQ-F-127: [Event-driven] When the operator submits the account update screen, the system shall treat an account number entry of '*' or blank as not supplied and set both the working account identifier and the staged new account identifier to empty; otherwise the system shall set both to the entered value.

REQ-F-128: [State-driven] While the account details have not yet been fetched, the system shall capture no field other than the account number from the submitted screen.

REQ-F-129: [Event-driven] When the operator submits the account update screen, the system shall, for each of the account active status, the account group code, the open date year, month and day, the expiry date year, month and day, and the reissue date year, month and day, clear the matching staged new value when the entry is '*' or blank, and otherwise stage the entered value.

REQ-F-130: [Event-driven] When the operator submits the account update screen, the system shall, for each of the customer identifier, first name, middle name, last name, the three social security number parts, the date of birth year, month and day, the government-issued identifier, the electronic funds transfer code (staged as the new funds transfer account identifier), the primary holder indicator, and the FICO credit score, clear the matching staged new value when the entry is '*' or blank, and otherwise stage the entered value.

REQ-F-131: [Event-driven] When the operator submits the account update screen, the system shall, for each of address line one, address line two, city (staged as new address line three), state code, country code, and ZIP code, mark the matching staged new value as not supplied (empty) when the entry is '*' or blank, and otherwise stage the entered value.

REQ-F-132: [Event-driven] When the operator submits the account update screen, the system shall, for each of the area code, exchange and line number of phone 1 and of phone 2, mark the matching staged part of the primary or secondary phone number as not supplied (empty) when the entry is '*' or blank, and otherwise stage the entered part.

REQ-F-133: [Event-driven] When the operator submits a credit limit, cash credit limit, current balance, current cycle credit or current cycle debit entry of '*' or blank, the system shall treat the amount as not supplied and clear the staged amount text.

REQ-F-134: [Event-driven] When the operator submits a credit limit, cash credit limit, current balance, current cycle credit or current cycle debit entry that is neither '*' nor blank, the system shall stage the entry as text and, when that text is a valid currency-formatted number, set the matching new numeric amount to its numeric value.

REQ-F-135: [Unwanted] If a staged credit limit, cash credit limit, current balance, current cycle credit or current cycle debit text is not a valid currency-formatted number, then the system shall leave the matching new numeric amount unconverted and unassigned, leaving rejection to the signed monetary amount edit.


### Open Questions

OQ-008: The customer identifier entry is captured and staged like any other field, yet a source comment states it is actually not editable. Should the modernized system allow the operator to change the customer identifier? — Owner: account administration business owner


---


## 12. Change Detection and Edit Outcome
As an account administration operator, I want my staged entries compared with the previously shown details and validated only when something changed so that I am asked to confirm only real, valid changes.

### Requirements

REQ-F-136: [Event-driven] When the submitted entries are to be edited, the system shall first mark the input as acceptable and, if the account details have not been fetched, end editing without validating any field.

REQ-F-137: [Event-driven] When the new details are compared with the previously shown details, the system shall start by assuming no changes and compare the account data first: account identifier, active status (case-insensitive), current balance, credit limit, cash limit, open, expiry and reissue dates, cycle credit, cycle debit, and group identifier (trimmed, case-insensitive), recording that a change has occurred and stopping the comparison at the first difference.

REQ-F-138: [Event-driven] When no account data difference is found, the system shall compare the old and new customer data, comparing customer identifier, first, middle and last name, address lines 1-3, state, country, ZIP, government identifier and primary holder indicator trimmed and case-insensitively, and comparing the six phone parts, SSN, date of birth, funds transfer account identifier and FICO score exactly, recording that a change has occurred on any difference and otherwise recording that no changes were found.

REQ-F-139: [Event-driven] When the comparison finds no changes ('0'), or the update state is changes-OK-not-confirmed ('N') or changes-done ('C'), the system shall end editing with the input marked acceptable, without validating any field.

REQ-F-140: [Event-driven] When the field edits of the changed details are about to run, the system shall set the update state to changes-not-OK ('E') before those field edits run, so that the state remains 'E' unless all field edits complete without any input error.

REQ-F-141: [Complex] While account details are fetched and changes have been entered, when the changed details are submitted for editing, the system shall apply the field-specific edit to each staged account and customer field and flag an input error for any field that fails.

REQ-F-142: [Event-driven] When changed account data requires editing, the system shall validate the new open date, the new expiry date, the new reissue date and the new customer date of birth one after another using the common CCYYMMDD date edit.

REQ-F-143: [Event-driven] When the changed account fields are edited, the system shall apply the yes/no edit to the active status and the signed monetary amount edit to the credit limit, cash limit, current balance, cycle credit and cycle debit.

REQ-F-144: [Event-driven] When the changed customer name and address fields are edited, the system shall require first name (25 characters) and last name (25 characters) as required alphabetic fields, middle name (25 characters) as an optional alphabetic field, address line 1 (50 characters) as mandatory, state (2 characters), city/address line 3 (50 characters) and country (3 characters) as required alphabetic fields, and ZIP (5 characters) as a required non-zero numeric field.

REQ-F-145: [Event-driven] When the state code passes the required alphabetic edit, the system shall also check it against the valid US state codes and retain the state result for the state and ZIP cross-check, and the system shall likewise retain the ZIP result.

REQ-F-146: [Event-driven] When the changed customer identity and contact fields are edited, the system shall apply the SSN edit to the SSN, the US phone edit to phone numbers 1 and 2, the required non-zero numeric edit to the funds transfer account (10 characters), and the yes/no edit to the primary holder indicator.

REQ-F-147: [Event-driven] When the changed customer date of birth and FICO score are edited, the system shall require the date of birth to be a valid date and, if valid, not in the future, and shall require the FICO score to be a 3-digit non-zero number and, if so, within the allowed range.

REQ-F-148: [Event-driven] When all field edits of the changed details have completed and any input error was found, the system shall keep the update state as changes-not-OK ('E') and not accept the changes.

REQ-F-149: [Event-driven] When all field edits of the changed details have completed and no input error was found, the system shall set the update state to changes-OK-not-confirmed ('N').


---


## 13. Account and Customer Field Edits
As an account administration operator, I want each changed field checked against its business format so that only well-formed account and customer details are accepted for confirmation.

### Requirements

REQ-F-150: [Unwanted] If a mandatory field such as address line 1 is empty, all spaces, or blank after trimming over its given length, then the system shall flag an input error for the missing mandatory value.

REQ-F-151: [Unwanted] If a yes/no indicator (active status or primary holder indicator) is empty, spaces or zero, then the system shall flag an input error as not supplied.

REQ-F-152: [Unwanted] If a supplied yes/no indicator is not 'Y' or 'N', then the system shall flag an input error; 'Y' and 'N' pass.

REQ-F-153: [Unwanted] If a required alphabetic field (first or last name, state, city, country) is empty or blank, then the system shall flag an input error and set the alphabetic status to blank ('B').

REQ-F-154: [Unwanted] If a supplied required alphabetic field contains characters other than upper-case letters, lower-case letters and spaces, then the system shall flag an input error and set the alphabetic status to not OK ('0'); otherwise the system shall mark the field valid.

REQ-F-155: [Unwanted] If a supplied optional alphabetic field such as the middle name contains characters other than letters and spaces, then the system shall flag an input error; an empty or blank value shall be accepted without error.

REQ-F-156: [Unwanted] If a required numeric field (FICO score, ZIP, funds transfer account, SSN parts) is empty or blank over its given length, then the system shall flag an input error and set the status to blank ('B').

REQ-F-157: [Unwanted] If a supplied required numeric field is not all digits or has a numeric value of zero, then the system shall flag an input error and set the status to not OK ('0'); otherwise the system shall mark the field valid.

REQ-F-158: [Unwanted] If a monetary amount (credit limit, cash limit, balance, cycle credit, cycle debit) is empty or spaces, including an amount entered as '*', or is not a valid currency-formatted number, then the system shall flag an input error; valid formatted amounts pass.

REQ-F-159: [Unwanted] If the customer state code is not one of AL, AK, AZ, AR, CA, CO, CT, DE, FL, GA, HI, ID, IL, IN, IA, KS, KY, LA, ME, MD, MA, MI, MN, MS, MO, MT, NE, NV, NH, NJ, NM, NY, NC, ND, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VT, VA, WA, WV, WI, WY, DC, AS, GU, MP, PR, VI, then the system shall flag an input error and set the state status to not OK ('0').

REQ-F-160: [Complex] While both the state code and the ZIP code have passed their individual edits, when the 4-character combination of state code plus the first two ZIP digits is not one of AA34; AE90-AE98; AK99; AL35; AL36; AP96; AR71; AR72; AS96; AZ85; AZ86; CA90-CA96; CO80; CO81; CT60-CT69; DC20; DC56; DC88; DE19; FL32; FL33; FL34; FM96; GA30; GA31; GA39; GU96; HI96; IA50; IA51; IA52; ID83; IL60; IL61; IL62; IN46; IN47; KS66; KS67; KY40; KY41; KY42; LA70; LA71; MA10-MA27; MA55; MD20; MD21; ME39-ME49; MH96; MI48; MI49; MN55; MN56; MO63; MO64; MO65; MO72; MP96; MS38; MS39; MT59; NC27; NC28; ND58; NE68; NE69; NH30-NH38; NJ70-NJ89; NM87; NM88; NV88; NV89; NY50; NY54; NY63; NY10-NY14; OH43; OH44; OH45; OK73; OK74; OR97; PA15-PA19; PR60-PR79; PR90-PR98; PW96; RI28; RI29; SC29; SD57; TN37; TN38; TX73; TX75-TX79; TX88; UT84; VA20; VA22; VA23; VA24; VI80; VI82-VI85; VT50-VT54; VT56-VT59; WA98; WA99; WI53; WI54; WV24; WV25; WV26; WY82; WY83 (ranges denote every consecutive value), the system shall flag an input error for the inconsistent state and ZIP code.

REQ-F-161: [Unwanted] If the first SSN part (3 digits) is missing, non-numeric or zero, or, having passed that check, is 0, 666 or 900 through 999, then the system shall flag an input error.

REQ-F-162: [Unwanted] If the second SSN part (2 digits) or the third SSN part (4 digits) is missing, non-numeric or zero, then the system shall flag an input error.

REQ-F-163: [Complex] While the FICO score has been confirmed as a non-zero number, when the score is outside 300 through 850, the system shall flag an input error.

REQ-F-164: [Unwanted] If the customer's date of birth is today or later than today, compared as day numbers against the current date, then the system shall flag an input error.

REQ-F-165: [Event-driven] When a phone number's area code and prefix are both blank or empty, and either the area code is blank or the line number is empty, the system shall treat the phone number as not supplied and skip the remaining phone checks without raising an input error.

REQ-F-166: [Unwanted] If a supplied phone area code is blank or empty, is not numeric, equals 0, or, after trimming, is not in the declared general-purpose area code list ('201', '202', '203' up to '985', '986', '989'), then the system shall mark the input in error, skip the remaining area code checks, and continue with the prefix check.

REQ-F-167: [Unwanted] If the phone prefix is blank or empty, is not numeric, or equals 0, then the system shall mark the input in error at the first failing check and continue with the line number check.

REQ-F-168: [Unwanted] If the phone line number is blank or empty, is not numeric, or equals 0, then the system shall mark the input in error at the first failing check and end the phone validation; a non-zero numeric line number shall complete the phone validation without an error.


### Open Questions

OQ-009: The phone "not supplied" condition requires the area code and prefix to be blank and either the area code blank or the line number empty, which means a phone number with only a line number entered is treated as not supplied. Is this intended, or should an entered line number alone trigger validation? — Owner: account administration business owner

OQ-010: The general-purpose area code list is declared as a list from '201' through '989' but only its endpoints are stated here. The full list of valid area codes must be confirmed for the modernized system. — Owner: account administration business owner


---


## 14. Calendar Date Edits
As an account administration operator, I want every entered date checked for valid year, month and day and for calendar consistency so that impossible dates are rejected.

### Requirements

REQ-F-169: [Event-driven] When a date is submitted for validation, the system shall start with the date flags set to invalid ('000') and then check the four-digit year.

REQ-F-170: [Unwanted] If the year is empty or spaces, then the system shall flag an input error, mark the year blank ('B'), and end the year edit.

REQ-F-171: [Unwanted] If the year is not numeric, or its century is neither 20 nor 19, then the system shall flag an input error, mark the year not OK ('0'), and end the year edit; otherwise the system shall mark the year valid.

REQ-F-172: [Unwanted] If the month is empty or spaces, then the system shall flag an input error, mark the month blank ('B'), and end the month edit.

REQ-F-173: [Unwanted] If the month is outside 1 through 12 or is not numeric, then the system shall flag an input error, mark the month not OK ('0'), and end the month edit; otherwise the system shall store its numeric value and mark the month valid.

REQ-F-174: [Unwanted] If the day is empty or spaces, then the system shall flag an input error, mark the day blank ('B'), and end the day edit.

REQ-F-175: [Unwanted] If the day is not numeric or its numeric value is outside 1 through 31, then the system shall flag an input error, mark the day not OK ('0'), and end the day edit; otherwise the system shall mark the day valid.

REQ-F-176: [Unwanted] If the day is 31 and the month is not 1, 3, 5, 7, 8, 10 or 12, then the system shall mark the input in error, flag the day and the month as not valid ('0'), and end the date check.

REQ-F-177: [Unwanted] If the month is February (2) and the day is 30, then the system shall mark the input in error, flag the day and the month as not valid ('0'), and end the date check.

REQ-F-178: [Event-driven] When the month is February (2) and the day is 29, the system shall divide the four-digit year by 400 when the year within the century is 0, and otherwise by 4, and accept the date at this step when the remainder is zero.

REQ-F-179: [Unwanted] If the month is February (2), the day is 29, and the leap-year division leaves a non-zero remainder, then the system shall mark the input in error, flag the day, month and year as not valid ('0'), and end the date check.

REQ-F-180: [Event-driven] When the day-month-year consistency checks have completed, the system shall end the date check without further verification if the combined date flags are not all valid, and otherwise continue to the next date verification step.

REQ-F-181: [Event-driven] When a date has passed the year, month and day edits, the system shall clear the validation result, submit the date in CCYYMMDD form with the format mask 'YYYYMMDD' to the date validation service, and receive the validation result.

REQ-F-182: [Unwanted] If the severity returned by the date validation service is not 0, then the system shall flag an input error for the date.


### Open Questions

OQ-011: After the date validation service returns, the date flags are marked valid regardless of whether the returned severity was 0. Since later checks (for example the date of birth future-date check) depend on the date being marked valid, should a non-zero severity instead leave the date marked invalid? — Owner: account administration business owner


---


## 15. Date Validation Service
As a calling function, I want a reusable date validation service that checks a date against a format mask and returns a readable verdict so that callers can reject bad dates consistently.

### Requirements

REQ-F-183: [Ubiquitous] The system shall, on each call of the date validation service, reset the validation message, blank the tested-date portion, perform the date validation for the caller's date and format mask, and return the completed validation message (severity, message number, verdict text, tested date and mask used) to the caller's result area.

REQ-F-184: [Ubiquitous] The system shall prepare the date to test and the format mask from the caller's date and mask, record both in the message as the tested date and the mask used, submit them to the date conversion service with the day-number output set to 0, and record the returned severity and message number in the validation message.

REQ-F-185: [Event-driven] When the date conversion feedback token is all zeros (X'0000000000000000'), the system shall set the 15-character validation verdict to 'Date is valid'.

REQ-F-186: [Unwanted] If the date conversion feedback is the insufficient-data condition (X'000309CB59C3C5C5'), then the system shall set the validation verdict to 'Insufficient'.

REQ-F-187: [Unwanted] If the date conversion feedback is the bad-date-value condition (X'000309CC59C3C5C5'), then the system shall set the validation verdict to 'Datevalue error'.

REQ-F-188: [Unwanted] If the date conversion feedback is the invalid-era condition (X'000309CD59C3C5C5'), then the system shall set the validation verdict to 'Invalid Era    '.

REQ-F-189: [Unwanted] If the date conversion feedback is the unsupported-range condition (X'000309D159C3C5C5'), then the system shall set the validation verdict to 'Unsupp. Range  '.

REQ-F-190: [Unwanted] If the date conversion feedback is the invalid-month condition (X'000309D559C3C5C5'), then the system shall set the validation verdict to 'Invalid month  '.

REQ-F-191: [Unwanted] If the date conversion feedback is the bad-picture-string condition (X'000309D659C3C5C5'), then the system shall set the validation verdict to 'Bad Pic String ', indicating the supplied format mask is not acceptable.

REQ-F-192: [Unwanted] If the date conversion feedback is the non-numeric-data condition (X'000309D859C3C5C5'), then the system shall set the validation verdict to 'Nonnumeric data'.

REQ-F-193: [Unwanted] If the date conversion feedback is the year-in-era-zero condition (X'000309D959C3C5C5'), then the system shall set the validation verdict to 'YearInEra is 0 '.

REQ-F-194: [Unwanted] If the date conversion feedback matches neither the all-zero valid condition nor any of the eight recognised error conditions, then the system shall set the validation verdict to 'Date is invalid'.


---


## 16. Account and Customer Profile View
As an operator, I want to enter an account number and view that account's financial details and its customer's personal details so that I can review the account and customer profile in one inquiry.

### Requirements

REQ-F-195: [Event-driven] When the operator presses PF3, the system shall navigate to the destination function named in the navigation context, pass the navigation context along, and end this interaction.

REQ-F-196: [Event-driven] When PF3 was not pressed and the account view is entered for the first time, the system shall show the account view screen so the operator can enter the selection criteria, and then end the interaction.

REQ-F-197: [Event-driven] When PF3 was not pressed and the account view is re-entered, the system shall receive and validate the operator's input.

REQ-F-198: [Unwanted] If validation of the re-entered input fails, then the system shall show the account view screen again without performing any lookup.

REQ-F-199: [Event-driven] When validation of the re-entered input passes, the system shall retrieve the account and customer information for the entered account and then show the account view screen.

REQ-F-200: [Event-driven] When input editing begins, the system shall first assume the input is valid and, if the entered account number is an asterisk ('*') or blank, treat it as not supplied by clearing the working account number to an empty value.

REQ-F-201: [Event-driven] When input editing begins and the entered account number is neither '*' nor blank, the system shall stage the entered value as the working account number for validation.

REQ-F-202: [Unwanted] If the staged account number is empty or blank, then the system shall flag an input error, mark the account filter blank, set the return message to 'Account number not provided' if no message is set yet, set the context account number to zero, and stop editing the account field.

REQ-F-203: [Unwanted] If the staged account number is not numeric or equals zero, then the system shall flag an input error, mark the account filter invalid, set the return message to 'Account Filter must  be a non-zero 11 digit number' if no message is set yet, and set the context account number to zero.

REQ-F-204: [Event-driven] When the staged account number is numeric and non-zero, the system shall accept it as the context account number to look up and mark the account filter valid.

REQ-F-205: [Event-driven] When account field editing completes and the account filter is blank, the system shall set the return message to 'No input received'.

REQ-F-206: [Event-driven] When retrieval begins for a validated account number, the system shall clear the info message and first read the Account cross-reference index (CXACAIX) by the validated account number.

REQ-F-207: [Event-driven] When the Account cross-reference index read by account number succeeds, the system shall store the linked customer id in the navigation context.

REQ-F-208: [Unwanted] If no Account cross-reference index record is found for the account number, then the system shall mark the account filter invalid and, when no message exists yet, set the return message to 'Account:<id> not found in Cross ref file.  Resp:<resp> Reas:<reason>'.

REQ-F-209: [Unwanted] If the Account cross-reference index read fails for any reason other than not found, then the system shall mark the account filter invalid and set the return message to 'File Error: READ on <file> returned RESP <resp>,RESP2 <reason>'.

REQ-F-210: [Unwanted] If the Account cross-reference index lookup leaves the account filter invalid, then the system shall stop retrieval without reading the account master or customer master.

REQ-F-211: [Event-driven] When the Account cross-reference index lookup leaves the account filter valid, the system shall read the Acctdat file (ACCTDAT) by account number and, on success, flag the account as found in the account master.

REQ-F-212: [Unwanted] If no Acctdat file record is found for the account number, then the system shall mark the account filter invalid and, when no message exists yet, set the return message to 'Account:<id> not found in Acct Master file.Resp:<resp> Reas:<reason>'.

REQ-F-213: [Unwanted] If the Acctdat file read fails for any reason other than not found, then the system shall mark the account filter invalid and set the return message to file error text naming the READ operation and the account file.

REQ-F-214: [Unwanted] If the return message after the account master read reads 'Did not find this account in account master file', then the system shall stop retrieval without reading the customer master.

REQ-F-215: [Event-driven] When retrieval has not been stopped after the account master read, the system shall read the Custdat file (CUSTDAT) by the customer id obtained from the Account cross-reference index and, on success, flag the customer as found in the customer master.

REQ-F-216: [Unwanted] If no Custdat file record is found for the customer id, then the system shall, when no message exists yet, set the return message to 'CustId:<id> not found in customer master.Resp: <resp> REAS:<reason>' without changing the account filter flag.

REQ-F-217: [Unwanted] If the Custdat file read fails for any reason other than not found, then the system shall set the return message to file error text naming the READ operation and the customer file without changing the account filter flag.

REQ-F-218: [Event-driven] When the account view screen is prepared on first entry with no caller data, the system shall set the info message to 'Enter or update id of account to display'.

REQ-F-219: [Event-driven] When the account view screen is prepared other than on first entry with no caller data, the system shall show the account number field empty if the account filter was blank and otherwise show the entered account number.

REQ-F-220: [State-driven] While preparing the account view screen, when no info message exists, the system shall set the info message to 'Enter or update id of account to display'.

REQ-F-221: [Ubiquitous] The system shall display the return message in the error message area and the info message in the info message area of the account view screen.

REQ-F-222: [Event-driven] When the account was found in the account master or the customer was found in the customer master, the system shall display the account active status, current balance, credit limit, cash credit limit, current-cycle credit, current-cycle debit, open date, expiration date, reissue date, and group id.

REQ-F-223: [Event-driven] When the customer was found in the customer master, the system shall display the customer id; social security number formatted as three digits, '-', two digits, '-', four digits; FICO score; date of birth; first, middle and last names; address lines one to three with line three shown in the city field; state, ZIP and country codes; both phone numbers; government-issued id; EFT account id; and primary cardholder indicator.


### Open Questions

OQ-012: Retrieval stops after the account master read only when the return message reads 'Did not find this account in account master file', but the account-not-found branch sets the message 'Account:<id> not found in Acct Master file.Resp:<resp> Reas:<reason>'; the stop condition may therefore never be met, and the customer master read may proceed after an account-not-found. Should the modernized system stop retrieval whenever the account is not found? — Owner: business analyst / account servicing product owner

OQ-013: The validation error message states 'Account Filter must  be a non-zero 11 digit number', but the validation only checks that the value is numeric and non-zero. Should the modernized system enforce an exact length of 11 digits, and should the double space in the message be preserved? — Owner: account servicing product owner

OQ-014: When the account number is not supplied, the return message is set to 'Account number not provided' if no message exists, and the cross-field check then sets the return message to 'No input received' whenever the account filter is blank. Which message should the operator see in this case? — Owner: business analyst

OQ-015: Account details are displayed when either the account or the customer was found, and customer-master failures do not change the account filter flag. Should account details be shown alongside a customer-not-found or customer file error message, and is display of account details when only the customer was found intended? — Owner: account servicing product owner


---


## 17. Online Bill Payment Processing
As a cardholder-servicing user, I want to pay an account's full current balance online from the bill payment screen so that the payment is recorded as a transaction and the account balance is reduced.

### Requirements

REQ-F-224: [Event-driven] When the bill payment function is entered for the first time (not a re-entry) with caller data present, the system shall reset the error state to no error, clear the message, and clear the bill payment screen.

REQ-F-225: [Event-driven] When the bill payment function is entered for the first time with caller data present and the caller has supplied a pre-selected account (not blank or low-values), the system shall use that account as the entered account ID, run payment processing at once, and then display the bill payment screen.

REQ-F-226: [Unwanted] If the entered account ID is blank or low-values, then the system shall flag an error and display the message 'Acct ID can NOT be empty...'.

REQ-F-227: [Ubiquitous] The system shall begin payment processing with the payment marked as not confirmed.

REQ-F-228: [Complex] While the account ID has passed validation, when the confirmation entry is 'Y' or 'y', the system shall mark the payment as confirmed and retrieve the account using the entered account ID.

REQ-F-229: [Complex] While the account ID has passed validation, when the confirmation entry is 'N' or 'n', the system shall clear the screen and flag an error so that no payment is made.

REQ-F-230: [Complex] While the account ID has passed validation, when the confirmation entry is blank or low-values, the system shall retrieve the account using the entered account ID without confirming the payment.

REQ-F-231: [Complex] While the account ID has passed validation, when the confirmation entry is any value other than 'Y', 'y', 'N', 'n', blank or low-values, the system shall flag an error and display the message 'Invalid value. Valid values are (Y/N)...'.

REQ-F-232: [Event-driven] When the confirmation entry has been interpreted, the system shall format the account's current balance and display it in the balance field of the bill payment screen.

REQ-F-233: [Event-driven] When an account lookup is needed for a payment request, the system shall read the account from the account data store (ACCTDAT) for update by account ID and continue processing on success.

REQ-F-234: [Unwanted] If the account is not found in the account data store, then the system shall flag an error and display the message 'Account ID NOT found...'.

REQ-F-235: [Unwanted] If reading the account from the account data store fails for any reason other than not found, then the system shall flag an error and display the message 'Unable to lookup Account...'.

REQ-F-236: [Unwanted] If no error has been detected, an account ID was entered, and the account's current balance is zero or less, then the system shall flag an error and display the message 'You have nothing to pay...'.

REQ-F-237: [Complex] While no error has been detected, when the payment is not confirmed, the system shall display the message 'Confirm to make a bill payment...' on the bill payment screen.

REQ-F-238: [Complex] While no error has been detected, when the payment is confirmed, the system shall read the card cross-reference for the account from the account cross-reference index (CXACAIX) by account ID to obtain the card number.

REQ-F-239: [Unwanted] If no card cross-reference entry is found for the account ID, then the system shall display the message 'Account ID NOT found...'.

REQ-F-240: [Unwanted] If reading the card cross-reference fails for any reason other than not found, then the system shall display the message 'Unable to lookup XREF AIX file...'.

REQ-F-241: [Complex] While no error has been detected, when the payment is confirmed, the system shall search the transaction data store (TRANSACT) backward from the highest possible key, retrieve the most recently recorded transaction, and keep its transaction ID as the basis for the new transaction number.

REQ-F-242: [Unwanted] If the transaction data store contains no prior transaction, then the system shall set the latest transaction ID to zero so that the first bill payment is numbered 1.

REQ-F-243: [Ubiquitous] The system shall set the new bill payment transaction number to the latest recorded transaction ID plus 1.

REQ-F-244: [Event-driven] When a confirmed payment has a new transaction number, the system shall build a bill payment transaction with the new transaction ID; type '02'; category 2; source 'POS TERM'; description 'BILL PAYMENT - ONLINE'; amount equal to the account's full current balance; card number from the card cross-reference; merchant ID 999999999; merchant name 'BILL PAYMENT'; merchant city 'N/A'; merchant ZIP 'N/A'; and the current timestamp as both origination and processing timestamps.

REQ-F-245: [Event-driven] When the bill payment transaction has been built, the system shall write it to the transaction data store under its transaction ID.

REQ-F-246: [Event-driven] When the bill payment transaction is written successfully, the system shall clear the screen fields and display, in green, the message 'Payment successful.  Your Transaction ID is <TRAN-ID>.' with the new transaction ID.

REQ-F-247: [Event-driven] When the bill payment transaction has been recorded, the system shall calculate the account's new balance as the current balance minus the transaction amount and save the updated account to the account data store.


### Non-Functional Requirements

REQ-N-003: [Ubiquitous] The system shall retrieve the account for a payment request with update intent so that the account record read for balance checking is the record subsequently updated with the reduced balance.


### Open Questions

OQ-016: The transaction ID field type and length in the transaction data store are not stated; what format constraints apply to the generated bill payment transaction number? — Owner: data architecture team

OQ-017: The new transaction number is derived from the latest recorded transaction ID plus 1; no rule states how two concurrent payments are prevented from deriving the same number. Is uniqueness protection required in the modernized system? — Owner: payments architecture team

OQ-018: The transaction is written before the account balance is reduced, and no rule states what happens if the account save fails after the transaction write succeeds. Must the transaction write and balance update be committed as a single unit? — Owner: payments architecture team

OQ-019: No rule states whether a card cross-reference lookup failure flags an error that stops the payment from being recorded. What is the intended outcome? — Owner: business analyst, payments


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
