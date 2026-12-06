# Requirements: Enter changes to account and customer details (APPA-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Lets a staff operator propose new values for an account's and its customer's details on the update screen, field by field. A field entered as '*' or left blank carries no value; every other entry is taken as the proposed value. It must never let the operator change the customer number, and must keep a typed amount exactly as typed, using it as a number only when it is a valid currency amount.

**User story:** As a staff operator, I want to type new values only into the fields I want to change, using '*' or blank for fields I leave alone, so that only the values I supply are proposed as changes.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C03-N-01**: The system shall let the operator propose new customer details (name, date of birth, address lines, city, state, ZIP, country, both phone numbers, Social Security number, government-issued ID, funds transfer account and primary card holder indicator), taking each value as entered and treating any field or part entered as '*' or left blank as not supplied. (restates APPA-REQ-F-009, APPA-REQ-F-011, APPA-REQ-F-012, APPA-REQ-F-013, APPA-REQ-F-014, APPA-REQ-F-015, APPA-REQ-F-016)
- **APPA-C03-N-02**: The system shall let the operator propose a new account status, account group and open, expiry and reissue dates, taking each value or date part as entered and treating any entered as '*' or left blank as not supplied. (restates APPA-REQ-F-010, APPA-REQ-F-017, APPA-REQ-F-018)
- **APPA-C03-N-03**: The system shall keep each credit limit, cash credit limit, current balance, current cycle credit and current cycle debit exactly as the operator typed it, take it as the proposed new amount only when it is a valid currency amount, and treat an amount entered as '*' or left blank as not supplied. (restates APPA-REQ-F-019, APPA-REQ-F-020)
- **APPA-C03-N-04**: The system shall never let the operator change the customer number of the account being updated. (restates APPA-REQ-F-021)

## Requirements

### Requirement 1: APPA-REQ-F-009 (design note)

**Business need (APPA-C03-N-01):** The system shall let the operator propose new customer details (name, date of birth, address lines, city, state, ZIP, country, both phone numbers, Social Security number, government-issued ID, funds transfer account and primary card holder indicator), taking each value as entered and treating any field or part entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen for an account whose details are already shown, the system shall treat each date of birth part (year, month, day) entered as '*' or left blank as not supplied, and otherwise take the entered part as the new value.

#### Acceptance criteria

1. When the operator submits the account update screen for an account whose details are already shown, the system shall treat each date of birth part (year, month, day) entered as '*' or left blank as not supplied, and otherwise take the entered part as the new value. (rules APPA-BR-010)
2. GIVEN Date of birth year: '*'; Date of birth month: '07'; Date of birth day: blank WHEN the Account Update screen processes these inputs THEN Year and day are treated as not supplied; month '07' is taken as the new month (APPA-C03-AC-01; APPA-BR-010)

### Requirement 2: APPA-REQ-F-010 (design note)

**Business need (APPA-C03-N-02):** The system shall let the operator propose a new account status, account group and open, expiry and reissue dates, taking each value or date part as entered and treating any entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen for an account whose details are already shown, the system shall treat an account group entered as '*' or left blank as not supplied, and otherwise take the entered group as the new account group.

#### Acceptance criteria

1. When the operator submits the account update screen for an account whose details are already shown, the system shall treat an account group entered as '*' or left blank as not supplied, and otherwise take the entered group as the new account group. (rules APPA-BR-011)
2. GIVEN Account group: '*' WHEN the Account Update screen processes these inputs THEN Account group is treated as not supplied (APPA-C03-AC-02; APPA-BR-011)

### Requirement 3: APPA-REQ-F-011 (design note)

**Business need (APPA-C03-N-01):** The system shall let the operator propose new customer details (name, date of birth, address lines, city, state, ZIP, country, both phone numbers, Social Security number, government-issued ID, funds transfer account and primary card holder indicator), taking each value as entered and treating any field or part entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen for an account whose details are already shown, the system shall treat each part of the primary and secondary phone numbers (area code, exchange or prefix, line) entered as '*' or left blank as not supplied and clear that staged part, and otherwise take the entered part as the new value.

#### Acceptance criteria

1. When the operator submits the account update screen for an account whose details are already shown, the system shall treat each part of the primary and secondary phone numbers (area code, exchange or prefix, line) entered as '*' or left blank as not supplied and clear that staged part, and otherwise take the entered part as the new value. (rules APPA-BR-012, APPA-BR-013, APPA-BR-014)
2. GIVEN Phone 1 area code: 212; Phone 1 prefix: 555; Phone 1 line: 0100 WHEN the account update screen processes these inputs THEN The new primary phone is staged as 212-555-0100. (APPA-C03-AC-03; APPA-BR-014) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Phone 1 area code: blank; Phone 1 prefix: '*'; Phone 1 line: blank WHEN the account update screen processes these inputs THEN All three parts are treated as not entered. (APPA-C03-AC-04; APPA-BR-014) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: APPA-REQ-F-012 (design note)

**Business need (APPA-C03-N-01):** The system shall let the operator propose new customer details (name, date of birth, address lines, city, state, ZIP, country, both phone numbers, Social Security number, government-issued ID, funds transfer account and primary card holder indicator), taking each value as entered and treating any field or part entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen for an account whose details are already shown, the system shall treat a country code, ZIP code, state code or city (held as customer address line 3) entered as '*' or left blank as not supplied, and otherwise take the entered value as the proposed new value.

#### Acceptance criteria

1. When the operator submits the account update screen for an account whose details are already shown, the system shall treat a country code, ZIP code, state code or city (held as customer address line 3) entered as '*' or left blank as not supplied, and otherwise take the entered value as the proposed new value. (rules APPA-BR-015, APPA-BR-016, APPA-BR-017, APPA-BR-018)
2. GIVEN Country code: blank WHEN the Account Update screen processes these inputs THEN Country code is treated as not supplied (APPA-C03-AC-05; APPA-BR-015)
3. GIVEN Country code: 'USA' WHEN the Account Update screen processes these inputs THEN 'USA' is taken as the new country code (APPA-C03-AC-06; APPA-BR-015)
4. GIVEN ZIP code: '*' WHEN the Account Update screen processes these inputs THEN ZIP code is treated as not supplied (APPA-C03-AC-07; APPA-BR-016)
5. GIVEN State code entered: '*' WHEN the account update screen processes these inputs THEN The new state code is treated as not supplied (later checked by the field edits). (APPA-C03-AC-08; APPA-BR-017)
6. GIVEN City entered: blank WHEN the account update screen processes these inputs THEN The new city is treated as not supplied. (APPA-C03-AC-09; APPA-BR-018)

### Requirement 5: APPA-REQ-F-013 (design note)

**Business need (APPA-C03-N-01):** The system shall let the operator propose new customer details (name, date of birth, address lines, city, state, ZIP, country, both phone numbers, Social Security number, government-issued ID, funds transfer account and primary card holder indicator), taking each value as entered and treating any field or part entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen after the account's details have been shown with address line one or address line two entered as '*' or left blank, the system shall treat that address line as not supplied, and otherwise take the entered text as the new address line.

#### Acceptance criteria

1. When the operator submits the account update screen after the account's details have been shown with address line one or address line two entered as '*' or left blank, the system shall treat that address line as not supplied, and otherwise take the entered text as the new address line. (rules APPA-BR-019, APPA-BR-020)
2. GIVEN Address line 2: '*' WHEN the Account Update Input Capture processes these inputs THEN Address line 2 is treated as not supplied (APPA-C03-AC-10; APPA-BR-019)

### Requirement 6: APPA-REQ-F-014 (design note)

**Business need (APPA-C03-N-01):** The system shall let the operator propose new customer details (name, date of birth, address lines, city, state, ZIP, country, both phone numbers, Social Security number, government-issued ID, funds transfer account and primary card holder indicator), taking each value as entered and treating any field or part entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen after the account's details have been shown with the first, middle or last name entered as '*' or left blank, the system shall treat that name as not supplied, and otherwise take the entered name as the new value.

#### Acceptance criteria

1. When the operator submits the account update screen after the account's details have been shown with the first, middle or last name entered as '*' or left blank, the system shall treat that name as not supplied, and otherwise take the entered name as the new value. (rules APPA-BR-021)
2. GIVEN Middle name: blank WHEN the Account Update Input Capture processes these inputs THEN Middle name is treated as not supplied (APPA-C03-AC-11; APPA-BR-021)

### Requirement 7: APPA-REQ-F-015 (design note)

**Business need (APPA-C03-N-01):** The system shall let the operator propose new customer details (name, date of birth, address lines, city, state, ZIP, country, both phone numbers, Social Security number, government-issued ID, funds transfer account and primary card holder indicator), taking each value as entered and treating any field or part entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen, the system shall, for each of the three Social Security number parts separately, treat '*' or blank as not supplied and clear that staged part, and otherwise keep the entered part as the new value.

#### Acceptance criteria

1. When the operator submits the account update screen, the system shall, for each of the three Social Security number parts separately, treat '*' or blank as not supplied and clear that staged part, and otherwise keep the entered part as the new value. (rules APPA-BR-022)
2. GIVEN SSN part 1: 123; SSN part 2: 45; SSN part 3: 6789 WHEN the account update screen processes these inputs THEN All three parts are staged as the new SSN 123-45-6789. (APPA-C03-AC-12; APPA-BR-022) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN SSN part 1: '*'; SSN part 2: 45; SSN part 3: blank WHEN the account update screen processes these inputs THEN Parts 1 and 3 are treated as not entered; part 2 is staged as 45. (APPA-C03-AC-13; APPA-BR-022) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: APPA-REQ-F-016 (design note)

**Business need (APPA-C03-N-01):** The system shall let the operator propose new customer details (name, date of birth, address lines, city, state, ZIP, country, both phone numbers, Social Security number, government-issued ID, funds transfer account and primary card holder indicator), taking each value as entered and treating any field or part entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen with the government-issued ID, the EFT (funds transfer) account code or the primary card holder indicator entered as '*' or left blank, the system shall treat that value as not supplied, and otherwise take the entered value as the proposed new value.

#### Acceptance criteria

1. When the operator submits the account update screen with the government-issued ID, the EFT (funds transfer) account code or the primary card holder indicator entered as '*' or left blank, the system shall treat that value as not supplied, and otherwise take the entered value as the proposed new value. (rules APPA-BR-023, APPA-BR-024, APPA-BR-025)
2. GIVEN EFT account entered: '*' WHEN the account update screen processes these inputs THEN The new EFT account is treated as not supplied. (APPA-C03-AC-14; APPA-BR-023)
3. GIVEN Primary holder indicator entered: blank WHEN the account update screen processes these inputs THEN The new indicator is treated as not supplied. (APPA-C03-AC-15; APPA-BR-024)
4. GIVEN Primary holder indicator entered: 'Y' WHEN the account update screen processes these inputs THEN 'Y' is taken as the proposed new indicator. (APPA-C03-AC-16; APPA-BR-024)
5. GIVEN Government ID entered: '*' WHEN the account update screen processes these inputs THEN The new government ID is treated as not supplied. (APPA-C03-AC-17; APPA-BR-025)

### Requirement 9: APPA-REQ-F-017 (design note)

**Business need (APPA-C03-N-02):** The system shall let the operator propose a new account status, account group and open, expiry and reissue dates, taking each value or date part as entered and treating any entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen with the account status entered as '*' or left blank after the account's details have been shown, the system shall treat the new account status as not supplied, and otherwise take the entered value as the new account status.

#### Acceptance criteria

1. When the operator submits the account update screen with the account status entered as '*' or left blank after the account's details have been shown, the system shall treat the new account status as not supplied, and otherwise take the entered value as the new account status. (rules APPA-BR-026)
2. GIVEN Account status: blank WHEN the Account Update Input Capture processes these inputs THEN Account status is treated as not supplied (APPA-C03-AC-18; APPA-BR-026)
3. GIVEN Account status: N WHEN the Account Update Input Capture processes these inputs THEN 'N' becomes the new account status (APPA-C03-AC-19; APPA-BR-026)

### Requirement 10: APPA-REQ-F-018 (design note)

**Business need (APPA-C03-N-02):** The system shall let the operator propose a new account status, account group and open, expiry and reissue dates, taking each value or date part as entered and treating any entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen, the system shall treat each part (year, month, day) of the open date, expiry date and reissue date entered as '*' or left blank as not supplied, and otherwise take the entered part as the new date part.

#### Acceptance criteria

1. When the operator submits the account update screen, the system shall treat each part (year, month, day) of the open date, expiry date and reissue date entered as '*' or left blank as not supplied, and otherwise take the entered part as the new date part. (rules APPA-BR-027, APPA-BR-028, APPA-BR-029)
2. GIVEN Reissue year: 2025; Reissue month: '*'; Reissue day: 15 WHEN the Account Update Input Capture processes these inputs THEN Year 2025 and day 15 are taken; the month is treated as not supplied (APPA-C03-AC-20; APPA-BR-028)
3. GIVEN Open year: 2019; Open month: 03; Open day: blank WHEN the Account Update Input Capture processes these inputs THEN Year 2019 and month 03 are taken; the day is treated as not supplied (APPA-C03-AC-21; APPA-BR-029)

### Requirement 11: APPA-REQ-F-019 (design note)

**Business need (APPA-C03-N-03):** The system shall keep each credit limit, cash credit limit, current balance, current cycle credit and current cycle debit exactly as the operator typed it, take it as the proposed new amount only when it is a valid currency amount, and treat an amount entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen with the credit limit, cash credit limit, current balance, current cycle credit or current cycle debit entered as '*' or left blank, the system shall treat that amount as not supplied, clearing the staged new cash credit limit.

#### Acceptance criteria

1. When the operator submits the account update screen with the credit limit, cash credit limit, current balance, current cycle credit or current cycle debit entered as '*' or left blank, the system shall treat that amount as not supplied, clearing the staged new cash credit limit. (rules APPA-BR-030, APPA-BR-031, APPA-BR-032, APPA-BR-033, APPA-BR-034)
2. GIVEN Current balance entered: '*' WHEN the account update screen processes these inputs THEN The new current balance is treated as not supplied. (APPA-C03-AC-22; APPA-BR-030)
3. GIVEN Current cycle credit entered: blank WHEN the account update screen processes these inputs THEN The new cycle credit is treated as not supplied. (APPA-C03-AC-23; APPA-BR-031)
4. GIVEN Current cycle debit entered: '*' WHEN the account update screen processes these inputs THEN The new cycle debit is treated as not supplied. (APPA-C03-AC-24; APPA-BR-032)
5. GIVEN Credit limit: '*' WHEN the Account Update Input Capture processes these inputs THEN Credit limit is treated as not supplied (APPA-C03-AC-25; APPA-BR-033)
6. GIVEN Cash credit limit: '*' WHEN the account update screen processes these inputs THEN The new cash credit limit is treated as not entered. (APPA-C03-AC-26; APPA-BR-034) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
7. GIVEN Cash credit limit: blank WHEN the account update screen processes these inputs THEN The new cash credit limit is treated as not entered. (APPA-C03-AC-27; APPA-BR-034) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: APPA-REQ-F-020 (design note)

**Business need (APPA-C03-N-03):** The system shall keep each credit limit, cash credit limit, current balance, current cycle credit and current cycle debit exactly as the operator typed it, take it as the proposed new amount only when it is a valid currency amount, and treat an amount entered as '*' or left blank as not supplied.

**As built today:** When the operator enters a credit limit, cash credit limit, current balance, current cycle credit or current cycle debit, the system shall keep the text as entered and, only when it is a valid currency amount, also convert it to the proposed new numeric amount.

#### Acceptance criteria

1. When the operator enters a credit limit, cash credit limit, current balance, current cycle credit or current cycle debit, the system shall keep the text as entered and, only when it is a valid currency amount, also convert it to the proposed new numeric amount. (rules APPA-BR-035, APPA-BR-036, APPA-BR-037, APPA-BR-038, APPA-BR-039)
2. GIVEN Current balance entered: '12A' WHEN the account update screen processes these inputs THEN The text '12A' is kept for the field edits and redisplay; no numeric balance is set. (APPA-C03-AC-28; APPA-BR-035)
3. GIVEN Current cycle credit entered: 'abc' WHEN the account update screen processes these inputs THEN The text is kept for the field edits; no numeric value is set. (APPA-C03-AC-29; APPA-BR-036)
4. GIVEN Credit limit: $5,000.00 WHEN the Account Update Input Capture processes these inputs THEN The new credit limit amount is 5000.00 (APPA-C03-AC-30; APPA-BR-038)
5. GIVEN Credit limit: 5OOO WHEN the Account Update Input Capture processes these inputs THEN The text is kept but no amount is set; the later Credit Limit check reports it (APPA-C03-AC-31; APPA-BR-038)
6. GIVEN Cash credit limit: $1,500.00 WHEN the account update screen processes these inputs THEN The text is kept and the numeric new cash limit becomes 1500.00. (APPA-C03-AC-32; APPA-BR-039)
7. GIVEN Cash credit limit: ABC WHEN the account update screen processes these inputs THEN The text is kept; the numeric new cash limit is not set (left at zero) and later validation reports it. (APPA-C03-AC-33; APPA-BR-039)

### Requirement 13: APPA-REQ-F-021 (design note)

**Business need (APPA-C03-N-04):** The system shall never let the operator change the customer number of the account being updated.

**As built today:** When the operator submits the account update screen, the system shall treat a customer number of '*' or blank as not supplied and clear the staged new customer number, and otherwise keep the number shown, the field being protected so the operator cannot change it.

#### Acceptance criteria

1. When the operator submits the account update screen, the system shall treat a customer number of '*' or blank as not supplied and clear the staged new customer number, and otherwise keep the number shown, the field being protected so the operator cannot change it. (rules APPA-BR-040)
2. GIVEN Customer number shown: 000000001 WHEN the account update screen processes these inputs THEN The staged new customer number is 000000001. (APPA-C03-AC-34; APPA-BR-040) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Customer number: blank WHEN the account update screen processes these inputs THEN The new customer number is treated as not entered. (APPA-C03-AC-35; APPA-BR-040) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
