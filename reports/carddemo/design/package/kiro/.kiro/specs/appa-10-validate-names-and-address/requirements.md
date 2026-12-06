# Requirements: Validate names and address (APPA-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Checks the customer's names and US address whenever the operator changes account details, so the customer record holds complete, sensible data. It must never save a missing first name, last name, city, state, country or first address line, letters-only fields holding other characters, an invalid US state, ZIP or phone number, or a state that does not match the ZIP.

**User story:** As an operator, I want names and address fields checked when I change them, so that the customer record holds complete, sensible name and US address data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C10-N-01**: The system shall require First Name, Last Name, City, State and Country, rejecting an empty one with '<field> must be supplied.' and one containing anything other than letters and spaces with '<field> can have alphabets only.' (restates APPA-REQ-F-058, APPA-REQ-F-059)
- **APPA-C10-N-02**: The system shall allow the Middle Name to be empty but reject one containing anything other than letters and spaces with 'Middle Name can have alphabets only.' (restates APPA-REQ-F-060)
- **APPA-C10-N-03**: The system shall require Address Line 1, with any characters allowed, rejecting an empty one with 'Address Line 1 must be supplied.', and shall leave Address Line 2 unchecked. (restates APPA-REQ-F-061)
- **APPA-C10-N-04**: The system shall accept only a valid US state code, a numeric non-zero ZIP and funds transfer account, valid US numbers for both phones, a primary card holder indicator of 'Y' or 'N', and a state that matches the ZIP. (restates APPA-REQ-F-062)

## Requirements

### Requirement 1: APPA-REQ-F-058 (business rule)

**Business need (APPA-C10-N-01):** The system shall require First Name, Last Name, City, State and Country, rejecting an empty one with '<field> must be supplied.' and one containing anything other than letters and spaces with '<field> can have alphabets only.'

**As built today:** If changed account details are submitted and a required name or address field (First Name, Last Name, State, City, Country) is empty, then the system shall reject the input with the message '<field> must be supplied.'.

#### Acceptance criteria

1. If changed account details are submitted and a required name or address field (First Name, Last Name, State, City, Country) is empty, then the system shall reject the input with the message '<field> must be supplied.'. (rules APPA-BR-086)
2. GIVEN Account details are shown and the operator changes the details, leaving First Name empty WHEN the changes are submitted THEN the input is rejected with 'First Name must be supplied.' (APPA-C10-AC-04; APPA-BR-086)
3. GIVEN Account details are shown and the operator changes the details, leaving City empty WHEN the changes are submitted THEN the input is rejected with 'City must be supplied.' (APPA-C10-AC-05; APPA-BR-086)

### Requirement 2: APPA-REQ-F-059 (business rule)

**Business need (APPA-C10-N-01):** The system shall require First Name, Last Name, City, State and Country, rejecting an empty one with '<field> must be supplied.' and one containing anything other than letters and spaces with '<field> can have alphabets only.'

**As built today:** If a required name or address field (First Name, Last Name, State, City, Country) contains anything other than letters and spaces, then the system shall reject the input with the message '<field> can have alphabets only.'.

#### Acceptance criteria

1. If a required name or address field (First Name, Last Name, State, City, Country) contains anything other than letters and spaces, then the system shall reject the input with the message '<field> can have alphabets only.'. (rules APPA-BR-087)
2. GIVEN First Name: Mary Ann WHEN the Account Update screen processes these inputs THEN Accepted (APPA-C10-AC-01; APPA-BR-087)

### Requirement 3: APPA-REQ-F-060 (business rule)

**Business need (APPA-C10-N-02):** The system shall allow the Middle Name to be empty but reject one containing anything other than letters and spaces with 'Middle Name can have alphabets only.'

**As built today:** When changed account details are submitted, the system shall accept an empty Middle Name but reject a Middle Name containing anything other than letters and spaces with the message 'Middle Name can have alphabets only.'.

#### Acceptance criteria

1. When changed account details are submitted, the system shall accept an empty Middle Name but reject a Middle Name containing anything other than letters and spaces with the message 'Middle Name can have alphabets only.'. (rules APPA-BR-088)
2. GIVEN Middle Name: (blank) WHEN the Account Update screen processes these inputs THEN Accepted (APPA-C10-AC-02; APPA-BR-088)

### Requirement 4: APPA-REQ-F-061 (business rule)

**Business need (APPA-C10-N-03):** The system shall require Address Line 1, with any characters allowed, rejecting an empty one with 'Address Line 1 must be supplied.', and shall leave Address Line 2 unchecked.

**As built today:** When changed account details are submitted, the system shall require Address Line 1 to be filled in (any characters allowed), rejecting an empty value with 'Address Line 1 must be supplied.', and shall not check Address Line 2.

#### Acceptance criteria

1. When changed account details are submitted, the system shall require Address Line 1 to be filled in (any characters allowed), rejecting an empty value with 'Address Line 1 must be supplied.', and shall not check Address Line 2. (rules APPA-BR-089)
2. GIVEN Address Line 1: 12 Main St #4 WHEN the Account Update screen processes these inputs THEN Accepted (APPA-C10-AC-03; APPA-BR-089)

### Requirement 5: APPA-REQ-F-062 (business rule)

**Business need (APPA-C10-N-04):** The system shall accept only a valid US state code, a numeric non-zero ZIP and funds transfer account, valid US numbers for both phones, a primary card holder indicator of 'Y' or 'N', and a state that matches the ZIP.

**As built today:** When changed account details are submitted, the system shall check that the State is a valid US state code, the Zip and EFT Account Id are numeric and non-zero, both phone numbers are valid US numbers, the Primary Card Holder flag is 'Y' or 'N', and the State matches the Zip.

#### Acceptance criteria

1. When changed account details are submitted, the system shall check that the State is a valid US state code, the Zip and EFT Account Id are numeric and non-zero, both phone numbers are valid US numbers, the Primary Card Holder flag is 'Y' or 'N', and the State matches the Zip. (rules APPA-BR-090)
2. GIVEN Account details are shown and the operator changes the State to 'XX', which is not a US state code WHEN the changes are submitted THEN the State is rejected as invalid and the changes are not validated for saving (APPA-C10-AC-06; APPA-BR-090)
3. GIVEN Account details are shown and the operator enters a valid US state code with a ZIP that belongs to a different state WHEN the changes are submitted THEN the input is rejected because the State does not match the Zip (APPA-C10-AC-07; APPA-BR-090)
4. GIVEN Account details are shown and the operator sets the Primary Card Holder flag to 'X' WHEN the changes are submitted THEN the flag is rejected because it is not 'Y' or 'N' (APPA-C10-AC-08; APPA-BR-090)
5. GIVEN Account details are shown and the operator enters a valid US state code, a matching numeric non-zero Zip, a numeric non-zero EFT Account Id, valid US primary and secondary phone numbers and Primary Card Holder 'Y' WHEN the changes are submitted THEN none of these fields is rejected (APPA-C10-AC-09; APPA-BR-090)
