# Feature specification: Find the account to update

**Feature:** APPA-C01 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C01)

As a staff operator, I want to enter the account number on a blank account update screen, so that I can bring up the account and customer details I need to change.

Gives staff operators a clean starting point for updating an account: an empty search form that asks only for the account number. It must never carry over an account or entries from an earlier session, and must never act on anything other than the account number until that account has been found.

**Acceptance scenarios:**

1. **Given** Came from: 'COMEN01C'; Key pressed: Enter, **when** the Account Update screen processes these inputs, **then** Blank account search screen is shown with 'Enter or update id of account to update' (APPA-C01-AC-01)
2. **Given** Entry: first time from the menu, **when** the Account Update screen processes these inputs, **then** Message 'Enter or update id of account to update' is shown (APPA-C01-AC-02)
3. **Given** Entry: from the main menu, option 2, **when** the Account Update screen processes these inputs, **then** Screen shows 'Enter or update id of account to update' (APPA-C01-AC-03)
4. **Given** Account details: not yet retrieved; Key pressed: Enter, **when** the Account Update screen processes these inputs, **then** Screen shows 'Enter or update id of account to update' (APPA-C01-AC-04)
5. **Given** Account number entered: '*', **when** the account update screen processes these inputs, **then** The account number is treated as not supplied (the later account check reports it). (APPA-C01-AC-05)
6. **Given** Arrival: from main menu, **when** the account update screen processes these inputs, **then** The screen is sent without prefilled account values. (APPA-C01-AC-06)
7. **Given** No account details have been fetched yet and the operator has typed account number 00000000001 and also typed values into other fields (for example a first name and a credit limit), **when** the operator submits the account update screen, **then** only the account number 00000000001 is read and used; the values typed into every other field are ignored and not staged as changes (APPA-C01-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C01-N-01**: The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed. (restates APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-005)
- **APPA-C01-N-02**: The system shall, until an account has been found, take only the account number from the operator, treating an account number entered as '*' or left blank as not supplied. (restates APPA-REQ-F-003, APPA-REQ-F-004)

## Requirements

### Functional requirements

- **APPA-REQ-F-001** (formatting): The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed. *As built today:* When the operator did not press PF3 and either is entering account update fresh with no account fetched or arrives from the main menu ('COMEN01C') for the first time, the system shall clear its working data, show the blank account search screen and wait for the operator's account number. Rules: APPA-BR-001.
- **APPA-REQ-F-002** (formatting): The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed. *As built today:* When the account update screen is shown on first entry, including after a completed or failed update resets it, or before an account's details have been retrieved, the system shall show the information message 'Enter or update id of account to update'. Rules: APPA-BR-002, APPA-BR-003.
- **APPA-REQ-F-003** (design note): The system shall, until an account has been found, take only the account number from the operator, treating an account number entered as '*' or left blank as not supplied. *As built today:* When the operator submits the account update screen with the account number entered as '*' or left blank, the system shall treat the account number as not supplied, and otherwise take the entered number as the account to look up. Rules: APPA-BR-004.
- **APPA-REQ-F-004** (design note): The system shall, until an account has been found, take only the account number from the operator, treating an account number entered as '*' or left blank as not supplied. *As built today:* While account details have not yet been fetched, the system shall read only the account number and ignore every other field on the screen. Rules: APPA-BR-005.
- **APPA-REQ-F-005** (formatting): The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed. *As built today:* When the screen is sent on a first entry into the program, the system shall not fill the account number or account fields from saved data. Rules: APPA-BR-006.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-001 | Show blank search screen on first entry | formatting | WHEN the operator did not press PF3 and either is entering account update fresh with no account fetched or arrives from the main menu ('COMEN01C') for the first time, THE Account Update screen SHALL clear its working data, show the blank account search screen and wait for the operator's account number. | medium | app/cbl/COACTUPC.cbl:880-886, app/cbl/COACTUPC.cbl:921, app/cbl/COACTUPC.cbl:964-973, app/cbl/COACTUPC.cbl:1007-1019 |
| APPA-BR-002 | Prompt for account key on first entry | formatting | WHEN the account update screen is shown on first entry, including after a completed or failed update resets it, THE Account Update screen SHALL show the information message 'Enter or update id of account to update'. | medium | app/cbl/COACTUPC.cbl:2955-2959, app/cbl/COACTUPC.cbl:468-469, app/cbl/COACTUPC.cbl:964-973, app/cbl/COACTUPC.cbl:978-990 |
| APPA-BR-003 | Prompt for account key before details fetched | formatting | WHEN the account update screen is shown on first entry, or before an account's details have been retrieved, THE Account Update screen SHALL show the information message 'Enter or update id of account to update'. | medium | app/cbl/COACTUPC.cbl:2955-2961, app/cbl/COACTUPC.cbl:468-469, app/cbl/COACTUPC.cbl:2976 |
| APPA-BR-004 | Interpret entered account number | design note | WHEN the operator submits the account update screen with the account number entered as '*' or left blank, THE account update screen SHALL treat the account number as not supplied; otherwise it SHALL take the entered number as the account to look up. | medium | app/cbl/COACTUPC.cbl:1047, app/cbl/COACTUPC.cbl:1051-1058, app/cbl/COACTUPC.cbl:1060-1062 |
| APPA-BR-005 | Interpret entered account number | design note | WHEN account details have not yet been fetched, THE account update screen SHALL read only the account number and ignore every other field on the screen. | medium | app/cbl/COACTUPC.cbl:1047, app/cbl/COACTUPC.cbl:1051-1058, app/cbl/COACTUPC.cbl:1060-1062 |
| APPA-BR-006 | Choose which account values to display | formatting | WHEN the screen is sent on a first entry into the program, THE account update screen SHALL not fill the account number or account fields from saved data. | medium | app/cbl/COACTUPC.cbl:2649-2653, app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:656-666, app/cbl/COACTUPC.cbl:2890-2895 |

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

- SME-062: When the account update screen cannot find the customer record for an account, should it stop retrieving details and block the operator from editing that account? (Business analyst, account servicing) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-063: When an account update is saved, the account record is written first and then the customer record. If the customer write fails, must the account change be undone too, so that both are saved together or neither is? (Solution architect) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-064: Which state and ZIP-code prefix combinations are valid (for example 'CA90', 'NY10'), what is the full list, and who maintains it? (Data governance) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-002, APPA-BR-006, APPA-BR-003.
- SME-068: On the account update screen, the error message says the account number must be an 11-digit non-zero number, but only blank, non-numeric and zero values are rejected. Should exactly 11 digits be required? (Business analyst, account servicing) On APPA-BR-002, APPA-BR-006, APPA-BR-003.

### Decision table gaps

None.
