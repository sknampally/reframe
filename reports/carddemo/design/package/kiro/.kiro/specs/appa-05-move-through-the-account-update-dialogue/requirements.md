# Requirements: Move through the account update dialogue (APPA-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Drives the account update as a sequence of steps — find, review, change, confirm, saved — so each operator action moves the update to the right next step and the screen shows the right values for it. It must never mix up what is on file with what the operator typed: stored values while reviewing, the operator's own entries once changes are in progress.

**User story:** As a staff operator, I want each key I press to take me to the right next step and the screen to show the right values, so that I can see what is on file and what I have entered as I work through an update.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C05-N-01**: The system shall treat each operator action on the account update screen as the next step of the same update, checking the entries and showing the result, and shall treat any action not available at that step as a plain submit. (restates APPA-REQ-F-030, APPA-REQ-F-031)
- **APPA-C05-N-02**: The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed. (restates APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034)

## Requirements

### Requirement 1: APPA-REQ-F-030 (design note)

**Business need (APPA-C05-N-01):** The system shall treat each operator action on the account update screen as the next step of the same update, checking the entries and showing the result, and shall treat any action not available at that step as a plain submit.

**As built today:** When the operator presses a key other than PF3, the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), the system shall read and check the operator's entries, decide the next update step, and redisplay the account update screen.

#### Acceptance criteria

1. When the operator presses a key other than PF3, the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), the system shall read and check the operator's entries, decide the next update step, and redisplay the account update screen. (rules APPA-BR-053, APPA-BR-054, APPA-BR-055)
2. GIVEN Key: Enter; Change status: 'S' (details shown) WHEN the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), THE account update program processes these inputs THEN Entries are read and checked, the next step is decided and the screen is sent again. (APPA-C05-AC-01; APPA-BR-053) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key: PF3 WHEN the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), THE account update program processes these inputs THEN Not this path: the program returns to the calling program or main menu. (APPA-C05-AC-02; APPA-BR-053) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Key pressed: Enter; Account details: already shown WHEN the Account Update Dialogue processes these inputs THEN Inputs are checked, the next step is decided and the screen is shown again (APPA-C05-AC-03; APPA-BR-054) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
5. GIVEN Key pressed: Enter; Update status: 'S' (details shown) WHEN the session is not a first entry still needing an account number, and no save has just completed ('C') or failed ('L', 'F'), THE Account Update Request Router processes these inputs THEN Screen input is received and checked (APPA-C05-AC-04; APPA-BR-055) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-031 (design note)

**Business need (APPA-C05-N-01):** The system shall treat each operator action on the account update screen as the next step of the same update, checking the entries and showing the result, and shall treat any action not available at that step as a plain submit.

**As built today:** When the operator presses a key that is not valid at that point (anything other than Enter, PF3, PF5 while changes await confirmation, or PF12 once details are fetched), the system shall treat it as Enter.

#### Acceptance criteria

1. When the operator presses a key that is not valid at that point (anything other than Enter, PF3, PF5 while changes await confirmation, or PF12 once details are fetched), the system shall treat it as Enter. (rules APPA-BR-056, APPA-BR-057)
2. GIVEN Key: PF7; Change status: 'S' WHEN the account update program processes these inputs THEN Handled as Enter: entries are read and checked again. (APPA-C05-AC-05; APPA-BR-056) *Legacy interaction: Enter, PF3, PF5, PF12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key pressed: PF7 WHEN the Account Update Request Router processes these inputs THEN Handled as Enter (APPA-C05-AC-06; APPA-BR-057) *Legacy interaction: Enter, PF3, PF5, PF12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-032 (formatting)

**Business need (APPA-C05-N-02):** The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed.

**As built today:** When the account update screen is redisplayed and no account details have been fetched or the account number is zero, the system shall show the account fields blank.

#### Acceptance criteria

1. When the account update screen is redisplayed and no account details have been fetched or the account number is zero, the system shall show the account fields blank. (rules APPA-BR-058)
2. GIVEN Details fetched: No WHEN the account update screen processes these inputs THEN All account and customer fields are shown blank. (APPA-C05-AC-07; APPA-BR-058)

### Requirement 4: APPA-REQ-F-033 (formatting)

**Business need (APPA-C05-N-02):** The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed.

**As built today:** When the account update screen is redisplayed with details shown (status 'S') or any status other than a change status, the system shall show the values as stored on file.

#### Acceptance criteria

1. When the account update screen is redisplayed with details shown (status 'S') or any status other than a change status, the system shall show the values as stored on file. (rules APPA-BR-059)
2. GIVEN Change status: 'S' WHEN the account update screen processes these inputs THEN The account's stored values are shown. (APPA-C05-AC-08; APPA-BR-059)

### Requirement 5: APPA-REQ-F-034 (formatting)

**Business need (APPA-C05-N-02):** The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed.

**As built today:** When the account update screen is redisplayed after changes were entered or processed (status 'E', 'N', 'C', 'L' or 'F'), the system shall show the operator's new values, with valid amounts formatted as currency and invalid amounts shown as typed.

#### Acceptance criteria

1. When the account update screen is redisplayed after changes were entered or processed (status 'E', 'N', 'C', 'L' or 'F'), the system shall show the operator's new values, with valid amounts formatted as currency and invalid amounts shown as typed. (rules APPA-BR-060)
2. GIVEN Change status: 'E'; Current balance entered: '12A' WHEN the account update screen processes these inputs THEN The balance field shows '12A' as typed. (APPA-C05-AC-09; APPA-BR-060)
