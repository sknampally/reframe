# Implementation plan: View authorization details and mark fraud (CAPAM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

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

## Data model

- CIPAUDTY (working storage of COPAUS1C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS1C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS1C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS1C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS1C): see data-contracts.md.

## Design notes

None.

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

