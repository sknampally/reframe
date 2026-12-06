# Requirements: Find the account to update (APPA-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Checks the account number an operator enters before any account or customer is looked up, so work only starts on a properly formed account. It must never fetch details for a missing, non-numeric, short or all-zero account number, and must never keep details from a previous account once a new search starts.

**User story:** As an operator, I want to enter an account number and have it checked before anything is fetched, so that I only work on a valid account and its customer.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C06-N-01**: The system shall, until an account is found, use only the account number entered as the account to look up, treating '*' or blank as not supplied, ignoring all other fields and discarding any account details held from before. (restates APPA-REQ-F-035, APPA-REQ-F-036)
- **APPA-C06-N-02**: The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error. (restates APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039)

## Requirements

### Requirement 1: APPA-REQ-F-035 (design note)

**Business need (APPA-C06-N-01):** The system shall, until an account is found, use only the account number entered as the account to look up, treating '*' or blank as not supplied, ignoring all other fields and discarding any account details held from before.

**As built today:** When the operator submits the account update screen, the system shall treat an account number of '*' or blank as not supplied and otherwise use the entered account number as both the search key and the staged account number.

#### Acceptance criteria

1. When the operator submits the account update screen, the system shall treat an account number of '*' or blank as not supplied and otherwise use the entered account number as both the search key and the staged account number. (rules APPA-BR-061)
2. GIVEN Account number: 00000000001 WHEN the account update screen processes these inputs THEN Account 00000000001 is used as the search key. (APPA-C06-AC-01; APPA-BR-061)
3. GIVEN Account number: '*' WHEN the account update screen processes these inputs THEN The account number is treated as not entered. (APPA-C06-AC-02; APPA-BR-061)

### Requirement 2: APPA-REQ-F-036 (business rule)

**Business need (APPA-C06-N-01):** The system shall, until an account is found, use only the account number entered as the account to look up, treating '*' or blank as not supplied, ignoring all other fields and discarding any account details held from before.

**As built today:** While account details have not yet been fetched, the system shall read and check only the account number entered as the search key, ignore all other fields and clear any account details held from before.

#### Acceptance criteria

1. While account details have not yet been fetched, the system shall read and check only the account number entered as the search key, ignore all other fields and clear any account details held from before. (rules APPA-BR-062, APPA-BR-063, APPA-BR-064)
2. GIVEN Account details fetched: No; Account number: 00000000001; Credit limit: 5000 WHEN the account update screen processes these inputs THEN Only the account number is captured; the credit limit entry is ignored. (APPA-C06-AC-03; APPA-BR-062)
3. GIVEN Account number: (blank) WHEN the Account Update screen processes these inputs THEN Input error; message 'No input received' (APPA-C06-AC-04; APPA-BR-063)
4. GIVEN Account number: 00000000000 WHEN the Account Update screen processes these inputs THEN Input error; account not fetched (APPA-C06-AC-05; APPA-BR-063)
5. GIVEN Screen stage: waiting for an account number; Account number: 00000000001 WHEN the account update processes these inputs THEN Only the account number is checked; no other field is edited (APPA-C06-AC-06; APPA-BR-064) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-037 (business rule)

**Business need (APPA-C06-N-02):** The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error.

**As built today:** If the account number is left blank or holds '*', then the system shall reject it, show the message 'No input received' and show '*' in red in the account number field.

#### Acceptance criteria

1. If the account number is left blank or holds '*', then the system shall reject it, show the message 'No input received' and show '*' in red in the account number field. (rules APPA-BR-065)
2. GIVEN Account number: (blank) WHEN the account update processes these inputs THEN Message 'No input received'; the field shows '*' in red (APPA-C06-AC-07; APPA-BR-065)

### Requirement 4: APPA-REQ-F-038 (business rule)

**Business need (APPA-C06-N-02):** The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error.

**As built today:** If the account number is not all digits (including a number shorter than 11 digits) or is all zeros, then the system shall reject it with 'Account Number if supplied must be a 11 digit Non-Zero Number' and show the field in red.

#### Acceptance criteria

1. If the account number is not all digits (including a number shorter than 11 digits) or is all zeros, then the system shall reject it with 'Account Number if supplied must be a 11 digit Non-Zero Number' and show the field in red. (rules APPA-BR-066)
2. GIVEN Account number: ABC12345678 WHEN the account update processes these inputs THEN Rejected with the same message (APPA-C06-AC-08; APPA-BR-066)

### Requirement 5: APPA-REQ-F-039 (business rule)

**Business need (APPA-C06-N-02):** The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error.

**As built today:** When the account number is an 11-digit number that is not zero, the system shall accept it and use it to look up the account and its customer.

#### Acceptance criteria

1. When the account number is an 11-digit number that is not zero, the system shall accept it and use it to look up the account and its customer. (rules APPA-BR-067)
2. GIVEN Account number: 00000000001 WHEN the account update processes these inputs THEN Accepted; account 00000000001 is read and its details shown (APPA-C06-AC-09; APPA-BR-067)
