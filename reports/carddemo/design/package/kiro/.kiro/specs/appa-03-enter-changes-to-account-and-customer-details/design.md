# Design: Enter changes to account and customer details (APPA-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets a staff operator propose new values for an account's and its customer's details on the update screen, field by field. A field entered as '*' or left blank carries no value; every other entry is taken as the proposed value. It must never let the operator change the customer number, and must keep a typed amount exactly as typed, using it as a number only when it is a valid currency amount.

Runs as online. Journeys: J03.

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account active | radio | Yes / No | 'Account Status must be supplied.'; 'Account Status must be Y or N.' |  | APPA-REQ-F-017 |
| Open Date | date | Open Date as one date (picker or typed YYYY-MM-DD) | 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (years 1900-2099), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused |  | APPA-REQ-F-018 |
| Expiry Date | date | Expiry Date as one date (picker or typed YYYY-MM-DD) | 'Expiry Date : Year must be supplied.', 'Expiry Date must be 4 digit number.', 'Expiry Date : Century is not valid.' (years 1900-2099), 'Expiry Date : Month must be supplied.', 'Expiry Date: Month must be a number between 1 and 12.', 'Expiry Date : Day must be supplied.', 'Expiry Date:day must be a number between 1 and 31.', 'Expiry Date:Cannot have 31 days in this month.', 'Expiry Date:Cannot have 30 days in this month.', 'Expiry Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused |  | APPA-REQ-F-018 |
| Reissue Date | date | Reissue Date as one date (picker or typed YYYY-MM-DD) | 'Reissue Date : Year must be supplied.', 'Reissue Date must be 4 digit number.', 'Reissue Date : Century is not valid.' (years 1900-2099), 'Reissue Date : Month must be supplied.', 'Reissue Date: Month must be a number between 1 and 12.', 'Reissue Date : Day must be supplied.', 'Reissue Date:day must be a number between 1 and 31.', 'Reissue Date:Cannot have 31 days in this month.', 'Reissue Date:Cannot have 30 days in this month.', 'Reissue Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused |  | APPA-REQ-F-018 |
| Credit Limit | money | Credit Limit, signed amount with 2 decimals | Required: 'Credit Limit must be supplied.'; not an amount: 'Credit Limit is not valid'. Negative values and any size are accepted |  | APPA-REQ-F-019, APPA-REQ-F-020 |
| Cash Credit Limit | money | Cash Credit Limit, signed amount with 2 decimals | Required: 'Cash Credit Limit must be supplied.'; not an amount: 'Cash Credit Limit is not valid'. Negative values and any size are accepted |  | APPA-REQ-F-019 |
| Current Balance | money | Current Balance, signed amount with 2 decimals | Required: 'Current Balance must be supplied.'; not an amount: 'Current Balance is not valid'. Negative values and any size are accepted |  | APPA-REQ-F-019 |
| Current Cycle Credit | money | Current Cycle Credit, signed amount with 2 decimals | Required: 'Current Cycle Credit must be supplied.'; not an amount: 'Current Cycle Credit is not valid'. Negative values and any size are accepted |  | APPA-REQ-F-019 |
| Current Cycle Debit | money | Current Cycle Debit, signed amount with 2 decimals | Required: 'Current Cycle Debit must be supplied.'; not an amount: 'Current Cycle Debit is not valid'. Negative values and any size are accepted |  | APPA-REQ-F-019 |
| Customer ID | display | Read-only |  |  | APPA-REQ-F-021 |
| First name | text |  | 'First Name must be supplied.'; 'First Name can have alphabets only.' |  | APPA-REQ-F-014 |
| Middle name (optional) | text |  | 'Middle Name can have alphabets only.' |  | APPA-REQ-F-014 |
| Last name | text |  | 'Last Name must be supplied.'; 'Last Name can have alphabets only.' |  | APPA-REQ-F-014 |
| SSN | text | NNN-NN-NNNN in one field, masked until focused | Each part: '<part> must be supplied.', '<part> must be all numeric.', '<part> must not be zero.'; 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999' |  | APPA-REQ-F-015 |
| Date of Birth | date | Date of Birth as one date (picker or typed YYYY-MM-DD) | 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future ' |  | APPA-REQ-F-018 |
| Government-issued ID | text | Up to 20 characters |  |  | APPA-REQ-F-016 |
| Address line 1 | text |  | 'Address Line 1 must be supplied.' |  | APPA-REQ-F-013 |
| Address line 2 (optional) | text |  |  |  | APPA-REQ-F-013 |
| Country | display | Read-only |  |  | APPA-REQ-F-012 |
| Phone 1 (optional) | text | (AAA) BBB-CCCC in one field | Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero' |  | APPA-REQ-F-011 |
| Phone 2 (optional) | text | (AAA) BBB-CCCC in one field | Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero' |  | APPA-REQ-F-011 |
| EFT account ID | text | 10 digits | 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.', 'EFT Account Id must not be zero.' |  | APPA-REQ-F-016 |
| Primary card holder | radio | Yes / No | 'Primary Card Holder must be supplied.'; 'Primary Card Holder must be Y or N.' |  | APPA-REQ-F-016 |
| Review changes | button | Runs every field and cross-field check; when all pass opens the confirm dialog (the dialog replaces 'Changes validated.Press F5 to save') | Nothing changed: 'No change detected with respect to values fetched.' |  | APPA-REQ-F-009, APPA-REQ-F-010 |

Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).

## Data models

#### CSMSG02Y

File record of COACTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT01Y

File record of COACTUPC. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

#### CVACT03Y

File record of COACTUPC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COACTUPC. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |

- COCOM01Y (working storage of COACTUPC): see data-contracts.md.
- COTTL01Y (working storage of COACTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COACTUPC): see data-contracts.md.
- CSLKPCDY (working storage of COACTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COACTUPC): see data-contracts.md.
- CSSETATY (working storage of COACTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COACTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COACTUPC): see data-contracts.md.
- CSUTLDPY (working storage of COACTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COACTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COACTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-010 | Interpret entered date of birth | design note | WHEN the operator submits the account update screen for an account whose details are already shown, THE Account Update screen SHALL treat each date of birth part (year, month, day) entered as '*' or left blank as not supplied, and otherwise take the entered part as the new value. | medium | app/cbl/COACTUPC.cbl:1256-1275, app/cbl/COACTUPC.cbl:1060-1062 |
| APPA-BR-011 | Interpret entered account group | design note | WHEN the operator submits the account update screen for an account whose details are already shown, THE Account Update screen SHALL treat an account group entered as '*' or left blank as not supplied, and otherwise take the entered group as the new account group. | medium | app/cbl/COACTUPC.cbl:1213-1218, app/cbl/COACTUPC.cbl:1060-1062 |
| APPA-BR-012 | Interpret entered secondary phone number | design note | WHEN the operator submits the account update screen for an account whose details are already shown, THE Account Update screen SHALL treat each part of the secondary phone number (area code, exchange, line) entered as '*' or left blank as not supplied, and otherwise take the entered part as the new value. | medium | app/cbl/COACTUPC.cbl:1378-1397, app/cbl/COACTUPC.cbl:1060-1062 |
| APPA-BR-013 | Stage entered customer phone numbers | design note | WHEN the operator submits the account update screen for an account whose details are already shown, THE Account Update screen SHALL treat each part of the primary and secondary phone numbers (area code, exchange, line) entered as '*' or left blank as not supplied, and otherwise take the entered part as the new value. | medium | app/cbl/COACTUPC.cbl:1357-1397, app/cbl/COACTUPC.cbl:1060-1062 |
| APPA-BR-014 | Interpret entered primary phone number | design note | WHEN the operator submits the account update screen, THE account update screen SHALL, for each of the three primary phone number parts (area code, prefix, line number) separately, treat '*' or blank as not supplied and clear that staged part, and otherwise keep the entered part as the new value. | medium | app/cbl/COACTUPC.cbl:1357-1376 |
| APPA-BR-015 | Interpret entered country code | design note | WHEN the operator submits the account update screen for an account whose details are already shown, THE Account Update screen SHALL treat a country code entered as '*' or left blank as not supplied, and otherwise take the entered code as the new country code. | medium | app/cbl/COACTUPC.cbl:1343-1348, app/cbl/COACTUPC.cbl:1060-1062 |
| APPA-BR-016 | Interpret entered ZIP code | design note | WHEN the operator submits the account update screen for an account whose details are already shown, THE Account Update screen SHALL treat a ZIP code entered as '*' or left blank as not supplied, and otherwise take the entered ZIP code as the new value. | medium | app/cbl/COACTUPC.cbl:1350-1355, app/cbl/COACTUPC.cbl:1060-1062 |
| APPA-BR-017 | Interpret entered state code | design note | WHEN the operator submits the account update screen with the state code entered as '*' or left blank, THE account update screen SHALL treat the new state code as not supplied; otherwise it SHALL take the entered state code as the proposed new value (new state code). | medium | app/cbl/COACTUPC.cbl:1336-1341, app/cbl/COACTUPC.cbl:1047 |
| APPA-BR-018 | Interpret entered customer city | design note | WHEN the operator submits the account update screen with the city entered as '*' or left blank, THE account update screen SHALL treat the new city (held as customer address line 3) as not supplied; otherwise it SHALL take the entered city as the proposed new value. | medium | app/cbl/COACTUPC.cbl:1329-1334, app/cbl/COACTUPC.cbl:806 |
| APPA-BR-019 | Interpret entered address line two | design note | WHEN the operator submits the account update screen after the account's details have been shown and enters '*' or leaves the second address line blank, THE Account Update Input Capture SHALL treat the new address line two as not supplied; otherwise it SHALL take the entered text as the new address line two. | medium | app/cbl/COACTUPC.cbl:1322-1327, app/cbl/COACTUPC.cbl:1060-1064 |
| APPA-BR-020 | Interpret entered address line one | design note | WHEN the operator submits the account update screen after the account's details have been shown and enters '*' or leaves the first address line blank, THE Account Update Input Capture SHALL treat the new address line one as not supplied; otherwise it SHALL take the entered text as the new address line one. | medium | app/cbl/COACTUPC.cbl:1315-1320, app/cbl/COACTUPC.cbl:1060-1064 |
| APPA-BR-021 | Interpret entered customer names | design note | WHEN the operator submits the account update screen after the account's details have been shown and enters '*' or leaves the first, middle or last name blank, THE Account Update Input Capture SHALL treat that name as not supplied; otherwise it SHALL take the entered name as the new value. | medium | app/cbl/COACTUPC.cbl:1288-1311, app/cbl/COACTUPC.cbl:1060-1064 |
| APPA-BR-022 | Interpret entered social security number | design note | WHEN the operator submits the account update screen, THE account update screen SHALL, for each of the three Social Security number parts separately, treat '*' or blank as not supplied and clear that staged part, and otherwise keep the entered part as the new value. | medium | app/cbl/COACTUPC.cbl:1233-1252 |
| APPA-BR-023 | Interpret entered funds transfer account | design note | WHEN the operator submits the account update screen with the EFT (funds transfer) account code entered as '*' or left blank, THE account update screen SHALL treat the new EFT account as not supplied; otherwise it SHALL take the entered code as the proposed new value. | medium | app/cbl/COACTUPC.cbl:1410-1415, app/cbl/COACTUPC.cbl:843 |
| APPA-BR-024 | Interpret entered primary holder indicator | design note | WHEN the operator submits the account update screen with the primary card holder indicator entered as '*' or left blank, THE account update screen SHALL treat the new indicator as not supplied; otherwise it SHALL take the entered indicator as the proposed new value. | medium | app/cbl/COACTUPC.cbl:1419-1424, app/cbl/COACTUPC.cbl:844 |
| APPA-BR-025 | Interpret entered government identifier | design note | WHEN the operator submits the account update screen with the government-issued ID entered as '*' or left blank, THE account update screen SHALL treat the new government ID as not supplied; otherwise it SHALL take the entered ID as the proposed new value. | medium | app/cbl/COACTUPC.cbl:1401-1406, app/cbl/COACTUPC.cbl:836 |
| APPA-BR-026 | Interpret entered account active status | design note | WHEN the operator submits the account update screen after the account's details have been shown and enters '*' or leaves the account status blank, THE Account Update Input Capture SHALL treat the new account status as not supplied; otherwise it SHALL take the entered value as the new account status. | medium | app/cbl/COACTUPC.cbl:1065-1070, app/cbl/COACTUPC.cbl:1060-1064 |
| APPA-BR-027 | Interpret entered account expiry date | design note | WHEN the operator submits the account update screen, THE account update screen SHALL treat each part of the expiry date (year, month, day) entered as '*' or left blank as not supplied, and otherwise take that part as entered as the proposed new expiry date part. | medium | app/cbl/COACTUPC.cbl:1167-1186, app/cbl/COACTUPC.cbl:778-783 |
| APPA-BR-028 | Interpret entered card reissue date | design note | WHEN the operator submits the account update screen after the account's details have been shown and enters '*' or leaves the reissue date year, month or day blank, THE Account Update Input Capture SHALL treat that part as not supplied; otherwise it SHALL take the entered part as the new reissue date part. | medium | app/cbl/COACTUPC.cbl:1190-1209, app/cbl/COACTUPC.cbl:1060-1064 |
| APPA-BR-029 | Interpret entered account open date | design note | WHEN the operator submits the account update screen after the account's details have been shown and enters '*' or leaves the open date year, month or day blank, THE Account Update Input Capture SHALL treat that part as not supplied; otherwise it SHALL take the entered part as the new open date part. | medium | app/cbl/COACTUPC.cbl:1144-1163, app/cbl/COACTUPC.cbl:1060-1064 |
| APPA-BR-030 | Interpret entered current balance | design note | WHEN the operator submits the account update screen with the current balance entered as '*' or left blank, THE account update screen SHALL treat the new current balance as not supplied. | medium | app/cbl/COACTUPC.cbl:1101-1112, app/cbl/COACTUPC.cbl:414, app/cbl/COACTUPC.cbl:763-765, app/cbl/COACTUPC.cbl:2890-2895 |
| APPA-BR-031 | Interpret entered current cycle credit | design note | WHEN the operator submits the account update screen with the current cycle credit entered as '*' or left blank, THE account update screen SHALL treat the new cycle credit as not supplied. | medium | app/cbl/COACTUPC.cbl:1115-1126, app/cbl/COACTUPC.cbl:415, app/cbl/COACTUPC.cbl:790-792 |
| APPA-BR-032 | Interpret entered current cycle debit | design note | WHEN the operator submits the account update screen with the current cycle debit entered as '*' or left blank, THE account update screen SHALL treat the new cycle debit as not supplied. | medium | app/cbl/COACTUPC.cbl:1129-1140, app/cbl/COACTUPC.cbl:416, app/cbl/COACTUPC.cbl:793-795 |
| APPA-BR-033 | Interpret entered credit limit | design note | WHEN the operator submits the account update screen after the account's details have been shown and enters '*' or leaves the credit limit blank, THE Account Update Input Capture SHALL treat the new credit limit as not supplied. | medium | app/cbl/COACTUPC.cbl:1072-1084, app/cbl/COACTUPC.cbl:1060-1064 |
| APPA-BR-034 | Interpret entered cash credit limit | design note | WHEN the operator enters '*' or leaves the cash credit limit blank on the account update screen, THE account update screen SHALL treat the cash credit limit as not supplied and clear the staged new value (ACUP-NEW-CASH-CREDIT-LIMIT-X). | medium | app/cbl/COACTUPC.cbl:1047, app/cbl/COACTUPC.cbl:1087-1098 |
| APPA-BR-035 | Interpret entered current balance | design note | WHEN the operator enters a current balance, THE account update screen SHALL keep the text as entered and, only when it is a valid currency amount, also convert it to the proposed new numeric balance (new current balance). | medium | app/cbl/COACTUPC.cbl:1101-1112, app/cbl/COACTUPC.cbl:414, app/cbl/COACTUPC.cbl:763-765, app/cbl/COACTUPC.cbl:2890-2895 |
| APPA-BR-036 | Interpret entered current cycle credit | design note | WHEN the operator enters a current cycle credit, THE account update screen SHALL keep the text as entered and, only when it is a valid currency amount, also convert it to the proposed new numeric cycle credit. | medium | app/cbl/COACTUPC.cbl:1115-1126, app/cbl/COACTUPC.cbl:415, app/cbl/COACTUPC.cbl:790-792 |
| APPA-BR-037 | Interpret entered current cycle debit | design note | WHEN the operator enters a current cycle debit, THE account update screen SHALL keep the text as entered and, only when it is a valid currency amount, also convert it to the proposed new numeric cycle debit. | medium | app/cbl/COACTUPC.cbl:1129-1140, app/cbl/COACTUPC.cbl:416, app/cbl/COACTUPC.cbl:793-795 |
| APPA-BR-038 | Interpret entered credit limit | design note | WHEN the operator enters a credit limit other than '*' or blank, THE Account Update Input Capture SHALL keep the entered text and, only if it reads as a valid currency amount, convert it to the new numeric credit limit. | medium | app/cbl/COACTUPC.cbl:1072-1084, app/cbl/COACTUPC.cbl:1060-1064 |
| APPA-BR-039 | Interpret entered cash credit limit | design note | WHEN the operator enters any other cash credit limit, THE account update screen SHALL keep the text as entered and, only when it reads as a valid currency amount, also set the new numeric cash credit limit (ACUP-NEW-CASH-CREDIT-LIMIT-N) to that amount. | medium | app/cbl/COACTUPC.cbl:1047, app/cbl/COACTUPC.cbl:1087-1098 |
| APPA-BR-040 | Interpret entered customer identifier | design note | WHEN the operator submits the account update screen, THE account update screen SHALL treat a customer number of '*' or blank as not supplied and clear the staged new customer number, and otherwise keep the number shown; the field is protected on screen, so the operator cannot change it. | medium | app/cbl/COACTUPC.cbl:1222-1229, app/cbl/COACTUPC.cbl:3544 |

### Worked examples

- APPA-BR-010: Date of birth year = '*'; Date of birth month = '07'; Date of birth day = blank → Year and day are treated as not supplied; month '07' is taken as the new month
- APPA-BR-011: Account group = '*' → Account group is treated as not supplied
- APPA-BR-014: Phone 1 area code = 212; Phone 1 prefix = 555; Phone 1 line = 0100 → The new primary phone is staged as 212-555-0100.
- APPA-BR-014: Phone 1 area code = blank; Phone 1 prefix = '*'; Phone 1 line = blank → All three parts are treated as not entered.
- APPA-BR-015: Country code = blank → Country code is treated as not supplied
- APPA-BR-015: Country code = 'USA' → 'USA' is taken as the new country code
- APPA-BR-016: ZIP code = '*' → ZIP code is treated as not supplied
- APPA-BR-017: State code entered = '*' → The new state code is treated as not supplied (later checked by the field edits).
- APPA-BR-018: City entered = blank → The new city is treated as not supplied.
- APPA-BR-019: Address line 2 = '*' → Address line 2 is treated as not supplied
- APPA-BR-021: Middle name = blank → Middle name is treated as not supplied
- APPA-BR-022: SSN part 1 = 123; SSN part 2 = 45; SSN part 3 = 6789 → All three parts are staged as the new SSN 123-45-6789.
- APPA-BR-022: SSN part 1 = '*'; SSN part 2 = 45; SSN part 3 = blank → Parts 1 and 3 are treated as not entered; part 2 is staged as 45.
- APPA-BR-023: EFT account entered = '*' → The new EFT account is treated as not supplied.
- APPA-BR-024: Primary holder indicator entered = blank → The new indicator is treated as not supplied.
- APPA-BR-024: Primary holder indicator entered = 'Y' → 'Y' is taken as the proposed new indicator.
- APPA-BR-025: Government ID entered = '*' → The new government ID is treated as not supplied.
- APPA-BR-026: Account status = blank → Account status is treated as not supplied
- APPA-BR-026: Account status = N → 'N' becomes the new account status
- APPA-BR-028: Reissue year = 2025; Reissue month = '*'; Reissue day = 15 → Year 2025 and day 15 are taken; the month is treated as not supplied
- APPA-BR-029: Open year = 2019; Open month = 03; Open day = blank → Year 2019 and month 03 are taken; the day is treated as not supplied
- APPA-BR-030: Current balance entered = '*' → The new current balance is treated as not supplied.
- APPA-BR-031: Current cycle credit entered = blank → The new cycle credit is treated as not supplied.
- APPA-BR-032: Current cycle debit entered = '*' → The new cycle debit is treated as not supplied.
- APPA-BR-033: Credit limit = '*' → Credit limit is treated as not supplied
- APPA-BR-034: Cash credit limit = '*' → The new cash credit limit is treated as not entered.
- APPA-BR-034: Cash credit limit = blank → The new cash credit limit is treated as not entered.
- APPA-BR-035: Current balance entered = '12A' → The text '12A' is kept for the field edits and redisplay; no numeric balance is set.
- APPA-BR-036: Current cycle credit entered = 'abc' → The text is kept for the field edits; no numeric value is set.
- APPA-BR-038: Credit limit = $5,000.00 → The new credit limit amount is 5000.00
- APPA-BR-038: Credit limit = 5OOO → The text is kept but no amount is set; the later Credit Limit check reports it
- APPA-BR-039: Cash credit limit = $1,500.00 → The text is kept and the numeric new cash limit becomes 1500.00.
- APPA-BR-039: Cash credit limit = ABC → The text is kept; the numeric new cash limit is not set (left at zero) and later validation reports it.
- APPA-BR-040: Customer number shown = 000000001 → The staged new customer number is 000000001.
- APPA-BR-040: Customer number = blank → The new customer number is treated as not entered.

## Decision tables

None.

## Design notes

- APPA-BR-010: Date of birth input binds year, month and day separately (or a date picker producing them); blank or '*' in a part maps to an empty part before validation.
- APPA-BR-011: Account group input: normalise blank or '*' to empty; otherwise bind the entered group as the proposed value.
- APPA-BR-012: Secondary phone binds as area code, exchange and line parts; each blank or '*' part maps to empty.
- APPA-BR-013: One shared phone-input normaliser for both primary and secondary phones, applied per part (area code, exchange, line).
- APPA-BR-014: Primary phone binds as area code, prefix and line number parts; a blank or '*' part clears that part of the proposed value rather than keeping an earlier entry.
- APPA-BR-015: Country code input: normalise blank or '*' to empty; the field is read-only on the edit form (see capability #7), so in practice it carries the value shown.
- APPA-BR-016: ZIP code input: normalise blank or '*' to empty; otherwise bind the entered text as the proposed ZIP for later numeric and state-match checks.
- APPA-BR-017: State code input: normalise blank or '*' to empty; otherwise bind the entered code as the proposed state.
- APPA-BR-018: Model city as its own field on the customer (it is stored as the third address line today); normalise blank or '*' to empty.
- APPA-BR-019: Address line 2 input: normalise blank or '*' to empty; otherwise bind the entered text.
- APPA-BR-020: Address line 1 input: normalise blank or '*' to empty, so the required-field check can reject it.
- APPA-BR-021: First, middle and last name inputs: normalise blank or '*' to empty independently for each name.
- APPA-BR-022: SSN binds as three parts; a blank or '*' part clears that part of the proposed value. Treat the SSN as sensitive data (masked display, restricted logging).
- APPA-BR-023: Funds transfer (EFT) account input: normalise blank or '*' to empty; otherwise bind the entered code.
- APPA-BR-024: Primary card holder indicator input: normalise blank or '*' to empty; a Y/N control can make the empty case explicit.
- APPA-BR-025: Government-issued ID input: normalise blank or '*' to empty; otherwise bind the entered ID.
- APPA-BR-026: Account status input: normalise blank or '*' to empty, leaving the Y/N check to report it.
- APPA-BR-027: Expiry date binds as year, month and day parts; each blank or '*' part maps to empty.
- APPA-BR-028: Reissue date binds as year, month and day parts; each blank or '*' part maps to empty.
- APPA-BR-029: Open date binds as year, month and day parts; each blank or '*' part maps to empty.
- APPA-BR-030: Current balance input: blank or '*' means no amount supplied.
- APPA-BR-031: Current cycle credit input: blank or '*' means no amount supplied.
- APPA-BR-032: Current cycle debit input: blank or '*' means no amount supplied.
- APPA-BR-033: Credit limit input: blank or '*' means no amount supplied.
- APPA-BR-034: Cash credit limit input: blank or '*' means no amount supplied and clears any previously proposed cash credit limit.
- APPA-BR-035: Hold each amount as both the raw text and an optional decimal; set the decimal only when a currency parser accepts the text, so an invalid entry can be redisplayed as typed.
- APPA-BR-036: Current cycle credit: keep raw text plus a decimal parsed only from a valid currency amount (shared money-input type).
- APPA-BR-037: Current cycle debit: keep raw text plus a decimal parsed only from a valid currency amount (shared money-input type).
- APPA-BR-038: Credit limit: keep raw text plus a decimal parsed only from a valid currency amount (shared money-input type).
- APPA-BR-039: Cash credit limit: keep raw text plus a decimal parsed only from a valid currency amount (shared money-input type).
- APPA-BR-040: Customer number is read-only on the form and taken from the fetched account context, never from client input; the server ignores any submitted customer number.

## Open questions

- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-010, APPA-BR-011, APPA-BR-012, APPA-BR-015, APPA-BR-016, APPA-BR-013, APPA-BR-017, APPA-BR-018, APPA-BR-035, APPA-BR-036, APPA-BR-023, APPA-BR-027, APPA-BR-037, APPA-BR-024, APPA-BR-025, APPA-BR-019, APPA-BR-021, APPA-BR-020, APPA-BR-026, APPA-BR-028, APPA-BR-038, APPA-BR-029, APPA-BR-039, APPA-BR-022, APPA-BR-014, APPA-BR-040.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (35 in all).