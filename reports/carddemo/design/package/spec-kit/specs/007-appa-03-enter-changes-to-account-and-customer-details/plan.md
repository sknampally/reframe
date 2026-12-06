# Implementation plan: Enter changes to account and customer details (APPA-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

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

## Data model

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

## Decision tables

None.
