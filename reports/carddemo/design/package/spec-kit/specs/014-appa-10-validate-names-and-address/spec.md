# Feature specification: Validate names and address

**Feature:** APPA-C10 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C10)

As an operator, I want names and address fields checked when I change them, so that the customer record holds complete, sensible name and US address data.

Checks the customer's names and US address whenever the operator changes account details, so the customer record holds complete, sensible data. It must never save a missing first name, last name, city, state, country or first address line, letters-only fields holding other characters, an invalid US state, ZIP or phone number, or a state that does not match the ZIP.

**Acceptance scenarios:**

1. **Given** First Name: Mary Ann, **when** the Account Update screen processes these inputs, **then** Accepted (APPA-C10-AC-01)
2. **Given** Middle Name: (blank), **when** the Account Update screen processes these inputs, **then** Accepted (APPA-C10-AC-02)
3. **Given** Address Line 1: 12 Main St #4, **when** the Account Update screen processes these inputs, **then** Accepted (APPA-C10-AC-03)
4. **Given** Account details are shown and the operator changes the details, leaving First Name empty, **when** the changes are submitted, **then** the input is rejected with 'First Name must be supplied.' (APPA-C10-AC-04)
5. **Given** Account details are shown and the operator changes the details, leaving City empty, **when** the changes are submitted, **then** the input is rejected with 'City must be supplied.' (APPA-C10-AC-05)
6. **Given** Account details are shown and the operator changes the State to 'XX', which is not a US state code, **when** the changes are submitted, **then** the State is rejected as invalid and the changes are not validated for saving (APPA-C10-AC-06)
7. **Given** Account details are shown and the operator enters a valid US state code with a ZIP that belongs to a different state, **when** the changes are submitted, **then** the input is rejected because the State does not match the Zip (APPA-C10-AC-07)
8. **Given** Account details are shown and the operator sets the Primary Card Holder flag to 'X', **when** the changes are submitted, **then** the flag is rejected because it is not 'Y' or 'N' (APPA-C10-AC-08)
9. **Given** Account details are shown and the operator enters a valid US state code, a matching numeric non-zero Zip, a numeric non-zero EFT Account Id, valid US primary and secondary phone numbers and Primary Card Holder 'Y', **when** the changes are submitted, **then** none of these fields is rejected (APPA-C10-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C10-N-01**: The system shall require First Name, Last Name, City, State and Country, rejecting an empty one with '<field> must be supplied.' and one containing anything other than letters and spaces with '<field> can have alphabets only.' (restates APPA-REQ-F-058, APPA-REQ-F-059)
- **APPA-C10-N-02**: The system shall allow the Middle Name to be empty but reject one containing anything other than letters and spaces with 'Middle Name can have alphabets only.' (restates APPA-REQ-F-060)
- **APPA-C10-N-03**: The system shall require Address Line 1, with any characters allowed, rejecting an empty one with 'Address Line 1 must be supplied.', and shall leave Address Line 2 unchecked. (restates APPA-REQ-F-061)
- **APPA-C10-N-04**: The system shall accept only a valid US state code, a numeric non-zero ZIP and funds transfer account, valid US numbers for both phones, a primary card holder indicator of 'Y' or 'N', and a state that matches the ZIP. (restates APPA-REQ-F-062)

## Requirements

### Functional requirements

- **APPA-REQ-F-058** (business rule): The system shall require First Name, Last Name, City, State and Country, rejecting an empty one with '<field> must be supplied.' and one containing anything other than letters and spaces with '<field> can have alphabets only.' *As built today:* If changed account details are submitted and a required name or address field (First Name, Last Name, State, City, Country) is empty, then the system shall reject the input with the message '<field> must be supplied.'. Rules: APPA-BR-086.
- **APPA-REQ-F-059** (business rule): The system shall require First Name, Last Name, City, State and Country, rejecting an empty one with '<field> must be supplied.' and one containing anything other than letters and spaces with '<field> can have alphabets only.' *As built today:* If a required name or address field (First Name, Last Name, State, City, Country) contains anything other than letters and spaces, then the system shall reject the input with the message '<field> can have alphabets only.'. Rules: APPA-BR-087.
- **APPA-REQ-F-060** (business rule): The system shall allow the Middle Name to be empty but reject one containing anything other than letters and spaces with 'Middle Name can have alphabets only.' *As built today:* When changed account details are submitted, the system shall accept an empty Middle Name but reject a Middle Name containing anything other than letters and spaces with the message 'Middle Name can have alphabets only.'. Rules: APPA-BR-088.
- **APPA-REQ-F-061** (business rule): The system shall require Address Line 1, with any characters allowed, rejecting an empty one with 'Address Line 1 must be supplied.', and shall leave Address Line 2 unchecked. *As built today:* When changed account details are submitted, the system shall require Address Line 1 to be filled in (any characters allowed), rejecting an empty value with 'Address Line 1 must be supplied.', and shall not check Address Line 2. Rules: APPA-BR-089.
- **APPA-REQ-F-062** (business rule): The system shall accept only a valid US state code, a numeric non-zero ZIP and funds transfer account, valid US numbers for both phones, a primary card holder indicator of 'Y' or 'N', and a state that matches the ZIP. *As built today:* When changed account details are submitted, the system shall check that the State is a valid US state code, the Zip and EFT Account Id are numeric and non-zero, both phone numbers are valid US numbers, the Primary Card Holder flag is 'Y' or 'N', and the State matches the Zip. Rules: APPA-BR-090.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-086 | Validate required alphabetic field | business rule | WHEN changed account details are submitted and a required name or address field (First Name, Last Name, State, City, Country) is empty, THE Account Update screen SHALL reject the input with the message '<field> must be supplied.'. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |
| APPA-BR-087 | Validate required alphabetic field | business rule | WHEN a required name or address field (First Name, Last Name, State, City, Country) contains anything other than letters and spaces, THE Account Update screen SHALL reject the input with the message '<field> can have alphabets only.'. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |
| APPA-BR-088 | Validate optional alphabetic field | business rule | WHEN changed account details are submitted, THE Account Update screen SHALL accept an empty Middle Name, but SHALL reject a Middle Name containing anything other than letters and spaces with the message 'Middle Name can have alphabets only.'. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |
| APPA-BR-089 | Validate names, address and contact data | business rule | WHEN changed account details are submitted, THE Account Update screen SHALL require Address Line 1 to be filled in (any characters allowed), rejecting an empty value with 'Address Line 1 must be supplied.', and SHALL not check Address Line 2. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |
| APPA-BR-090 | Validate names, address and contact data | business rule | WHEN changed account details are submitted, THE Account Update screen SHALL also check that the State is a valid US state code, the Zip and EFT Account Id are numeric and non-zero, both phone numbers are valid US numbers, the Primary Card Holder flag is 'Y' or 'N', and the State matches the Zip. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSLKPCDY (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDPY (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-087, APPA-BR-088.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-087, APPA-BR-088.

### Decision table gaps

- Name and address field checks: Country is listed as a required alphabetic field (R21, R22) but is protected from editing (R5); confirm whether these checks can ever apply to it.
