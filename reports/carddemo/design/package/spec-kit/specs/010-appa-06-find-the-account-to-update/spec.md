# Feature specification: Find the account to update

**Feature:** APPA-C06 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C06)

As an operator, I want to enter an account number and have it checked before anything is fetched, so that I only work on a valid account and its customer.

Checks the account number an operator enters before any account or customer is looked up, so work only starts on a properly formed account. It must never fetch details for a missing, non-numeric, short or all-zero account number, and must never keep details from a previous account once a new search starts.

**Acceptance scenarios:**

1. **Given** Account number: 00000000001, **when** the account update screen processes these inputs, **then** Account 00000000001 is used as the search key. (APPA-C06-AC-01)
2. **Given** Account number: '*', **when** the account update screen processes these inputs, **then** The account number is treated as not entered. (APPA-C06-AC-02)
3. **Given** Account details fetched: No; Account number: 00000000001; Credit limit: 5000, **when** the account update screen processes these inputs, **then** Only the account number is captured; the credit limit entry is ignored. (APPA-C06-AC-03)
4. **Given** Account number: (blank), **when** the Account Update screen processes these inputs, **then** Input error; message 'No input received' (APPA-C06-AC-04)
5. **Given** Account number: 00000000000, **when** the Account Update screen processes these inputs, **then** Input error; account not fetched (APPA-C06-AC-05)
6. **Given** Screen stage: waiting for an account number; Account number: 00000000001, **when** the account update processes these inputs, **then** Only the account number is checked; no other field is edited (APPA-C06-AC-06)
7. **Given** Account number: (blank), **when** the account update processes these inputs, **then** Message 'No input received'; the field shows '*' in red (APPA-C06-AC-07)
8. **Given** Account number: ABC12345678, **when** the account update processes these inputs, **then** Rejected with the same message (APPA-C06-AC-08)
9. **Given** Account number: 00000000001, **when** the account update processes these inputs, **then** Accepted; account 00000000001 is read and its details shown (APPA-C06-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C06-N-01**: The system shall, until an account is found, use only the account number entered as the account to look up, treating '*' or blank as not supplied, ignoring all other fields and discarding any account details held from before. (restates APPA-REQ-F-035, APPA-REQ-F-036)
- **APPA-C06-N-02**: The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error. (restates APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039)

## Requirements

### Functional requirements

- **APPA-REQ-F-035** (design note): The system shall, until an account is found, use only the account number entered as the account to look up, treating '*' or blank as not supplied, ignoring all other fields and discarding any account details held from before. *As built today:* When the operator submits the account update screen, the system shall treat an account number of '*' or blank as not supplied and otherwise use the entered account number as both the search key and the staged account number. Rules: APPA-BR-061.
- **APPA-REQ-F-036** (business rule): The system shall, until an account is found, use only the account number entered as the account to look up, treating '*' or blank as not supplied, ignoring all other fields and discarding any account details held from before. *As built today:* While account details have not yet been fetched, the system shall read and check only the account number entered as the search key, ignore all other fields and clear any account details held from before. Rules: APPA-BR-062, APPA-BR-063, APPA-BR-064.
- **APPA-REQ-F-037** (business rule): The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error. *As built today:* If the account number is left blank or holds '*', then the system shall reject it, show the message 'No input received' and show '*' in red in the account number field. Rules: APPA-BR-065.
- **APPA-REQ-F-038** (business rule): The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error. *As built today:* If the account number is not all digits (including a number shorter than 11 digits) or is all zeros, then the system shall reject it with 'Account Number if supplied must be a 11 digit Non-Zero Number' and show the field in red. Rules: APPA-BR-066.
- **APPA-REQ-F-039** (business rule): The system shall look up an account only for an 11-digit, non-zero account number, showing 'No input received' when none is entered and 'Account Number if supplied must be a 11 digit Non-Zero Number' when the number is not 11 digits or is all zeros, with the account number field highlighted as in error. *As built today:* When the account number is an 11-digit number that is not zero, the system shall accept it and use it to look up the account and its customer. Rules: APPA-BR-067.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-061 | Interpret entered account number | design note | WHEN the operator submits the account update screen, THE account update screen SHALL treat an account number of '*' or blank as not supplied and otherwise use the entered account number as both the search key and the staged account number. | medium | app/cbl/COACTUPC.cbl:1047, app/cbl/COACTUPC.cbl:1051-1062, app/cbl/COACTUPC.cbl:654-658 |
| APPA-BR-062 | Interpret entered account number | design note | WHEN account details have not yet been fetched, THE account update screen SHALL read only the account number from the screen and ignore all other fields. | medium | app/cbl/COACTUPC.cbl:1047, app/cbl/COACTUPC.cbl:1051-1062, app/cbl/COACTUPC.cbl:654-658 |
| APPA-BR-063 | Skip edits when nothing to validate | business rule | WHEN account details have not yet been fetched, THE Account Update screen SHALL check only the account number entered as the search key and SHALL not check any other field. | high | app/cbl/COACTUPC.cbl:1429-1476, app/cbl/COACTUPC.cbl:1671-1675, app/cbl/COACTUPC.cbl:1681-1779, app/cbl/COACTUPC.cbl:168-170 |
| APPA-BR-064 | Validate search key before fetching | business rule | WHEN no account details have been fetched yet, THE account update SHALL check only the account number entered as the search key and clear any account details held from before. | high | app/cbl/COACTUPC.cbl:1050-1057, app/cbl/COACTUPC.cbl:1429-1447, app/cbl/COACTUPC.cbl:1783-1818, app/cbl/COACTUPC.cbl:479-490 |
| APPA-BR-065 | Validate account number search key | business rule | WHEN the account number is left blank or holds '*', THE account update SHALL reject it, show the message 'No input received' and show '*' in red in the account number field. | high | app/cbl/COACTUPC.cbl:1050-1057, app/cbl/COACTUPC.cbl:1429-1447, app/cbl/COACTUPC.cbl:1783-1818, app/cbl/COACTUPC.cbl:479-490 |
| APPA-BR-066 | Validate account number search key | business rule | WHEN the account number is not all digits (including a number shorter than 11 digits) or is all zeros, THE account update SHALL reject it with 'Account Number if supplied must be a 11 digit Non-Zero Number' and show the field in red. | high | app/cbl/COACTUPC.cbl:1050-1057, app/cbl/COACTUPC.cbl:1429-1447, app/cbl/COACTUPC.cbl:1783-1818, app/cbl/COACTUPC.cbl:479-490 |
| APPA-BR-067 | Validate account number search key | business rule | WHEN the account number is an 11-digit number that is not zero, THE account update SHALL accept it and use it to look up the account and its customer. | high | app/cbl/COACTUPC.cbl:1050-1057, app/cbl/COACTUPC.cbl:1429-1447, app/cbl/COACTUPC.cbl:1783-1818, app/cbl/COACTUPC.cbl:479-490 |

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

- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-062.
- SME-070: On the account update screen, is the account number mandatory? The error text says it is checked only 'if supplied', yet a blank entry is rejected. Which message should a blank entry show? (Business analyst) On APPA-BR-067.
- DEF-035: Confirm this is deliberate: Because text fields are compared ignoring case and surrounding spaces, a correction that only changes capitalisation (e.g. 'smith' to 'Smith') is reported as 'No change detected' and cannot be saved. (Subject-matter expert) On APPA-BR-063.
- DEF-036: Is this intended? For a blank account number, the specific message 'Account number not provided' is always overwritten by the general 'No input received' before the screen is sent, so the specific message never shows. (Subject-matter expert) On APPA-BR-065, APPA-BR-067.

### Decision table gaps

None.
