# Implementation plan: View pending authorization detail (CAPAM-C14)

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
| Authorization details | page |  | Opens only for a selected authorization of a valid account; otherwise the details stay blank and the page says to choose an authorization from the list. |  | CAPAM-REQ-F-112, CAPAM-REQ-F-116, CAPAM-REQ-F-117 |
| Card number | display |  |  |  | CAPAM-REQ-F-118 |
| Date | display |  |  |  |  |
| Time | display |  |  |  |  |
| Amount | display | Signed, two decimals |  |  | CAPAM-REQ-F-119 |
| Response | display | Approved (green) or Declined (red), in words as well as colour |  |  | CAPAM-REQ-F-121 |
| Reason | display | Reason code with its description; the code alone when unknown |  |  | CAPAM-REQ-F-122, CAPAM-REQ-F-123 |
| Card expiry | display | MM/YY |  |  | CAPAM-REQ-F-120 |
| Fraud status | display | Fraud confirmed / Fraud removed with the report date; blank when never marked |  |  | CAPAM-REQ-F-124 |
| Next authorization | button |  | Disabled on the account's last authorization, with a note that there are no more. | S-AUTH-DETAIL | CAPAM-REQ-F-125, CAPAM-REQ-F-126 |
| Refresh | button |  |  |  |  |
| Page message | message | Errors and notices saying what to fix | Only the shortcuts shown act; any other key reloads the selected authorization and says 'Invalid key pressed. Please see below...'. |  | CAPAM-REQ-F-113 |

Also in its journeys, with nothing of this capability: Pending authorizations (S-PENDING-AUTHS).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CAPAM-BR-121 Refresh authorization on Enter: an unsupported key.
- CAPAM-BR-123 Detail view requires a valid account and a selected authorization: an unsupported key, a paging key.
- CAPAM-BR-137 Show next authorization on PF8: a paging key.
- CAPAM-BR-138 Advance to next authorization: a paging key.

## Data model

- CIPAUDTY (working storage of COPAUS1C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS1C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS1C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS1C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS1C): see data-contracts.md.

## Design notes

- CAPAM-BR-124: Every show, refresh, next and fraud switch looks up the authorization through its account: first a keyed lookup of the account's pending authorization summary by account number, then the authorization by its key within that account only. Never fetch an authorization by its key alone.
- CAPAM-BR-125: The pending authorization store needs a keyed lookup of the account summary by account number. When the summary is found, the account's authorizations are available. Access is read-only, through the same data service that the list screen uses.
- CAPAM-BR-126: Authorizations are a child collection of the account summary, keyed by authorization key (date and time), so the selected one can be read directly. 'Next' needs an ordered read, in stored order, of the authorization after the current key within the same account.

## Decision tables

#### Reading the selected authorization

| Authorization summary read status | Selected authorization read status | Result of loading the authorization | Rule |
|---|---|---|---|
| ' ' or 'FW' | ' ' or 'FW' | Authorization is available and shown | CAPAM-BR-126 |
| ' ' or 'FW' | 'GE' or 'GB' | Authorizations marked exhausted, no error message | CAPAM-BR-129 |
| 'GE' or 'GB' | not read | Account treated as having no authorizations; detail not read, no error message | CAPAM-BR-127 |
| 'GE' or 'GB' | not read | Account treated as having no authorizations; detail not read, no error message | CAPAM-BR-128 |
| any other status | not read | **Gap:** No rule says what the screen does when the summary read returns a status other than ' ', 'FW', 'GE' or 'GB'. | |
| ' ' or 'FW' | any other status | **Gap:** No rule says what the screen does when the authorization read returns a status other than ' ', 'FW', 'GE' or 'GB'. | |

#### Key pressed on the Authorization Detail screen

| Key pressed | Account ID numeric and authorization selected | Screen action | Rule |
|---|---|---|---|
| First entry or Enter | Yes | Read summary and selected authorization and display them | CAPAM-BR-121 |
| Any | No | Flag error and show screen with detail fields blank | CAPAM-BR-122 |
| Key other than Enter, PF3, PF5, PF8 | Yes | Reload selected authorization and show invalid-key message | CAPAM-BR-123 |
| PF5 | Yes | Re-read authorization, toggle fraud mark, redisplay |  |
| PF8 | Yes | Move to and display the next authorization | CAPAM-BR-137 |
| PF3 | Yes | **Gap:** PF3 is named as a supported key but no rule says what it does. | |

