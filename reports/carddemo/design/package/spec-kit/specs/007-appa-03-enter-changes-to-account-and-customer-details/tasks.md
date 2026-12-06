# Tasks: Enter changes to account and customer details (APPA-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 77 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C03-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-009, APPA-REQ-F-010, APPA-REQ-F-011, APPA-REQ-F-012, APPA-REQ-F-013, APPA-REQ-F-014, APPA-REQ-F-015, APPA-REQ-F-016, APPA-REQ-F-017, APPA-REQ-F-018, APPA-REQ-F-019, APPA-REQ-F-020, APPA-REQ-F-021.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] APPA-C03-T2 [api] Build the services behind the screens. Requirements: APPA-REQ-F-009, APPA-REQ-F-010, APPA-REQ-F-011, APPA-REQ-F-012, APPA-REQ-F-013, APPA-REQ-F-014, APPA-REQ-F-015, APPA-REQ-F-016, APPA-REQ-F-017, APPA-REQ-F-018, APPA-REQ-F-019, APPA-REQ-F-020, APPA-REQ-F-021. Rules: APPA-BR-010, APPA-BR-011, APPA-BR-012, APPA-BR-013, APPA-BR-014, APPA-BR-015, APPA-BR-016, APPA-BR-017, APPA-BR-018, APPA-BR-019, APPA-BR-020, APPA-BR-021, APPA-BR-022, APPA-BR-023, APPA-BR-024, APPA-BR-025, APPA-BR-026, APPA-BR-027, APPA-BR-028, APPA-BR-029, APPA-BR-030, APPA-BR-031, APPA-BR-032, APPA-BR-033, APPA-BR-034, APPA-BR-035, APPA-BR-036, APPA-BR-037, APPA-BR-038, APPA-BR-039, APPA-BR-040. After: APPA-C03-T1.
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
- [ ] APPA-C03-T3 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE). Requirements: APPA-REQ-F-009, APPA-REQ-F-010, APPA-REQ-F-011, APPA-REQ-F-012, APPA-REQ-F-013, APPA-REQ-F-014, APPA-REQ-F-015, APPA-REQ-F-016, APPA-REQ-F-017, APPA-REQ-F-018, APPA-REQ-F-019, APPA-REQ-F-020, APPA-REQ-F-021. Rules: APPA-BR-010, APPA-BR-011, APPA-BR-012, APPA-BR-013, APPA-BR-014, APPA-BR-015, APPA-BR-016, APPA-BR-017, APPA-BR-018, APPA-BR-019, APPA-BR-020, APPA-BR-021, APPA-BR-022, APPA-BR-023, APPA-BR-024, APPA-BR-025, APPA-BR-026, APPA-BR-027, APPA-BR-028, APPA-BR-029, APPA-BR-030, APPA-BR-031, APPA-BR-032, APPA-BR-033, APPA-BR-034, APPA-BR-035, APPA-BR-036, APPA-BR-037, APPA-BR-038, APPA-BR-039, APPA-BR-040. After: APPA-C03-T2.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - radio "Account active": 'Account Status must be supplied.'; 'Account Status must be Y or N.'
  - date "Open Date": 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (years 1900-2099), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Expiry Date": 'Expiry Date : Year must be supplied.', 'Expiry Date must be 4 digit number.', 'Expiry Date : Century is not valid.' (years 1900-2099), 'Expiry Date : Month must be supplied.', 'Expiry Date: Month must be a number between 1 and 12.', 'Expiry Date : Day must be supplied.', 'Expiry Date:day must be a number between 1 and 31.', 'Expiry Date:Cannot have 31 days in this month.', 'Expiry Date:Cannot have 30 days in this month.', 'Expiry Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Reissue Date": 'Reissue Date : Year must be supplied.', 'Reissue Date must be 4 digit number.', 'Reissue Date : Century is not valid.' (years 1900-2099), 'Reissue Date : Month must be supplied.', 'Reissue Date: Month must be a number between 1 and 12.', 'Reissue Date : Day must be supplied.', 'Reissue Date:day must be a number between 1 and 31.', 'Reissue Date:Cannot have 31 days in this month.', 'Reissue Date:Cannot have 30 days in this month.', 'Reissue Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - money "Credit Limit": Required: 'Credit Limit must be supplied.'; not an amount: 'Credit Limit is not valid'. Negative values and any size are accepted
  - money "Cash Credit Limit": Required: 'Cash Credit Limit must be supplied.'; not an amount: 'Cash Credit Limit is not valid'. Negative values and any size are accepted
  - money "Current Balance": Required: 'Current Balance must be supplied.'; not an amount: 'Current Balance is not valid'. Negative values and any size are accepted
  - money "Current Cycle Credit": Required: 'Current Cycle Credit must be supplied.'; not an amount: 'Current Cycle Credit is not valid'. Negative values and any size are accepted
  - money "Current Cycle Debit": Required: 'Current Cycle Debit must be supplied.'; not an amount: 'Current Cycle Debit is not valid'. Negative values and any size are accepted
  - display "Customer ID"
  - text "First name": 'First Name must be supplied.'; 'First Name can have alphabets only.'
  - text "Middle name (optional)": 'Middle Name can have alphabets only.'
  - text "Last name": 'Last Name must be supplied.'; 'Last Name can have alphabets only.'
  - text "SSN": Each part: '<part> must be supplied.', '<part> must be all numeric.', '<part> must not be zero.'; 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'
  - date "Date of Birth": 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future '
  - text "Government-issued ID"
  - text "Address line 1": 'Address Line 1 must be supplied.'
  - text "Address line 2 (optional)"
  - display "Country"
  - text "Phone 1 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'
  - text "Phone 2 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero'
  - text "EFT account ID": 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.', 'EFT Account Id must not be zero.'
  - radio "Primary card holder": 'Primary Card Holder must be supplied.'; 'Primary Card Holder must be Y or N.'
  - button "Review changes": Nothing changed: 'No change detected with respect to values fetched.'
- [ ] APPA-C03-T4 [test-generation] Write a test for every acceptance criterion. Requirements: APPA-REQ-F-009, APPA-REQ-F-010, APPA-REQ-F-011, APPA-REQ-F-012, APPA-REQ-F-013, APPA-REQ-F-014, APPA-REQ-F-015, APPA-REQ-F-016, APPA-REQ-F-017, APPA-REQ-F-018, APPA-REQ-F-019, APPA-REQ-F-020, APPA-REQ-F-021. Criteria: APPA-C03-AC-01, APPA-C03-AC-02, APPA-C03-AC-03, APPA-C03-AC-04, APPA-C03-AC-05, APPA-C03-AC-06, APPA-C03-AC-07, APPA-C03-AC-08, APPA-C03-AC-09, APPA-C03-AC-10, APPA-C03-AC-11, APPA-C03-AC-12, APPA-C03-AC-13, APPA-C03-AC-14, APPA-C03-AC-15, APPA-C03-AC-16, APPA-C03-AC-17, APPA-C03-AC-18, APPA-C03-AC-19, APPA-C03-AC-20, APPA-C03-AC-21, APPA-C03-AC-22, APPA-C03-AC-23, APPA-C03-AC-24, APPA-C03-AC-25, APPA-C03-AC-26, APPA-C03-AC-27, APPA-C03-AC-28, APPA-C03-AC-29, APPA-C03-AC-30, APPA-C03-AC-31, APPA-C03-AC-32, APPA-C03-AC-33, APPA-C03-AC-34, APPA-C03-AC-35. After: APPA-C03-T1, APPA-C03-T2, APPA-C03-T3.
  - 35 acceptance criteria, each a test named by its ID.
- [ ] APPA-C03-T5 [compliance] Review the handling of card data, money, personal data. Requirements: APPA-REQ-F-009, APPA-REQ-F-010, APPA-REQ-F-011, APPA-REQ-F-012, APPA-REQ-F-013, APPA-REQ-F-014, APPA-REQ-F-015, APPA-REQ-F-016, APPA-REQ-F-017, APPA-REQ-F-018, APPA-REQ-F-019, APPA-REQ-F-020, APPA-REQ-F-021. After: APPA-C03-T1, APPA-C03-T2, APPA-C03-T3.
  - Check storage, logs, screens and audit against the rules.
