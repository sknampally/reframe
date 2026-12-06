# View authorization details and mark fraud (CAPAM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk medium

## Introduction

Customer service operators open one pending authorization from the list of an account's pending authorizations, see whether it was approved or declined and its fraud status, and mark it as fraud or remove the mark. It must never show the wrong approved/declined result or the wrong fraud status, and a fraud change must apply only to the authorization the operator selected.

**User story:** As a customer service operator, I want to view a selected authorization's details and mark or unmark it as fraud, so that suspected fraudulent authorizations are flagged.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C13-N-01**: The system shall show each authorization as approved ('A', in green) when its response code is '00' and as declined ('D', in red) for any other response code. (restates CAPAM-REQ-F-105)
- **CAPAM-C13-N-02**: The system shall show an authorization's fraud status with its fraud report date when it is confirmed fraud ('F') or fraud removed ('R'), and '-' when it has no fraud status. (restates CAPAM-REQ-F-106)
- **CAPAM-C13-N-03**: The system shall let the operator switch the selected authorization's fraud status, so that confirmed fraud ('F') becomes removed ('R') and anything else becomes confirmed fraud ('F'), and then show the authorization again. (restates CAPAM-REQ-F-107)
- **CAPAM-C13-N-04**: The system shall let the operator go back from the authorization details to the pending authorizations list, and shall show that list when the details are opened without a selected authorization. (restates CAPAM-REQ-F-108)
- **CAPAM-C13-N-05**: The system shall let the operator refresh the selected authorization so that the screen shows its current stored details. (restates CAPAM-REQ-F-109)
- **CAPAM-C13-N-06**: The system shall answer an action it does not support on the authorization details by showing the selected authorization again with the message 'Invalid key pressed. Please see below...'. (restates CAPAM-REQ-F-110)

## Requirements

### Requirement 1: CAPAM-REQ-F-105 (formatting)

**Business need (CAPAM-C13-N-01):** The system shall show each authorization as approved ('A', in green) when its response code is '00' and as declined ('D', in red) for any other response code.

**As built today:** When an authorization is displayed, the system shall show 'A' in green for response code '00', and 'D' in red for any other response code.

#### Acceptance criteria

1. When an authorization is displayed, the system shall show 'A' in green for response code '00', and 'D' in red for any other response code. (rules CAPAM-BR-114)
2. GIVEN PA-AUTH-RESP-CODE: '00' WHEN the Authorization Detail Display processes these inputs THEN The response field shows 'A' in green (CAPAM-C13-AC-01; CAPAM-BR-114)
3. GIVEN PA-AUTH-RESP-CODE: '05' WHEN the Authorization Detail Display processes these inputs THEN The response field shows 'D' in red (CAPAM-C13-AC-02; CAPAM-BR-114)

### Requirement 2: CAPAM-REQ-F-106 (formatting)

**Business need (CAPAM-C13-N-02):** The system shall show an authorization's fraud status with its fraud report date when it is confirmed fraud ('F') or fraud removed ('R'), and '-' when it has no fraud status.

**As built today:** When an authorization is displayed, the system shall show the fraud indicator with the fraud report date when the indicator is 'F' or 'R', and otherwise show '-'.

#### Acceptance criteria

1. When an authorization is displayed, the system shall show the fraud indicator with the fraud report date when the indicator is 'F' or 'R', and otherwise show '-'. (rules CAPAM-BR-115)
2. GIVEN PA-AUTH-FRAUD: space (never flagged) WHEN the Authorization Detail Display processes these inputs THEN The fraud field shows '-' (CAPAM-C13-AC-03; CAPAM-BR-115)

### Requirement 3: CAPAM-REQ-F-107 (legacy interaction)

**Business need (CAPAM-C13-N-03):** The system shall let the operator switch the selected authorization's fraud status, so that confirmed fraud ('F') becomes removed ('R') and anything else becomes confirmed fraud ('F'), and then show the authorization again.

**As built today:** When the user presses PF5 on the authorization detail screen, the system shall switch the selected authorization's fraud status (a confirmed fraud 'F' becomes removed 'R'; anything else becomes confirmed 'F') and redisplay the authorization.

#### Acceptance criteria

1. When the user presses PF5 on the authorization detail screen, the system shall switch the selected authorization's fraud status (a confirmed fraud 'F' becomes removed 'R'; anything else becomes confirmed 'F') and redisplay the authorization. (rules CAPAM-BR-116)
2. GIVEN The Authorization details screen shows a selected authorization whose fraud status is 'F' WHEN The operator chooses the Mark/Unmark fraud action THEN The authorization's fraud status becomes 'R' and the same authorization is shown again with status 'R' (CAPAM-C13-AC-04; CAPAM-BR-116)
3. GIVEN The Authorization details screen shows a selected authorization whose fraud status is blank or 'R' WHEN The operator chooses the Mark/Unmark fraud action THEN The authorization's fraud status becomes 'F' and the same authorization is shown again with status 'F' (CAPAM-C13-AC-05; CAPAM-BR-116)

### Requirement 4: CAPAM-REQ-F-108 (legacy interaction)

**Business need (CAPAM-C13-N-04):** The system shall let the operator go back from the authorization details to the pending authorizations list, and shall show that list when the details are opened without a selected authorization.

**As built today:** When the user presses PF3 on the authorization detail screen, or the program starts with no data passed to it, the system shall return to the pending authorization summary.

#### Acceptance criteria

1. When the user presses PF3 on the authorization detail screen, or the program starts with no data passed to it, the system shall return to the pending authorization summary. (rules CAPAM-BR-117)
2. GIVEN The Authorization details screen shows a selected authorization WHEN The operator chooses Back THEN The Pending authorizations screen is shown (CAPAM-C13-AC-06; CAPAM-BR-117)
3. GIVEN No account or authorization has been selected WHEN The Authorization details screen is opened directly THEN The Pending authorizations screen is shown instead (CAPAM-C13-AC-07; CAPAM-BR-117)

### Requirement 5: CAPAM-REQ-F-109 (legacy interaction)

**Business need (CAPAM-C13-N-05):** The system shall let the operator refresh the selected authorization so that the screen shows its current stored details.

**As built today:** When the user presses Enter on the authorization detail screen, the system shall re-read and redisplay the selected authorization.

#### Acceptance criteria

1. When the user presses Enter on the authorization detail screen, the system shall re-read and redisplay the selected authorization. (rules CAPAM-BR-118)
2. GIVEN The Authorization details screen shows a selected authorization, and its stored details have changed since they were shown WHEN The operator chooses Refresh THEN The selected authorization is read again and the screen shows its current stored details (CAPAM-C13-AC-08; CAPAM-BR-118)

### Requirement 6: CAPAM-REQ-F-110 (legacy interaction)

**Business need (CAPAM-C13-N-06):** The system shall answer an action it does not support on the authorization details by showing the selected authorization again with the message 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses a key other than Enter, PF3, PF5 or PF8 on the authorization detail screen, then the system shall reload the selected authorization and redisplay it with the message 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If the user presses a key other than Enter, PF3, PF5 or PF8 on the authorization detail screen, then the system shall reload the selected authorization and redisplay it with the message 'Invalid key pressed. Please see below...'. (rules CAPAM-BR-119, CAPAM-BR-120)
2. GIVEN The Authorization details screen shows a selected authorization WHEN A request arrives for an action other than Refresh, Back, Mark/Unmark fraud or Next THEN The selected authorization is loaded again and shown with the message 'Invalid key pressed. Please see below...' (CAPAM-C13-AC-09; CAPAM-BR-119, CAPAM-BR-120)

## Screens and components

### Authorization details (S-AUTH-DETAIL)

Review one pending authorization (card, amount, response and reason, merchant, fraud status), mark or unmark it as fraud, and step to the account's next authorization.

Prototype: `ui-reference/index.html#/S-AUTH-DETAIL`. Replaces the legacy screens COPAU1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Response | display | Approved (green) or Declined (red), in words as well as colour |  |  |  |
| Fraud status | display | Fraud confirmed / Fraud removed with the report date; blank when never marked |  |  | CAPAM-REQ-F-106 |
| Mark as fraud / Remove fraud mark | button | Label follows the current status; asks to confirm first |  |  | CAPAM-REQ-F-107 |
| Refresh | button |  |  |  | CAPAM-REQ-F-109 |
| Back to pending authorizations | link |  |  | S-PENDING-AUTHS | CAPAM-REQ-F-108 |
| Page message | message | Errors and notices saying what to fix | Only the shortcuts shown act; any other key reloads the selected authorization and says 'Invalid key pressed. Please see below...'. |  | CAPAM-REQ-F-110 |

Also in its journeys, with nothing of this capability: Pending authorizations (S-PENDING-AUTHS).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CAPAM-BR-116 Route fraud key request on re-entry: session plumbing.
- CAPAM-BR-117 Route fraud key request on re-entry: an exit key, session plumbing.
- CAPAM-BR-118 Route fraud key request on re-entry: session plumbing.
- CAPAM-BR-119 Reject unrecognized key with message: an unsupported key, a paging key.
- CAPAM-BR-120 Route fraud key request on re-entry: an unsupported key, a paging key, session plumbing.

## Data models

- CIPAUDTY (working storage of COPAUS1C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS1C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS1C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS1C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS1C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-114 | Classify authorization as approved or declined | formatting | WHEN the authorization response code (`PA-AUTH-RESP-CODE`) is `'00'`, or it is any other value, THE Authorization Detail Display SHALL show 'A' in green for response code '00', and 'D' in red for any other code | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:311-317, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:311-317 |
| CAPAM-BR-115 | Display fraud indicator and report date | formatting | WHEN the fraud indicator (`PA-AUTH-FRAUD`) is 'F' or 'R', or it is neither, THE Authorization Detail Display SHALL show the indicator with the fraud report date for 'F' or 'R', otherwise show '-' | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:344-350, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:344-350 |
| CAPAM-BR-116 | Route fraud key request on re-entry | legacy interaction | WHEN the user presses PF5 on the authorization detail screen, THE authorization detail view SHALL switch the selected authorization's fraud status (a confirmed fraud 'F' becomes removed 'R'; anything else becomes confirmed 'F') and redisplay the authorization. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:165-200, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/cpy/CSMSG01Y.cpy:20-21 |
| CAPAM-BR-117 | Route fraud key request on re-entry | legacy interaction | WHEN the user presses PF3 on the authorization detail screen, or the program starts with no data passed to it, THE authorization detail view SHALL return to the pending authorization summary (COPAUS0C). | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:165-200, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/cpy/CSMSG01Y.cpy:20-21 |
| CAPAM-BR-118 | Route fraud key request on re-entry | legacy interaction | WHEN the user presses Enter on the authorization detail screen, THE authorization detail view SHALL re-read and redisplay the selected authorization. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:165-200, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/cpy/CSMSG01Y.cpy:20-21 |
| CAPAM-BR-119 | Reject unrecognized key with message | legacy interaction | WHILE the operator is re-entering the authorization view, WHEN the operator presses a key other than Enter, PF3, PF5 or PF8, THE Authorization View Controller SHALL reload the selected authorization and redisplay it with the invalid-key message | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:193-194,196-200, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:157-206 |
| CAPAM-BR-120 | Route fraud key request on re-entry | legacy interaction | WHEN the user presses a key other than Enter, PF3, PF5 or PF8, THE authorization detail view SHALL redisplay the selected authorization with the message 'Invalid key pressed. Please see below...'. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:165-200, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:230-266, app/cpy/CSMSG01Y.cpy:20-21 |

### Worked examples

- CAPAM-BR-114: PA-AUTH-RESP-CODE = '00' → The response field shows 'A' in green
- CAPAM-BR-114: PA-AUTH-RESP-CODE = '05' → The response field shows 'D' in red
- CAPAM-BR-115: PA-AUTH-FRAUD = space (never flagged) → The fraud field shows '-'
- CAPAM-BR-116: Fraud status = blank; Key pressed = PF5 → The authorization is marked fraud 'F' and redisplayed.
- CAPAM-BR-116: Fraud status = F; Key pressed = PF5 → The fraud mark is removed ('R') and the authorization redisplayed.
- CAPAM-BR-117: Key pressed = PF3 → The pending authorization summary screen is shown.
- CAPAM-BR-118: Key pressed = Enter → The selected authorization is shown again with current data.
- CAPAM-BR-119: Screen = Authorization detail, already displayed (re-entry); Key pressed = PF5 → No invalid-key message; the authorization's fraud flag is toggled and the detail redisplayed
- CAPAM-BR-120: Key pressed = PF7 → The authorization is redisplayed with 'Invalid key pressed. Please see below...'.

## Decision tables

#### Authorization detail screen key routing

| Key pressed | Action | Rule |
|---|---|---|
| Enter | Re-read and redisplay the authorization | CAPAM-BR-118 |
| PF3 | Return to pending authorization summary | CAPAM-BR-117 |
| PF5 | Switch fraud status 'F' to 'R', else to 'F', and redisplay | CAPAM-BR-116 |
| Any other key except PF8 | Redisplay with 'Invalid key pressed. Please see below...' | CAPAM-BR-119 |
| Any other key except PF8 | Redisplay with 'Invalid key pressed. Please see below...' | CAPAM-BR-120 |
| PF8 | **Gap:** PF8 is treated as a valid key on the detail screen, but no rule says what it does. | |


## Design notes

None.

## Open questions

- SME-149: On the authorization detail screen, what should PF3 do? (Business analyst / authorization business owner) On CAPAM-BR-114, CAPAM-BR-119, CAPAM-BR-115, CAPAM-BR-120.
- SME-150: On the authorization detail screen, what should happen, and what should the user see, when reading the authorization summary or detail returns an unexpected result (anything other than found, not found, or end of data)? (Business analyst / authorization business owner) On CAPAM-BR-114, CAPAM-BR-119, CAPAM-BR-115, CAPAM-BR-120.
- SME-151: When the request to record an authorization as fraud does not complete normally, what should happen and what message should the operator see? (Authorization business owner) On CAPAM-BR-114, CAPAM-BR-115, CAPAM-BR-120.
- SME-152: When marking or unmarking fraud fails for a reason other than a duplicate (adding the fraud record or updating an existing one), what status and message should be returned, and should database diagnostic codes be shown? (Authorization business owner) On CAPAM-BR-114, CAPAM-BR-115, CAPAM-BR-120.
- SME-153: When an authorization is tagged as fraud, both a fraud record and the authorization detail are updated. If the second update fails, must the first be reversed so both succeed or fail together? (Data architecture team) On CAPAM-BR-114, CAPAM-BR-115, CAPAM-BR-120.
- SME-154: The fraud-tagging error message reads ' System error while FRAUD Tagging, ROLLBACK\|\|', with a leading space and '\|\|' at the end. Should those characters appear in the displayed text? (Authorization business owner) On CAPAM-BR-114, CAPAM-BR-115, CAPAM-BR-120.
- SME-156: Is the approved/declined indicator on the authorization screens ('A' when the response code is 00, otherwise 'D') critical to the system's core purpose, or costly if it is wrong? (Business analyst) On CAPAM-BR-114.
- DEF-117: Is this intended? PF5 switches the fraud status and sends the update without checking that the selected authorization was actually found, so a missing record would be toggled from whatever details were left in memory. (Subject-matter expert) On CAPAM-BR-120.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
