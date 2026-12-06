# Requirements: Find the account to update (APPA-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Gives staff operators a clean starting point for updating an account: an empty search form that asks only for the account number. It must never carry over an account or entries from an earlier session, and must never act on anything other than the account number until that account has been found.

**User story:** As a staff operator, I want to enter the account number on a blank account update screen, so that I can bring up the account and customer details I need to change.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C01-N-01**: The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed. (restates APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-005)
- **APPA-C01-N-02**: The system shall, until an account has been found, take only the account number from the operator, treating an account number entered as '*' or left blank as not supplied. (restates APPA-REQ-F-003, APPA-REQ-F-004)

## Requirements

### Requirement 1: APPA-REQ-F-001 (formatting)

**Business need (APPA-C01-N-01):** The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed.

**As built today:** When the operator did not press PF3 and either is entering account update fresh with no account fetched or arrives from the main menu ('COMEN01C') for the first time, the system shall clear its working data, show the blank account search screen and wait for the operator's account number.

#### Acceptance criteria

1. When the operator did not press PF3 and either is entering account update fresh with no account fetched or arrives from the main menu ('COMEN01C') for the first time, the system shall clear its working data, show the blank account search screen and wait for the operator's account number. (rules APPA-BR-001)
2. GIVEN Came from: 'COMEN01C'; Key pressed: Enter WHEN the Account Update screen processes these inputs THEN Blank account search screen is shown with 'Enter or update id of account to update' (APPA-C01-AC-01; APPA-BR-001) *Legacy interaction: PF3, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-002 (formatting)

**Business need (APPA-C01-N-01):** The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed.

**As built today:** When the account update screen is shown on first entry, including after a completed or failed update resets it, or before an account's details have been retrieved, the system shall show the information message 'Enter or update id of account to update'.

#### Acceptance criteria

1. When the account update screen is shown on first entry, including after a completed or failed update resets it, or before an account's details have been retrieved, the system shall show the information message 'Enter or update id of account to update'. (rules APPA-BR-002, APPA-BR-003)
2. GIVEN Entry: first time from the menu WHEN the Account Update screen processes these inputs THEN Message 'Enter or update id of account to update' is shown (APPA-C01-AC-02; APPA-BR-002) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Entry: from the main menu, option 2 WHEN the Account Update screen processes these inputs THEN Screen shows 'Enter or update id of account to update' (APPA-C01-AC-03; APPA-BR-003) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account details: not yet retrieved; Key pressed: Enter WHEN the Account Update screen processes these inputs THEN Screen shows 'Enter or update id of account to update' (APPA-C01-AC-04; APPA-BR-003) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-003 (design note)

**Business need (APPA-C01-N-02):** The system shall, until an account has been found, take only the account number from the operator, treating an account number entered as '*' or left blank as not supplied.

**As built today:** When the operator submits the account update screen with the account number entered as '*' or left blank, the system shall treat the account number as not supplied, and otherwise take the entered number as the account to look up.

#### Acceptance criteria

1. When the operator submits the account update screen with the account number entered as '*' or left blank, the system shall treat the account number as not supplied, and otherwise take the entered number as the account to look up. (rules APPA-BR-004)
2. GIVEN Account number entered: '*' WHEN the account update screen processes these inputs THEN The account number is treated as not supplied (the later account check reports it). (APPA-C01-AC-05; APPA-BR-004)

### Requirement 4: APPA-REQ-F-004 (design note)

**Business need (APPA-C01-N-02):** The system shall, until an account has been found, take only the account number from the operator, treating an account number entered as '*' or left blank as not supplied.

**As built today:** While account details have not yet been fetched, the system shall read only the account number and ignore every other field on the screen.

#### Acceptance criteria

1. While account details have not yet been fetched, the system shall read only the account number and ignore every other field on the screen. (rules APPA-BR-005)
2. GIVEN No account details have been fetched yet and the operator has typed account number 00000000001 and also typed values into other fields (for example a first name and a credit limit) WHEN the operator submits the account update screen THEN only the account number 00000000001 is read and used; the values typed into every other field are ignored and not staged as changes (APPA-C01-AC-07; APPA-BR-005)

### Requirement 5: APPA-REQ-F-005 (formatting)

**Business need (APPA-C01-N-01):** The system shall start every account update with an empty search form that holds no account from an earlier session, prompting 'Enter or update id of account to update' until an account's details have been retrieved, including after an update has completed or failed.

**As built today:** When the screen is sent on a first entry into the program, the system shall not fill the account number or account fields from saved data.

#### Acceptance criteria

1. When the screen is sent on a first entry into the program, the system shall not fill the account number or account fields from saved data. (rules APPA-BR-006)
2. GIVEN Arrival: from main menu WHEN the account update screen processes these inputs THEN The screen is sent without prefilled account values. (APPA-C01-AC-06; APPA-BR-006)
