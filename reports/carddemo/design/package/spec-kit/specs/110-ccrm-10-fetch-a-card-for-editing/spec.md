# Feature specification: Fetch a card for editing

**Feature:** CCRM-C10 · Credit Card Record Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C10)

As a staff member, I want to bring up a card's details by account and card number, so that I can review and edit the card's information.

Fetches a card's current details for editing once valid account and card numbers are given, and lets staff reload them to throw away unsaved edits. It must always show what is stored, and stop rather than carry on if the update is in a state it does not recognise.

**Acceptance scenarios:**

1. **Given** Account number: 00000000011; Card number: 4111111111111111; Card on file: yes, **when** the card update screen processes these inputs, **then** Card details are shown with 'Details of selected card shown above' (CCRM-C10-AC-01)
2. **Given** Screen state: details shown with unsaved edits; Key: PF12, **when** the card update screen processes these inputs, **then** The card is read again and the stored values replace the edits (CCRM-C10-AC-02)
3. **Given** Update state: unrecognised value, **when** the card update screen processes these inputs, **then** Abend '0001' 'UNEXPECTED DATA SCENARIO' (CCRM-C10-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C10-N-01**: The system shall show a card's stored details for editing once valid account and card numbers are given, and on reload read them again, discarding unsaved edits. (restates CCRM-REQ-F-108, CCRM-REQ-F-109)
- **CCRM-C10-N-02**: The system shall stop the card update with 'UNEXPECTED DATA SCENARIO' (code '0001') if it reaches a state it does not recognise. (restates CCRM-REQ-F-110)

## Requirements

### Functional requirements

- **CCRM-REQ-F-108** (business rule): The system shall show a card's stored details for editing once valid account and card numbers are given, and on reload read them again, discarding unsaved edits. *As built today:* When the card details have not yet been fetched and the account and card numbers are valid, the system shall read the card and, if it is found, show its details for editing (state 'S'). Rules: CCRM-BR-121.
- **CCRM-REQ-F-109** (business rule): The system shall show a card's stored details for editing once valid account and card numbers are given, and on reload read them again, discarding unsaved edits. *As built today:* When the user presses PF12 after card details were shown and the account and card numbers are valid, the system shall read the card again and show its details for editing (state 'S'), discarding any unsaved edits. Rules: CCRM-BR-121.
- **CCRM-REQ-F-110** (error handling): The system shall stop the card update with 'UNEXPECTED DATA SCENARIO' (code '0001') if it reaches a state it does not recognise. *As built today:* If the update state matches none of the expected cases, then the system shall abend with code '0001' and message 'UNEXPECTED DATA SCENARIO'. Rules: CCRM-BR-122.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-121 | Fetch card when search keys valid | business rule | WHEN the card details have not yet been fetched, or the user presses PF12 after details were shown, and the account and card numbers are valid, THE card update screen SHALL read the card and, if it is found, show its details for editing (state 'S'); PF12 thereby discards unsaved edits. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |
| CCRM-BR-122 | Card update screen lifecycle (fetch, edit, validate, confirm, commit) | error handling | WHEN the update state matches none of the expected cases, THE card update screen SHALL abend with code '0001' and message 'UNEXPECTED DATA SCENARIO'. | high | app/cbl/COCRDUPC.cbl:948-1027, app/cbl/COCRDUPC.cbl:641-714, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:429-476 |

### Key entities

- CSMSG02Y (file record)
- CVACT02Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVCRD01Y (working storage)
- CVCUS01Y (working storage)

### Needs clarification

- SME-119: Is the card update flow (fetch, edit, validate, confirm with PF5, save, and the check that no one else changed the record in the meantime) correctly described by its rule, and is it top priority (P0)? (Mainframe application SME) On CCRM-BR-122.
- DEF-059: Is this intended? In 9200 the lock-failure message and outcome are set only when no message is already pending. If the user changed the fields back to the fetched values while in state 'N' and pressed PF5 ('No change detected...' is pending) and the lock then fails, the outcome falls to the default and is reported as 'Changes committed to database'. The 'C' branch of 2000-DECIDE-ACTION is also dead code. (Subject-matter expert) On CCRM-BR-121, CCRM-BR-122.

### Decision table gaps

None.
