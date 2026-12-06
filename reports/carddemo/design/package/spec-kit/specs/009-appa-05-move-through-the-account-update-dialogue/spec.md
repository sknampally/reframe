# Feature specification: Move through the account update dialogue

**Feature:** APPA-C05 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C05)

As a staff operator, I want each key I press to take me to the right next step and the screen to show the right values, so that I can see what is on file and what I have entered as I work through an update.

Drives the account update as a sequence of steps — find, review, change, confirm, saved — so each operator action moves the update to the right next step and the screen shows the right values for it. It must never mix up what is on file with what the operator typed: stored values while reviewing, the operator's own entries once changes are in progress.

**Acceptance scenarios:**

1. **Given** Key: Enter; Change status: 'S' (details shown), **when** the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), THE account update program processes these inputs, **then** Entries are read and checked, the next step is decided and the screen is sent again. (APPA-C05-AC-01)
2. **Given** Key: PF3, **when** the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), THE account update program processes these inputs, **then** Not this path: the program returns to the calling program or main menu. (APPA-C05-AC-02)
3. **Given** Key pressed: Enter; Account details: already shown, **when** the Account Update Dialogue processes these inputs, **then** Inputs are checked, the next step is decided and the screen is shown again (APPA-C05-AC-03)
4. **Given** Key pressed: Enter; Update status: 'S' (details shown), **when** the session is not a first entry still needing an account number, and no save has just completed ('C') or failed ('L', 'F'), THE Account Update Request Router processes these inputs, **then** Screen input is received and checked (APPA-C05-AC-04)
5. **Given** Key: PF7; Change status: 'S', **when** the account update program processes these inputs, **then** Handled as Enter: entries are read and checked again. (APPA-C05-AC-05)
6. **Given** Key pressed: PF7, **when** the Account Update Request Router processes these inputs, **then** Handled as Enter (APPA-C05-AC-06)
7. **Given** Details fetched: No, **when** the account update screen processes these inputs, **then** All account and customer fields are shown blank. (APPA-C05-AC-07)
8. **Given** Change status: 'S', **when** the account update screen processes these inputs, **then** The account's stored values are shown. (APPA-C05-AC-08)
9. **Given** Change status: 'E'; Current balance entered: '12A', **when** the account update screen processes these inputs, **then** The balance field shows '12A' as typed. (APPA-C05-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C05-N-01**: The system shall treat each operator action on the account update screen as the next step of the same update, checking the entries and showing the result, and shall treat any action not available at that step as a plain submit. (restates APPA-REQ-F-030, APPA-REQ-F-031)
- **APPA-C05-N-02**: The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed. (restates APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034)

## Requirements

### Functional requirements

- **APPA-REQ-F-030** (design note): The system shall treat each operator action on the account update screen as the next step of the same update, checking the entries and showing the result, and shall treat any action not available at that step as a plain submit. *As built today:* When the operator presses a key other than PF3, the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), the system shall read and check the operator's entries, decide the next update step, and redisplay the account update screen. Rules: APPA-BR-053, APPA-BR-054, APPA-BR-055.
- **APPA-REQ-F-031** (design note): The system shall treat each operator action on the account update screen as the next step of the same update, checking the entries and showing the result, and shall treat any action not available at that step as a plain submit. *As built today:* When the operator presses a key that is not valid at that point (anything other than Enter, PF3, PF5 while changes await confirmation, or PF12 once details are fetched), the system shall treat it as Enter. Rules: APPA-BR-056, APPA-BR-057.
- **APPA-REQ-F-032** (formatting): The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed. *As built today:* When the account update screen is redisplayed and no account details have been fetched or the account number is zero, the system shall show the account fields blank. Rules: APPA-BR-058.
- **APPA-REQ-F-033** (formatting): The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed. *As built today:* When the account update screen is redisplayed with details shown (status 'S') or any status other than a change status, the system shall show the values as stored on file. Rules: APPA-BR-059.
- **APPA-REQ-F-034** (formatting): The system shall show the account fields blank before an account is found, the values on file while the operator reviews them, and the operator's own entries once changes have been entered or processed, with valid amounts formatted as currency and invalid amounts shown as typed. *As built today:* When the account update screen is redisplayed after changes were entered or processed (status 'E', 'N', 'C', 'L' or 'F'), the system shall show the operator's new values, with valid amounts formatted as currency and invalid amounts shown as typed. Rules: APPA-BR-060.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-053 | Route ongoing update to input processing | design note | WHEN the operator presses a key other than PF3, the screen is not a first entry awaiting an account number, and no update has just completed or failed (change status not 'C', 'L' or 'F'), THE account update program SHALL read and check the operator's entries, decide the next update step, and redisplay the screen. | medium | app/cbl/COACTUPC.cbl:905-916, app/cbl/COACTUPC.cbl:921-1004, app/cbl/COACTUPC.cbl:659-666 |
| APPA-BR-054 | Process input, decide action, redisplay | design note | WHEN the operator has not pressed PF3, this is not a first entry needing an account number, and no save has just completed or failed, THE Account Update Dialogue SHALL process the screen input, decide the next step and show the account update screen again. | medium | app/cbl/COACTUPC.cbl:921-1004 |
| APPA-BR-055 | Route to input processing by default | design note | WHEN the key is not PF3, the session is not a first entry still needing an account number, and no save has just completed ('C') or failed ('L', 'F'), THE Account Update Request Router SHALL receive the operator's screen input and then check the entered account and customer data. | medium | app/cbl/COACTUPC.cbl:903-914, app/cbl/COACTUPC.cbl:921-1004, app/cbl/COACTUPC.cbl:1024-1028, app/cbl/COACTUPC.cbl:654-668 |
| APPA-BR-056 | Route ongoing update to input processing | design note | WHEN the operator presses a key that is not valid at that point (anything other than Enter, PF3, PF5 while changes await confirmation, or PF12 once details are fetched), THE account update program SHALL treat it as Enter. | medium | app/cbl/COACTUPC.cbl:905-916, app/cbl/COACTUPC.cbl:921-1004, app/cbl/COACTUPC.cbl:659-666 |
| APPA-BR-057 | Route to input processing by default | design note | WHEN the operator presses a key other than Enter, PF3, PF5 while changes await confirmation, or PF12 after details are shown, THE Account Update Request Router SHALL treat it as Enter. | medium | app/cbl/COACTUPC.cbl:903-914, app/cbl/COACTUPC.cbl:921-1004, app/cbl/COACTUPC.cbl:1024-1028, app/cbl/COACTUPC.cbl:654-668 |
| APPA-BR-058 | Choose which account values to display | formatting | WHEN the account update screen is redisplayed and no account details have been fetched or the account number is zero, THE account update screen SHALL show the account fields blank. | medium | app/cbl/COACTUPC.cbl:2649-2653, app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:656-666, app/cbl/COACTUPC.cbl:2890-2895 |
| APPA-BR-059 | Choose which account values to display | formatting | WHEN the account update screen is redisplayed with details shown (status 'S') or any status other than a change status, THE account update screen SHALL show the values as stored on file. | medium | app/cbl/COACTUPC.cbl:2649-2653, app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:656-666, app/cbl/COACTUPC.cbl:2890-2895 |
| APPA-BR-060 | Choose which account values to display | formatting | WHEN the account update screen is redisplayed after changes were entered or processed (status 'E', 'N', 'C', 'L' or 'F'), THE account update screen SHALL show the operator's new values, with valid amounts formatted as currency and invalid amounts shown as typed. | medium | app/cbl/COACTUPC.cbl:2649-2653, app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:656-666, app/cbl/COACTUPC.cbl:2890-2895 |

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

- SME-062: When the account update screen cannot find the customer record for an account, should it stop retrieving details and block the operator from editing that account? (Business analyst, account servicing) On APPA-BR-060.
- SME-063: When an account update is saved, the account record is written first and then the customer record. If the customer write fails, must the account change be undone too, so that both are saved together or neither is? (Solution architect) On APPA-BR-060.
- SME-064: Which state and ZIP-code prefix combinations are valid (for example 'CA90', 'NY10'), what is the full list, and who maintains it? (Data governance) On APPA-BR-060.
- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-060.
- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-060.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-060.
- SME-068: On the account update screen, the error message says the account number must be an 11-digit non-zero number, but only blank, non-numeric and zero values are rejected. Should exactly 11 digits be required? (Business analyst, account servicing) On APPA-BR-060.

### Decision table gaps

- Where a key press is routed: No rule says what happens when the operator presses PF3 (e.g. where control returns to).
