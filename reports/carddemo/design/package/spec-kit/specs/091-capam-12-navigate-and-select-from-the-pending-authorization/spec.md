# Feature specification: Navigate and select from the pending authorization list

**Feature:** CAPAM-C12 · Card Authorization and Pending Authorization Management · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CAPAM-C12)

As a customer service operator, I want to use function keys and a selection code on the summary screen, so that I can open an authorization's details or leave to the main menu.

Lets the customer service operator search for an account, page the list, open the details of one listed authorization by selecting it with 'S', or go back to the main menu from the Pending authorizations screen. Only a valid selection on a listed authorization may open Authorization details. Any other selection must be rejected with a clear message.

**Acceptance scenarios:**

1. **Given** Account number: 00000000001; Row 2 selection: X; Row 4 selection: S, **when** the Pending Authorization Summary processes these inputs, **then** Only row 2 is used (code 'X', row 2's key); row 4 is ignored (CAPAM-C12-AC-01)
2. **Given** Account number: 00000000001; All row selections: (blank), **when** the Pending Authorization Summary processes these inputs, **then** No authorization is selected and the list for account 00000000001 is shown again (CAPAM-C12-AC-02)
3. **Given** Row 2 selection: X, **when** the Pending Authorization Summary processes these inputs, **then** 'Invalid selection. Valid value is S' is shown and the list is displayed again (CAPAM-C12-AC-03)
4. **Given** the operator is on Pending authorizations for account 00000000001, **when** the operator selects Exit, **then** the main menu opens, Pending authorizations is recorded as the screen the operator came from, and the screen's context is reset to 0 (CAPAM-C12-AC-04)
5. **Given** the operator has typed account 00000000001 on Pending authorizations, **when** the operator selects Search, **then** the account and any selection are validated and the screen is shown again with 00000000001 in the Account ID (CAPAM-C12-AC-05)
6. **Given** the operator has typed an invalid Account ID 'ABC', **when** the operator selects Search, **then** the screen is shown again with the Account ID blank (CAPAM-C12-AC-06)
7. **Given** the list is on page 2 of an account's pending authorizations, **when** the operator selects Previous, and later Next, **then** Previous shows page 1 and Next shows page 2 again (CAPAM-C12-AC-07)
8. **Given** the operator is on Pending authorizations, **when** the operator triggers an action other than Search, Exit, Previous or Next, **then** an error is flagged, the screen shows 'Invalid key pressed. Please see below...' and the focus is on the account number (CAPAM-C12-AC-08)
9. **Given** valid account 00000000001 with authorizations listed, and the operator has entered 's' against the second row, **when** the operator selects Search, **then** Authorization details opens for the second row's authorization, as a first entry, with Pending authorizations recorded as the caller (CAPAM-C12-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C12-N-01**: The system shall let the operator leave the pending authorizations screen for the main menu, clearing the screen's context. (restates CAPAM-REQ-F-099)
- **CAPAM-C12-N-02**: The system shall let the operator search for an account, which validates the account and any selection, and move to the previous or next page. Any other action shall be rejected with 'Invalid key pressed. Please see below...' and the focus on the account number. (restates CAPAM-REQ-F-100, CAPAM-REQ-F-101)
- **CAPAM-C12-N-03**: The system shall open Authorization details for the first listed authorization the operator marks with 'S' or 's', and for a numeric account remember that account for the session. (restates CAPAM-REQ-F-102, CAPAM-REQ-F-103)
- **CAPAM-C12-N-04**: The system shall reject any selection value other than 'S' or 's' with 'Invalid selection. Valid value is S' and show the account's authorization list again. (restates CAPAM-REQ-F-104)

## Requirements

### Functional requirements

- **CAPAM-REQ-F-099** (legacy interaction): The system shall let the operator leave the pending authorizations screen for the main menu, clearing the screen's context. *As built today:* When the operator presses PF3 on the pending authorization summary screen, the system shall transfer to the main menu, recording transaction 'CPVS' and program 'COPAUS0C' as where it came from and resetting the context to 0. Rules: CAPAM-BR-106.
- **CAPAM-REQ-F-100** (legacy interaction): The system shall let the operator search for an account, which validates the account and any selection, and move to the previous or next page. Any other action shall be rejected with 'Invalid key pressed. Please see below...' and the focus on the account number. *As built today:* When the operator presses Enter, the system shall validate the account and any selection and redisplay with the account number shown (blank if invalid), and PF7 shall show the previous page and PF8 the next page. Rules: CAPAM-BR-107.
- **CAPAM-REQ-F-101** (legacy interaction): The system shall let the operator search for an account, which validates the account and any selection, and move to the previous or next page. Any other action shall be rejected with 'Invalid key pressed. Please see below...' and the focus on the account number. *As built today:* If the operator presses a key other than Enter, PF3, PF7 or PF8 on the pending authorization list, then the system shall flag an error and redisplay with the message 'Invalid key pressed. Please see below...' and the cursor on the account number. Rules: CAPAM-BR-108, CAPAM-BR-109.
- **CAPAM-REQ-F-102** (business rule): The system shall open Authorization details for the first listed authorization the operator marks with 'S' or 's', and for a numeric account remember that account for the session. *As built today:* When the operator presses Enter with a numeric account number, the system shall remember that account for the session and take the selection code and authorization key from the first of the five list rows (top to bottom) that has an entry, clearing the selection if no row has an entry. Rules: CAPAM-BR-110.
- **CAPAM-REQ-F-103** (legacy interaction): The system shall open Authorization details for the first listed authorization the operator marks with 'S' or 's', and for a numeric account remember that account for the session. *As built today:* When the selection code is 'S' or 's' with a valid account and the selected row has an authorization key, the system shall open the authorization detail screen for that authorization, recording COPAUS0C, transaction CPVS, as the caller and marking the detail screen as being entered for the first time. Rules: CAPAM-BR-111, CAPAM-BR-112.
- **CAPAM-REQ-F-104** (business rule): The system shall reject any selection value other than 'S' or 's' with 'Invalid selection. Valid value is S' and show the account's authorization list again. *As built today:* If the selection code is anything other than 'S' or 's', then the system shall show the message 'Invalid selection. Valid value is S' and display the account's authorization list again. Rules: CAPAM-BR-113, CAPAM-BR-112.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-106 | Route operator key on re-entry | legacy interaction | WHEN the operator presses PF3 on the pending authorization summary screen, THE screen SHALL transfer to the main menu (COMEN01C), recording transaction 'CPVS' and program 'COPAUS0C' as where it came from and resetting the context to 0. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:285-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677 |
| CAPAM-BR-107 | Route operator key on re-entry | legacy interaction | WHEN the operator presses Enter, THE pending authorization summary screen SHALL validate the account and any selection, redisplay with the account number shown (blank if invalid); PF7 SHALL show the previous page and PF8 the next page. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:285-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677 |
| CAPAM-BR-108 | Reject unsupported function key | legacy interaction | WHEN the operator presses a key other than Enter, PF3, PF7 or PF8 on the pending authorization list, THE Authorization Summary screen SHALL redisplay with the message 'Invalid key pressed. Please see below...' and the cursor on the account number. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:245-250, app/cpy/CSMSG01Y.cpy:20-21 |
| CAPAM-BR-109 | Route operator key on re-entry | legacy interaction | WHEN the operator presses any key other than Enter, PF3, PF7 or PF8, THE pending authorization summary screen SHALL flag an error and show 'Invalid key pressed. Please see below...'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:285-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677 |
| CAPAM-BR-110 | Capture account and selected authorization row | business rule | WHEN the operator presses Enter with a numeric account number, THE Pending Authorization Summary SHALL remember that account for the session and take the selection code and authorization key from the first of the five list rows (top to bottom) that has an entry; if no row has an entry, it SHALL clear the selection. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:282-309, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:310-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36 |
| CAPAM-BR-111 | Open selected authorization details | legacy interaction | WHEN the selection code is 'S' or 's' and the selected row has an authorization key, THE Pending Authorization Summary SHALL open the authorization detail screen (COPAUS1C) for that authorization, recording itself (COPAUS0C, transaction CPVS) as the caller and marking the detail screen as being entered for the first time. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:282-309, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:310-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36 |
| CAPAM-BR-112 | Route operator key on re-entry | legacy interaction | WHEN the operator enters 'S' or 's' against a listed authorization and presses Enter with a valid account, THE pending authorization summary screen SHALL transfer to the authorization detail screen (COPAUS1C) for that authorization; any other selection value SHALL show 'Invalid selection. Valid value is S'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:285-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677 |
| CAPAM-BR-113 | Reject invalid selection code | business rule | WHEN the selection code is anything other than 'S' or 's', THE Pending Authorization Summary SHALL show the message 'Invalid selection. Valid value is S' and display the account's authorization list again. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:282-309, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:310-332, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CIPAUDTY (working storage)
- CIPAUSMY (working storage)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSMSG02Y (working storage)
- CVACT02Y (working storage)

### Needs clarification

- SME-143: On the pending-authorization list screen, where should PF3 take the user, and what information should be passed along? (Business analyst) On CAPAM-BR-108, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-113, CAPAM-BR-112.
- SME-144: When the user selects an authorization with 'S' on the pending-authorization list, which function should open, and what should it display? (Business analyst) On CAPAM-BR-108, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-113, CAPAM-BR-112.
- SME-145: On the pending-authorization list, when the account cannot be found in the card cross-reference, account or customer file, should the screen still list the pending authorizations, or stop with the not-found message? (Fraud operations lead) On CAPAM-BR-108, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-113, CAPAM-BR-112.
- SME-146: On the pending-authorization list, after a full page is shown the system reads one record ahead. How should that read decide whether a 'next page' is available? (Technical lead) On CAPAM-BR-108, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-113, CAPAM-BR-112.
- SME-147: Before reading the authorization summary, the list screen checks it can access the authorization database. What should happen if that check fails? (Technical lead) On CAPAM-BR-108, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-113, CAPAM-BR-112.

### Decision table gaps

- Authorization row selection on Enter: No rule says what happens when 'S' is entered but the selected row holds no authorization key.
