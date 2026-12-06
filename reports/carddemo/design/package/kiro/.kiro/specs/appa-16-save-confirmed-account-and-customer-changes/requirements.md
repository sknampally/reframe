# Requirements: Save confirmed account and customer changes (APPA-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Writes an operator's confirmed account and customer changes in the stored formats. Dates are saved as YYYY-MM-DD and phone numbers as (AAA)BBB-CCCC. It must never write changes unless both records are held and nobody else has changed them since they were shown, and it must never store a date or phone number in any other format.

**User story:** As an operator, I want my confirmed changes saved to the account and customer records in a consistent format, only when nobody else has changed them, so that the master records stay correct.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C16-N-01**: The system shall save confirmed changes only after making sure that nobody else has changed the account or the customer since they were shown, and shall store the account open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'. (restates APPA-REQ-F-088)
- **APPA-C16-N-02**: The system shall store each customer phone number as '(AAA)BBB-CCCC', built from its area code, prefix and line number, and save the other account and customer fields as entered. (restates APPA-REQ-F-089)

## Requirements

### Requirement 1: APPA-REQ-F-088 (design note)

**Business need (APPA-C16-N-01):** The system shall save confirmed changes only after making sure that nobody else has changed the account or the customer since they were shown, and shall store the account open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'.

**As built today:** When confirmed changes are saved, after both the account and customer records are locked and found unchanged by anyone else, the system shall store the open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'.

#### Acceptance criteria

1. When confirmed changes are saved, after both the account and customer records are locked and found unchanged by anyone else, the system shall store the open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'. (rules APPA-BR-118)
2. GIVEN Validated changes with open date year 2020, month 01, day 15 and date of birth year 1980, month 07, day 04, and neither the account nor the customer has been changed by anyone else since they were shown WHEN The user confirms the save THEN The account is stored with open date '2020-01-15' and the customer with date of birth '1980-07-04' (APPA-C16-AC-01; APPA-BR-118)

### Requirement 2: APPA-REQ-F-089 (design note)

**Business need (APPA-C16-N-02):** The system shall store each customer phone number as '(AAA)BBB-CCCC', built from its area code, prefix and line number, and save the other account and customer fields as entered.

**As built today:** When confirmed changes are saved, the system shall store each customer phone number on the customer record as '(AAA)BBB-CCCC' from its area code, prefix (exchange) and line parts, and copy the other account and customer fields as entered.

#### Acceptance criteria

1. When confirmed changes are saved, the system shall store each customer phone number on the customer record as '(AAA)BBB-CCCC' from its area code, prefix (exchange) and line parts, and copy the other account and customer fields as entered. (rules APPA-BR-119, APPA-BR-120)
2. GIVEN Validated changes where Phone Number 1 has area code '212', prefix '555' and line number '1234' WHEN The user confirms the save THEN The customer is stored with Phone Number 1 '(212)555-1234', and the other changed fields are stored as entered (APPA-C16-AC-02; APPA-BR-119, APPA-BR-120)
