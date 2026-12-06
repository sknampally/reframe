# Check a new transaction entry (OTEI-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Online Transaction Entry and Inquiry · runs as online · risk high

## Introduction

Checks a new transaction entry before it can be added. Every field must be filled, the codes and merchant ID must be numeric, the amount must be signed with two decimals, and both dates must be real calendar dates in YYYY-MM-DD. The user is told about one problem at a time, in a fixed order. An incomplete or badly formed transaction must never reach the transaction records.

**User story:** As a user adding a credit card transaction online, I want each entry checked for missing and badly formatted details, so that only complete and well-formed transactions reach the transaction master.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **OTEI-C07-N-01**: The system shall reject an entry with neither an account ID nor a card number with 'Account or Card Number must be entered...'. (restates OTEI-REQ-F-061)
- **OTEI-C07-N-02**: The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it. (restates OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073)
- **OTEI-C07-N-03**: The system shall require the type code, category code and merchant ID to be all digits ('Type CD must be Numeric...', 'Category CD must be Numeric...', 'Merchant ID must be Numeric...'). (restates OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-082)
- **OTEI-C07-N-04**: The system shall require the amount as a sign followed by 8 digits, a point and 2 decimals, rejecting anything else with 'Amount should be in format -99999999.99'. (restates OTEI-REQ-F-076)
- **OTEI-C07-N-05**: The system shall require the origination and processing dates in YYYY-MM-DD form ('Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD') and as real calendar dates ('Orig Date - Not a valid date...', 'Proc Date - Not a valid date...'), accepting a date that is rejected only as outside the supported range (message number 2513). (restates OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-081)

## Requirements

### Requirement 1: OTEI-REQ-F-061 (business rule)

**Business need (OTEI-C07-N-01):** The system shall reject an entry with neither an account ID nor a card number with 'Account or Card Number must be entered...'.

**As built today:** When neither an Account ID nor a Card Number is entered, the system shall reject the entry with 'Account or Card Number must be entered...' and add nothing.

#### Acceptance criteria

1. When neither an Account ID nor a Card Number is entered, the system shall reject the entry with 'Account or Card Number must be entered...' and add nothing. (rules OTEI-BR-061)
2. GIVEN Account ID: (blank); Card Number: (blank) WHEN the Add Transaction screen processes these inputs THEN 'Account or Card Number must be entered...' is shown and no transaction is added (OTEI-C07-AC-01; OTEI-BR-061)

### Requirement 2: OTEI-REQ-F-062 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When a transaction is submitted with Enter, the system shall check that the detail fields are filled in the order Type CD, Category CD, Source, Description, Amount, Orig Date, Proc Date, Merchant ID, Merchant Name, Merchant City, Merchant Zip, report only the first empty one (blank or unset), place the cursor on it, and not add the transaction.

#### Acceptance criteria

1. When a transaction is submitted with Enter, the system shall check that the detail fields are filled in the order Type CD, Category CD, Source, Description, Amount, Orig Date, Proc Date, Merchant ID, Merchant Name, Merchant City, Merchant Zip, report only the first empty one (blank or unset), place the cursor on it, and not add the transaction. (rules OTEI-BR-062)
2. GIVEN Merchant City: (blank); all other fields: filled WHEN the Transaction Add screen processes these inputs THEN 'Merchant City can NOT be empty...' is shown, cursor on Merchant City, no transaction added (OTEI-C07-AC-02; OTEI-BR-062) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Description: (blank); Merchant Zip: (blank) WHEN the Transaction Add screen processes these inputs THEN Only 'Description can NOT be empty...' is shown, because Description is checked first (OTEI-C07-AC-03; OTEI-BR-062) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: OTEI-REQ-F-063 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When the transaction type code is empty, the system shall show 'Type CD can NOT be empty...' with the cursor on the type code and not add the transaction.

#### Acceptance criteria

1. When the transaction type code is empty, the system shall show 'Type CD can NOT be empty...' with the cursor on the type code and not add the transaction. (rules OTEI-BR-063)
2. GIVEN Type CD: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Type CD can NOT be empty...' shown; nothing added (OTEI-C07-AC-04; OTEI-BR-063) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: OTEI-REQ-F-064 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When the type code is filled but the category code is empty, the system shall show 'Category CD can NOT be empty...' with the cursor on the category code and not add the transaction.

#### Acceptance criteria

1. When the type code is filled but the category code is empty, the system shall show 'Category CD can NOT be empty...' with the cursor on the category code and not add the transaction. (rules OTEI-BR-064)
2. GIVEN Type CD: 01; Category CD: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Category CD can NOT be empty...' shown; nothing added (OTEI-C07-AC-05; OTEI-BR-064) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: OTEI-REQ-F-065 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When type and category are filled but the source is empty, the system shall show 'Source can NOT be empty...' with the cursor on the source and not add the transaction.

#### Acceptance criteria

1. When type and category are filled but the source is empty, the system shall show 'Source can NOT be empty...' with the cursor on the source and not add the transaction. (rules OTEI-BR-065)
2. GIVEN Type CD: 01; Category CD: 0001; Source: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Source can NOT be empty...' shown; nothing added (OTEI-C07-AC-06; OTEI-BR-065) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: OTEI-REQ-F-066 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When type, category and source are filled but the description is empty, the system shall show 'Description can NOT be empty...' with the cursor on the description and not add the transaction.

#### Acceptance criteria

1. When type, category and source are filled but the description is empty, the system shall show 'Description can NOT be empty...' with the cursor on the description and not add the transaction. (rules OTEI-BR-066)
2. GIVEN Source: POS TERM; Description: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Description can NOT be empty...' shown; nothing added (OTEI-C07-AC-07; OTEI-BR-066) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: OTEI-REQ-F-067 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When the fields before it are filled but the amount is empty, the system shall show 'Amount can NOT be empty...' with the cursor on the amount and not add the transaction.

#### Acceptance criteria

1. When the fields before it are filled but the amount is empty, the system shall show 'Amount can NOT be empty...' with the cursor on the amount and not add the transaction. (rules OTEI-BR-067)
2. GIVEN Description: Grocery purchase; Amount: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Amount can NOT be empty...' shown; nothing added (OTEI-C07-AC-08; OTEI-BR-067) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: OTEI-REQ-F-068 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When the fields before it are filled but the origination date is empty, the system shall show 'Orig Date can NOT be empty...' with the cursor on the origination date and not add the transaction.

#### Acceptance criteria

1. When the fields before it are filled but the origination date is empty, the system shall show 'Orig Date can NOT be empty...' with the cursor on the origination date and not add the transaction. (rules OTEI-BR-068)
2. GIVEN Amount: +00000050.00; Orig Date: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Orig Date can NOT be empty...' shown; nothing added (OTEI-C07-AC-09; OTEI-BR-068) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: OTEI-REQ-F-069 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When the fields before it are filled but the processing date is empty, the system shall show 'Proc Date can NOT be empty...' with the cursor on the processing date and not add the transaction.

#### Acceptance criteria

1. When the fields before it are filled but the processing date is empty, the system shall show 'Proc Date can NOT be empty...' with the cursor on the processing date and not add the transaction. (rules OTEI-BR-069)
2. GIVEN Orig Date: 2026-11-30; Proc Date: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Proc Date can NOT be empty...' shown; nothing added (OTEI-C07-AC-10; OTEI-BR-069) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: OTEI-REQ-F-070 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When the fields before it are filled but the merchant ID is empty, the system shall show 'Merchant ID can NOT be empty...' with the cursor on the merchant ID and not add the transaction.

#### Acceptance criteria

1. When the fields before it are filled but the merchant ID is empty, the system shall show 'Merchant ID can NOT be empty...' with the cursor on the merchant ID and not add the transaction. (rules OTEI-BR-070)
2. GIVEN Proc Date: 2026-12-01; Merchant ID: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Merchant ID can NOT be empty...' shown; nothing added (OTEI-C07-AC-11; OTEI-BR-070) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 11: OTEI-REQ-F-071 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When the fields before it are filled but the merchant name is empty, the system shall show 'Merchant Name can NOT be empty...' with the cursor on the merchant name and not add the transaction.

#### Acceptance criteria

1. When the fields before it are filled but the merchant name is empty, the system shall show 'Merchant Name can NOT be empty...' with the cursor on the merchant name and not add the transaction. (rules OTEI-BR-071)
2. GIVEN Merchant ID: 123456789; Merchant Name: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Merchant Name can NOT be empty...' shown; nothing added (OTEI-C07-AC-12; OTEI-BR-071) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: OTEI-REQ-F-072 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When the fields before it are filled but the merchant city is empty, the system shall show 'Merchant City can NOT be empty...' with the cursor on the merchant city and not add the transaction.

#### Acceptance criteria

1. When the fields before it are filled but the merchant city is empty, the system shall show 'Merchant City can NOT be empty...' with the cursor on the merchant city and not add the transaction. (rules OTEI-BR-072)
2. GIVEN Merchant Name: Corner Store; Merchant City: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Merchant City can NOT be empty...' shown; nothing added (OTEI-C07-AC-13; OTEI-BR-072) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: OTEI-REQ-F-073 (business rule)

**Business need (OTEI-C07-N-02):** The system shall require type code, category code, source, description, amount, origination date, processing date, merchant ID, merchant name, merchant city and merchant ZIP, reporting the first missing one in that order with its own message ('<field> can NOT be empty...') and pointing the user to it.

**As built today:** When all other fields are filled but the merchant zip is empty, the system shall show 'Merchant Zip can NOT be empty...' with the cursor on the merchant zip and not add the transaction.

#### Acceptance criteria

1. When all other fields are filled but the merchant zip is empty, the system shall show 'Merchant Zip can NOT be empty...' with the cursor on the merchant zip and not add the transaction. (rules OTEI-BR-073)
2. GIVEN Merchant City: Seattle; Merchant Zip: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Merchant Zip can NOT be empty...' shown; nothing added (OTEI-C07-AC-14; OTEI-BR-073) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 14: OTEI-REQ-F-074 (business rule)

**Business need (OTEI-C07-N-03):** The system shall require the type code, category code and merchant ID to be all digits ('Type CD must be Numeric...', 'Category CD must be Numeric...', 'Merchant ID must be Numeric...').

**As built today:** When the transaction type code is not entirely digits, the system shall reject the entry with 'Type CD must be Numeric...' and place the cursor on the type code.

#### Acceptance criteria

1. When the transaction type code is not entirely digits, the system shall reject the entry with 'Type CD must be Numeric...' and place the cursor on the type code. (rules OTEI-BR-074)
2. GIVEN a valid account and all fields filled, with Type CD 'A1' WHEN the user submits the entry THEN nothing is added, the message 'Type CD must be Numeric...' is shown and focus is on the type code (OTEI-C07-AC-20; OTEI-BR-074)

### Requirement 15: OTEI-REQ-F-075 (business rule)

**Business need (OTEI-C07-N-03):** The system shall require the type code, category code and merchant ID to be all digits ('Type CD must be Numeric...', 'Category CD must be Numeric...', 'Merchant ID must be Numeric...').

**As built today:** When the type code is numeric but the transaction category code is not entirely digits, the system shall reject the entry with 'Category CD must be Numeric...' and place the cursor on the category code.

#### Acceptance criteria

1. When the type code is numeric but the transaction category code is not entirely digits, the system shall reject the entry with 'Category CD must be Numeric...' and place the cursor on the category code. (rules OTEI-BR-075)
2. GIVEN a valid account and all fields filled, with Type CD '01' and Category CD '0X01' WHEN the user submits the entry THEN nothing is added, the message 'Category CD must be Numeric...' is shown and focus is on the category code (OTEI-C07-AC-21; OTEI-BR-075)

### Requirement 16: OTEI-REQ-F-076 (business rule)

**Business need (OTEI-C07-N-04):** The system shall require the amount as a sign followed by 8 digits, a point and 2 decimals, rejecting anything else with 'Amount should be in format -99999999.99'.

**As built today:** When the entered transaction amount is not a sign ('+' or '-') followed by 8 digits, a '.', and 2 digits, the system shall reject the entry with 'Amount should be in format -99999999.99' and place the cursor on the amount.

#### Acceptance criteria

1. When the entered transaction amount is not a sign ('+' or '-') followed by 8 digits, a '.', and 2 digits, the system shall reject the entry with 'Amount should be in format -99999999.99' and place the cursor on the amount. (rules OTEI-BR-076)
2. GIVEN a valid account and all fields filled, with Amount '125.50' (no sign, fewer than 8 whole digits) WHEN the user submits the entry THEN nothing is added, the message 'Amount should be in format -99999999.99' is shown and focus is on the amount; with Amount '+00000125.50' this check passes (OTEI-C07-AC-22; OTEI-BR-076)

### Requirement 17: OTEI-REQ-F-077 (business rule)

**Business need (OTEI-C07-N-05):** The system shall require the origination and processing dates in YYYY-MM-DD form ('Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD') and as real calendar dates ('Orig Date - Not a valid date...', 'Proc Date - Not a valid date...'), accepting a date that is rejected only as outside the supported range (message number 2513).

**As built today:** When the Orig Date is not laid out as YYYY-MM-DD (four digits, '-', two digits, '-', two digits), the system shall reject the entry with 'Orig Date should be in format YYYY-MM-DD' and add nothing.

#### Acceptance criteria

1. When the Orig Date is not laid out as YYYY-MM-DD (four digits, '-', two digits, '-', two digits), the system shall reject the entry with 'Orig Date should be in format YYYY-MM-DD' and add nothing. (rules OTEI-BR-077)
2. GIVEN Orig Date: 2024/03/01 WHEN the Add Transaction screen processes these inputs THEN 'Orig Date should be in format YYYY-MM-DD' is shown and no transaction is added (OTEI-C07-AC-15; OTEI-BR-077)

### Requirement 18: OTEI-REQ-F-078 (business rule)

**Business need (OTEI-C07-N-05):** The system shall require the origination and processing dates in YYYY-MM-DD form ('Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD') and as real calendar dates ('Orig Date - Not a valid date...', 'Proc Date - Not a valid date...'), accepting a date that is rejected only as outside the supported range (message number 2513).

**As built today:** When the Proc Date is not laid out as YYYY-MM-DD (four digits, '-', two digits, '-', two digits), the system shall reject the entry with 'Proc Date should be in format YYYY-MM-DD' and add nothing.

#### Acceptance criteria

1. When the Proc Date is not laid out as YYYY-MM-DD (four digits, '-', two digits, '-', two digits), the system shall reject the entry with 'Proc Date should be in format YYYY-MM-DD' and add nothing. (rules OTEI-BR-078)
2. GIVEN Orig Date: 2024-03-01; Proc Date: 03-01-2024 WHEN the Add Transaction screen processes these inputs THEN 'Proc Date should be in format YYYY-MM-DD' is shown and no transaction is added (OTEI-C07-AC-16; OTEI-BR-078)

### Requirement 19: OTEI-REQ-F-079 (business rule)

**Business need (OTEI-C07-N-05):** The system shall require the origination and processing dates in YYYY-MM-DD form ('Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD') and as real calendar dates ('Orig Date - Not a valid date...', 'Proc Date - Not a valid date...'), accepting a date that is rejected only as outside the supported range (message number 2513).

**As built today:** When the Orig Date has the right layout but the date validation service (mask 'YYYY-MM-DD') finds it is not a real calendar date, the system shall reject the entry with 'Orig Date - Not a valid date...' and add nothing.

#### Acceptance criteria

1. When the Orig Date has the right layout but the date validation service (mask 'YYYY-MM-DD') finds it is not a real calendar date, the system shall reject the entry with 'Orig Date - Not a valid date...' and add nothing. (rules OTEI-BR-079)
2. GIVEN Orig Date: 2024-02-30; Proc Date: 2024-03-01 WHEN the Add Transaction screen processes these inputs THEN 'Orig Date - Not a valid date...' is shown and no transaction is added (OTEI-C07-AC-17; OTEI-BR-079)

### Requirement 20: OTEI-REQ-F-080 (business rule)

**Business need (OTEI-C07-N-05):** The system shall require the origination and processing dates in YYYY-MM-DD form ('Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD') and as real calendar dates ('Orig Date - Not a valid date...', 'Proc Date - Not a valid date...'), accepting a date that is rejected only as outside the supported range (message number 2513).

**As built today:** When the Proc Date has the right layout but the date validation service (mask 'YYYY-MM-DD') finds it is not a real calendar date, the system shall reject the entry with 'Proc Date - Not a valid date...' and add nothing.

#### Acceptance criteria

1. When the Proc Date has the right layout but the date validation service (mask 'YYYY-MM-DD') finds it is not a real calendar date, the system shall reject the entry with 'Proc Date - Not a valid date...' and add nothing. (rules OTEI-BR-080)
2. GIVEN Orig Date: 2024-03-01; Proc Date: 2024-13-05 WHEN the Add Transaction screen processes these inputs THEN 'Proc Date - Not a valid date...' is shown and no transaction is added (OTEI-C07-AC-18; OTEI-BR-080)

### Requirement 21: OTEI-REQ-F-081 (business rule)

**Business need (OTEI-C07-N-05):** The system shall require the origination and processing dates in YYYY-MM-DD form ('Orig Date should be in format YYYY-MM-DD', 'Proc Date should be in format YYYY-MM-DD') and as real calendar dates ('Orig Date - Not a valid date...', 'Proc Date - Not a valid date...'), accepting a date that is rejected only as outside the supported range (message number 2513).

**As built today:** When the date validation service rejects the Orig Date or Proc Date only with message number '2513' (date outside the supported range), the system shall accept that date as valid.

#### Acceptance criteria

1. When the date validation service rejects the Orig Date or Proc Date only with message number '2513' (date outside the supported range), the system shall accept that date as valid. (rules OTEI-BR-081)
2. GIVEN Orig Date: 1500-01-01; Date utility result: message number '2513' (Unsupp. Range) WHEN the Add Transaction screen processes these inputs THEN The Orig Date is accepted and validation continues (OTEI-C07-AC-19; OTEI-BR-081)

### Requirement 22: OTEI-REQ-F-082 (business rule)

**Business need (OTEI-C07-N-03):** The system shall require the type code, category code and merchant ID to be all digits ('Type CD must be Numeric...', 'Category CD must be Numeric...', 'Merchant ID must be Numeric...').

**As built today:** When all earlier checks pass but the merchant ID is not entirely digits, the system shall reject the entry with 'Merchant ID must be Numeric...' and place the cursor on the merchant ID.

#### Acceptance criteria

1. When all earlier checks pass but the merchant ID is not entirely digits, the system shall reject the entry with 'Merchant ID must be Numeric...' and place the cursor on the merchant ID. (rules OTEI-BR-082)
2. GIVEN a valid account, numeric codes, valid amount and dates, and Merchant ID '12AB' WHEN the user submits the entry THEN nothing is added, the message 'Merchant ID must be Numeric...' is shown and focus is on the merchant ID (OTEI-C07-AC-23; OTEI-BR-082)

## Screens and components

### Add transaction (S-TRANSACTION-ADD)

Enter a new transaction for an account or card, check every field, confirm and save it; copy the last transaction to save typing.

Prototype: `ui-reference/index.html#/S-TRANSACTION-ADD`. Replaces the legacy screens COTRN2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| New transaction | form |  | All detail fields are required and checked in tab order; the first error gets focus and all errors are listed above the form. |  | OTEI-REQ-F-062 |
| Account ID | text | 11 digits; fill this or the card number | 'Account or Card Number must be entered...'; 'Account ID must be Numeric...'; 'Account ID NOT found...'. |  |  |
| Type | select |  | 'Type CD can NOT be empty...'; 'Type CD must be Numeric...'. |  | OTEI-REQ-F-063, OTEI-REQ-F-074 |
| Category code | text |  | 'Category CD can NOT be empty...'; 'Category CD must be Numeric...'. |  | OTEI-REQ-F-064, OTEI-REQ-F-075 |
| Source | text |  | 'Source can NOT be empty...'. |  | OTEI-REQ-F-065 |
| Description | text |  | 'Description can NOT be empty...'. |  | OTEI-REQ-F-066 |
| Amount | money | Signed, up to 8 digits and 2 decimals | 'Amount can NOT be empty...'; 'Amount should be in format -99999999.99'. |  | OTEI-REQ-F-067, OTEI-REQ-F-076 |
| Original date | date | YYYY-MM-DD | 'Orig Date can NOT be empty...'; 'Orig Date should be in format YYYY-MM-DD'; 'Orig Date - Not a valid date...' (a date rejected only as outside the supported range is accepted). |  | OTEI-REQ-F-068, OTEI-REQ-F-077, OTEI-REQ-F-079 |
| Processed date | date | YYYY-MM-DD | 'Proc Date can NOT be empty...'; 'Proc Date should be in format YYYY-MM-DD'; 'Proc Date - Not a valid date...'. |  | OTEI-REQ-F-069, OTEI-REQ-F-078, OTEI-REQ-F-080 |
| Merchant ID | text |  | 'Merchant ID can NOT be empty...'; 'Merchant ID must be Numeric...'. |  | OTEI-REQ-F-070, OTEI-REQ-F-082 |
| Merchant name | text |  | 'Merchant Name can NOT be empty...'. |  | OTEI-REQ-F-071 |
| Merchant city | text |  | 'Merchant City can NOT be empty...'. |  | OTEI-REQ-F-072 |
| Merchant ZIP | text |  | 'Merchant Zip can NOT be empty...'. |  | OTEI-REQ-F-073 |


## Data models

#### CVACT03Y

File record of COTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA05Y

File record of COTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |

- COCOM01Y (working storage of COTRN02C): see data-contracts.md.
- COTTL01Y (working storage of COTRN02C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN02C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN02C): see data-contracts.md.
- CVACT01Y (working storage of COTRN02C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-061 | Transaction must be tied to a card/account that exists in the card cross-reference | business rule | WHEN neither an Account ID nor a Card Number is entered, THE Add Transaction screen SHALL reject the entry with 'Account or Card Number must be entered...' and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-062 | All transaction detail fields are required | business rule | WHEN a transaction is submitted with Enter, THE Transaction Add screen SHALL check that the detail fields are filled in this order — Type CD, Category CD, Source, Description, Amount, Orig Date, Proc Date, Merchant ID, Merchant Name, Merchant City, Merchant Zip — report only the first empty one (blank or unset), place the cursor on it, and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-063 | Reject missing transaction type code | business rule | WHEN the transaction type code is empty, THE Transaction Add screen SHALL show 'Type CD can NOT be empty...' with the cursor on the type code and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-064 | Reject missing transaction category code | business rule | WHEN the type code is filled but the category code is empty, THE Transaction Add screen SHALL show 'Category CD can NOT be empty...' with the cursor on the category code and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-065 | Reject missing transaction source | business rule | WHEN type and category are filled but the source is empty, THE Transaction Add screen SHALL show 'Source can NOT be empty...' with the cursor on the source and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-066 | Reject missing transaction description | business rule | WHEN type, category and source are filled but the description is empty, THE Transaction Add screen SHALL show 'Description can NOT be empty...' with the cursor on the description and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-067 | Reject missing transaction amount | business rule | WHEN the fields before it are filled but the amount is empty, THE Transaction Add screen SHALL show 'Amount can NOT be empty...' with the cursor on the amount and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-068 | Reject missing origination date | business rule | WHEN the fields before it are filled but the origination date is empty, THE Transaction Add screen SHALL show 'Orig Date can NOT be empty...' with the cursor on the origination date and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-069 | Reject missing processing date | business rule | WHEN the fields before it are filled but the processing date is empty, THE Transaction Add screen SHALL show 'Proc Date can NOT be empty...' with the cursor on the processing date and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-070 | Reject missing merchant ID | business rule | WHEN the fields before it are filled but the merchant ID is empty, THE Transaction Add screen SHALL show 'Merchant ID can NOT be empty...' with the cursor on the merchant ID and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-071 | Reject missing merchant name | business rule | WHEN the fields before it are filled but the merchant name is empty, THE Transaction Add screen SHALL show 'Merchant Name can NOT be empty...' with the cursor on the merchant name and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-072 | Reject missing merchant city | business rule | WHEN the fields before it are filled but the merchant city is empty, THE Transaction Add screen SHALL show 'Merchant City can NOT be empty...' with the cursor on the merchant city and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-073 | Reject missing merchant zip | business rule | WHEN all other fields are filled but the merchant zip is empty, THE Transaction Add screen SHALL show 'Merchant Zip can NOT be empty...' with the cursor on the merchant zip and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-074 | Require numeric type and category | business rule | WHEN the transaction type code is not entirely digits, THE Transaction Add screen SHALL reject the entry with 'Type CD must be Numeric...' and place the cursor on the type code. | high | app/cbl/COTRN02C.cbl:322-337, app/cbl/COTRN02C.cbl:430-436, app/cbl/COTRN02C.cbl:516-534, app/cpy-bms/COTRN02.CPY:72 |
| OTEI-BR-075 | Require numeric type and category | business rule | WHEN the type code is numeric but the transaction category code is not entirely digits, THE Transaction Add screen SHALL reject the entry with 'Category CD must be Numeric...' and place the cursor on the category code. | high | app/cbl/COTRN02C.cbl:322-337, app/cbl/COTRN02C.cbl:430-436, app/cbl/COTRN02C.cbl:516-534, app/cpy-bms/COTRN02.CPY:72 |
| OTEI-BR-076 | Validate amount format | business rule | WHEN the entered transaction amount is not a sign ('+' or '-') followed by 8 digits, a '.', and 2 digits, THE Transaction Add screen SHALL reject the entry with the message 'Amount should be in format -99999999.99' and place the cursor on the amount. | high | app/cbl/COTRN02C.cbl:339-351, app/cbl/COTRN02C.cbl:383-386, app/cbl/COTRN02C.cbl:456-458, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-077 | Validate origination date format | business rule | WHEN the Orig Date is not laid out as YYYY-MM-DD (four digits, '-', two digits, '-', two digits), THE Add Transaction screen SHALL reject the entry with 'Orig Date should be in format YYYY-MM-DD' and add nothing. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:389-427, app/cbl/COTRN02C.cbl:59, app/cbl/COTRN02C.cbl:65-69 |
| OTEI-BR-078 | Validate processing date format | business rule | WHEN the Proc Date is not laid out as YYYY-MM-DD (four digits, '-', two digits, '-', two digits), THE Add Transaction screen SHALL reject the entry with 'Proc Date should be in format YYYY-MM-DD' and add nothing. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:389-427, app/cbl/COTRN02C.cbl:59, app/cbl/COTRN02C.cbl:65-69 |
| OTEI-BR-079 | Check origination date is a real date | business rule | WHEN the Orig Date has the right layout but the date utility (CSUTLDTC, mask 'YYYY-MM-DD') finds it is not a real calendar date, THE Add Transaction screen SHALL reject the entry with 'Orig Date - Not a valid date...' and add nothing. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:389-427, app/cbl/COTRN02C.cbl:59, app/cbl/COTRN02C.cbl:65-69 |
| OTEI-BR-080 | Check processing date is a real date | business rule | WHEN the Proc Date has the right layout but the date utility (CSUTLDTC, mask 'YYYY-MM-DD') finds it is not a real calendar date, THE Add Transaction screen SHALL reject the entry with 'Proc Date - Not a valid date...' and add nothing. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:389-427, app/cbl/COTRN02C.cbl:59, app/cbl/COTRN02C.cbl:65-69 |
| OTEI-BR-081 | Check origination date is a real date | business rule | WHEN the date utility rejects the Orig Date or Proc Date only with message number '2513' (date outside the supported range), THE Add Transaction screen SHALL accept that date as valid. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:389-427, app/cbl/COTRN02C.cbl:59, app/cbl/COTRN02C.cbl:65-69 |
| OTEI-BR-082 | Require numeric merchant ID | business rule | WHEN all earlier checks pass but the merchant ID is not entirely digits, THE Transaction Add screen SHALL reject the entry with 'Merchant ID must be Numeric...' and place the cursor on the merchant ID. | high | app/cbl/COTRN02C.cbl:322-337, app/cbl/COTRN02C.cbl:430-436, app/cbl/COTRN02C.cbl:516-534, app/cpy-bms/COTRN02.CPY:72 |

### Worked examples

- OTEI-BR-061: Account ID = (blank); Card Number = (blank) → 'Account or Card Number must be entered...' is shown and no transaction is added
- OTEI-BR-062: Merchant City = (blank); all other fields = filled → 'Merchant City can NOT be empty...' is shown, cursor on Merchant City, no transaction added
- OTEI-BR-062: Description = (blank); Merchant Zip = (blank) → Only 'Description can NOT be empty...' is shown, because Description is checked first
- OTEI-BR-063: Type CD = (blank) → 'Type CD can NOT be empty...' shown; nothing added
- OTEI-BR-064: Type CD = 01; Category CD = (blank) → 'Category CD can NOT be empty...' shown; nothing added
- OTEI-BR-065: Type CD = 01; Category CD = 0001; Source = (blank) → 'Source can NOT be empty...' shown; nothing added
- OTEI-BR-066: Source = POS TERM; Description = (blank) → 'Description can NOT be empty...' shown; nothing added
- OTEI-BR-067: Description = Grocery purchase; Amount = (blank) → 'Amount can NOT be empty...' shown; nothing added
- OTEI-BR-068: Amount = +00000050.00; Orig Date = (blank) → 'Orig Date can NOT be empty...' shown; nothing added
- OTEI-BR-069: Orig Date = 2026-11-30; Proc Date = (blank) → 'Proc Date can NOT be empty...' shown; nothing added
- OTEI-BR-070: Proc Date = 2026-12-01; Merchant ID = (blank) → 'Merchant ID can NOT be empty...' shown; nothing added
- OTEI-BR-071: Merchant ID = 123456789; Merchant Name = (blank) → 'Merchant Name can NOT be empty...' shown; nothing added
- OTEI-BR-072: Merchant Name = Corner Store; Merchant City = (blank) → 'Merchant City can NOT be empty...' shown; nothing added
- OTEI-BR-073: Merchant City = Seattle; Merchant Zip = (blank) → 'Merchant Zip can NOT be empty...' shown; nothing added
- OTEI-BR-077: Orig Date = 2024/03/01 → 'Orig Date should be in format YYYY-MM-DD' is shown and no transaction is added
- OTEI-BR-078: Orig Date = 2024-03-01; Proc Date = 03-01-2024 → 'Proc Date should be in format YYYY-MM-DD' is shown and no transaction is added
- OTEI-BR-079: Orig Date = 2024-02-30; Proc Date = 2024-03-01 → 'Orig Date - Not a valid date...' is shown and no transaction is added
- OTEI-BR-080: Orig Date = 2024-03-01; Proc Date = 2024-13-05 → 'Proc Date - Not a valid date...' is shown and no transaction is added
- OTEI-BR-081: Orig Date = 1500-01-01; Date utility result = message number '2513' (Unsupp. Range) → The Orig Date is accepted and validation continues

## Decision tables

#### First empty detail field on Enter

| First empty detail field (checked in order Type CD, Category CD, Source, Description, Amount, Orig Date, Proc Date, Merchant ID, Merchant Name, Merchant City, Merchant Zip) | Message shown, cursor placed on that field, transaction not added | Rule |
|---|---|---|
| Type CD | 'Type CD can NOT be empty...' | OTEI-BR-063 |
| Category CD | 'Category CD can NOT be empty...' | OTEI-BR-064 |
| Source | 'Source can NOT be empty...' | OTEI-BR-065 |
| Description | 'Description can NOT be empty...' | OTEI-BR-066 |
| Amount | 'Amount can NOT be empty...' | OTEI-BR-067 |
| Orig Date | 'Orig Date can NOT be empty...' | OTEI-BR-068 |
| Proc Date | 'Proc Date can NOT be empty...' | OTEI-BR-069 |
| Merchant ID | 'Merchant ID can NOT be empty...' | OTEI-BR-070 |
| Merchant Name | 'Merchant Name can NOT be empty...' | OTEI-BR-071 |
| Merchant City | 'Merchant City can NOT be empty...' | OTEI-BR-072 |
| Merchant Zip | 'Merchant Zip can NOT be empty...' | OTEI-BR-073 |

#### Origination and processing date acceptance

| Date field | Laid out as YYYY-MM-DD | Date validation service result | Entry rejected or date accepted | Rule |
|---|---|---|---|---|
| Orig Date | No | - | Reject with 'Orig Date should be in format YYYY-MM-DD', add nothing | OTEI-BR-077 |
| Proc Date | No | - | Reject with 'Proc Date should be in format YYYY-MM-DD', add nothing | OTEI-BR-078 |
| Orig Date | Yes | Not a real calendar date | Reject with 'Orig Date - Not a valid date...', add nothing | OTEI-BR-079 |
| Proc Date | Yes | Not a real calendar date | Reject with 'Proc Date - Not a valid date...', add nothing | OTEI-BR-080 |
| Orig Date or Proc Date | Yes | Rejected only with message number '2513' (date outside the supported range) | Accept the date as valid | OTEI-BR-081 |


## Design notes

None.

## Open questions

- SME-178: When adding a transaction: (a) the origination and processing dates are accepted even when the date check flags them with message code 2513 ('outside the supported range') — what does that code mean, and should such dates still be accepted? (b) Should the processing date have to be on or after the origination date? (Card operations SME) On OTEI-BR-076, OTEI-BR-075, OTEI-BR-082, OTEI-BR-077, OTEI-BR-078, OTEI-BR-080, OTEI-BR-081.
- DEF-017: Is this intended? When both an Account ID and a Card Number are entered, the account wins: the typed card number is overwritten with the card that the cross-reference links to the account, and nothing checks that the typed card belongs to that account. If an account has more than one card, the account path always takes the one card that the alternate-index read returns. (Subject-matter expert) On OTEI-BR-061.
- DEF-048: Confirm this is deliberate: A date that the date utility reports with message number 2513 (CEEDAYS 'Unsupp. Range', a date outside the supported calendar range, for example a year before 1582) is accepted as valid. Out-of-range Orig and Proc dates can therefore be posted. (Subject-matter expert) On OTEI-BR-077, OTEI-BR-078, OTEI-BR-080, OTEI-BR-081.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (23 in all).
