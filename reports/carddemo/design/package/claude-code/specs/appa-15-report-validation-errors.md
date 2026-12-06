# Report validation errors (APPA-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Decides how validation errors are shown on the account update screen. Every field that fails is flagged so the user can see all of them, but only one message is shown: the first failure in the screen's checking order. Account Status is checked first and Primary Card Holder last. It must never hide a failing field, and must never replace an earlier field's message with a later one.

**User story:** As an operator, I want every failing field flagged but only one clear message shown, so that I can fix the errors one at a time in screen order.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C15-N-01**: When several fields fail at once, the system shall flag every failing field but show only the message of the first one in the screen's checking order, with Account Status checked first and Primary Card Holder last. (restates APPA-REQ-F-086)
- **APPA-C15-N-02**: When more than one date problem is found, the system shall still run every check but keep the first message raised, including any message an earlier field already raised. (restates APPA-REQ-F-087)

## Requirements

### Requirement 1: APPA-REQ-F-086 (business rule)

**Business need (APPA-C15-N-01):** When several fields fail at once, the system shall flag every failing field but show only the message of the first one in the screen's checking order, with Account Status checked first and Primary Card Holder last.

**As built today:** When several fields fail validation at once, the system shall flag every failing field but show only the message of the first failing field in the order the screen checks them, checking Account Status before the other fields and Primary Card Holder last.

#### Acceptance criteria

1. When several fields fail validation at once, the system shall flag every failing field but show only the message of the first failing field in the order the screen checks them, checking Account Status before the other fields and Primary Card Holder last. (rules APPA-BR-114, APPA-BR-115, APPA-BR-116, APPA-BR-104)
2. GIVEN Credit Limit entered: ABC; Current Balance entered: (blank) WHEN the Account Update screen processes these inputs THEN Only 'Credit Limit is not valid' is shown (APPA-C15-AC-01; APPA-BR-116)
3. GIVEN Phone Number 1 area code: 201; Phone Number 1 prefix: 555; Phone Number 1 line number: 1234 WHEN the account update screen processes these inputs THEN All three parts are marked valid (APPA-C15-AC-02; APPA-BR-104)

### Requirement 2: APPA-REQ-F-087 (formatting)

**Business need (APPA-C15-N-02):** When more than one date problem is found, the system shall still run every check but keep the first message raised, including any message an earlier field already raised.

**As built today:** When more than one date problem is found on the screen, the system shall still run every check but show only the first message raised, and keep any message already raised by an earlier field.

#### Acceptance criteria

1. When more than one date problem is found on the screen, the system shall still run every check but show only the first message raised, and keep any message already raised by an earlier field. (rules APPA-BR-117)
2. GIVEN On the Update account screen, an earlier field has already raised its error message, and both the open date and the customer's date of birth are invalid WHEN The user submits the changes THEN Every date check still runs and both date fields are flagged, but the message shown is the one raised by the earlier field, not a date message (APPA-C15-AC-03; APPA-BR-117)
3. GIVEN No other field has an error, and both the open date and the expiry date are invalid WHEN The user submits the changes THEN Both date fields are flagged, and only the message raised for the open date (the first date checked) is shown (APPA-C15-AC-04; APPA-BR-117)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Fix these before saving | message | After Review: every failing field listed with its message, each a link that moves focus to the field (the legacy showed only the first) |  |  | APPA-REQ-F-086, APPA-REQ-F-087 |
| Open Date | date | Open Date as one date (picker or typed YYYY-MM-DD) | 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (years 1900-2099), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused |  | APPA-REQ-F-087 |
| Expiry Date | date | Expiry Date as one date (picker or typed YYYY-MM-DD) | 'Expiry Date : Year must be supplied.', 'Expiry Date must be 4 digit number.', 'Expiry Date : Century is not valid.' (years 1900-2099), 'Expiry Date : Month must be supplied.', 'Expiry Date: Month must be a number between 1 and 12.', 'Expiry Date : Day must be supplied.', 'Expiry Date:day must be a number between 1 and 31.', 'Expiry Date:Cannot have 31 days in this month.', 'Expiry Date:Cannot have 30 days in this month.', 'Expiry Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused |  |  |
| Reissue Date | date | Reissue Date as one date (picker or typed YYYY-MM-DD) | 'Reissue Date : Year must be supplied.', 'Reissue Date must be 4 digit number.', 'Reissue Date : Century is not valid.' (years 1900-2099), 'Reissue Date : Month must be supplied.', 'Reissue Date: Month must be a number between 1 and 12.', 'Reissue Date : Day must be supplied.', 'Reissue Date:day must be a number between 1 and 31.', 'Reissue Date:Cannot have 31 days in this month.', 'Reissue Date:Cannot have 30 days in this month.', 'Reissue Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused |  |  |
| Date of Birth | date | Date of Birth as one date (picker or typed YYYY-MM-DD) | 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future ' |  |  |
| Phone 1 (optional) | text | (AAA) BBB-CCCC in one field | Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero' |  |  |
| Phone 2 (optional) | text | (AAA) BBB-CCCC in one field | Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero' |  |  |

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
| APPA-BR-114 | Validate required alphabetic fields | formatting | WHEN several fields fail validation at once, THE Account Update screen SHALL flag every failing field but show only the message of the first failing field in screen order. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |
| APPA-BR-115 | Require yes or no indicator | formatting | WHEN several fields fail validation, THE Account Update screen SHALL show only the first error message found, checking Account Status before the other fields and Primary Card Holder last. | high | app/cbl/COACTUPC.cbl:1856-1896, app/cbl/COACTUPC.cbl:76-80, app/cbl/COACTUPC.cbl:1064-1070, app/cbl/COACTUPC.cbl:1418-1424 |
| APPA-BR-116 | Validate signed monetary amount | formatting | WHEN more than one field fails validation, THE Account Update screen SHALL show only the message for the first field that failed, in the order the screen checks them. | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |
| APPA-BR-104 | Accept valid phone prefix | business rule | WHEN a phone number is checked, THE account update screen SHALL check the area code, prefix and line number separately, mark each part that passes as valid, carry on to the next part after a failure, and show only the first error message found on the screen. | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-117 | Validate date year and century | formatting | WHEN more than one date problem is found on the screen, THE account update SHALL still run every check but show only the first message raised, and keep any message already raised by an earlier field. | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |

### Worked examples

- APPA-BR-116: Credit Limit entered = ABC; Current Balance entered = (blank) → Only 'Credit Limit is not valid' is shown
- APPA-BR-104: Phone Number 1 area code = 201; Phone Number 1 prefix = 555; Phone Number 1 line number = 1234 → All three parts are marked valid

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-116, APPA-BR-104.
- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-117.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-116, APPA-BR-104.
- DEF-034: Is this intended? When the calendar date service rejects a date, the code jumps to the exit of that check, which is followed by the statement that marks the date valid, so the date's error flags are reset to valid although the input error and message stand; the field is not flagged and, for Date of Birth, the future-date check still runs. (Subject-matter expert) On APPA-BR-117.
- DEF-037: Is this intended? The edit has no size or range check. A valid number with more than 10 whole digits fits the 15-character input but is converted into a 10-digit amount with no size-error handling, so it may be stored truncated. The cycle credit and cycle debit amounts are also labelled 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit' in messages. (Subject-matter expert) On APPA-BR-116.
- DEF-038: Is this intended? The check for a phone left blank tests the area code twice and never tests the line number for spaces: the third condition reads 'area code = spaces OR line number = low-values', where it should check the line number. Because blank screen fields are turned into low-values before this check, the slip has no visible effect today. (Subject-matter expert) On APPA-BR-104.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
