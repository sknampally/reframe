# Design: View pending authorization detail (CAPAM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Authorization operators see the full details of one pending card authorization for an account: card, date and time, amount, expiry, approved or declined, decline reason and fraud status. They can also move on to the account's next authorization. It must never show one account's authorization under another account, and must never show a wrong decision or reason.

Runs as online. Journeys: J11.

## Screens and components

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
| CAPAM-BR-121 | Refresh authorization on Enter | legacy interaction | WHEN the Authorization Detail screen is first entered, or the operator presses Enter or an unsupported key, and the session's account ID is numeric and an authorization is selected, THE Authorization Detail screen SHALL read that account's pending authorization summary and the selected authorization detail and display them. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:173-198, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:208-228, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-294, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:431-491 |
| CAPAM-BR-122 | Validate selection before loading authorization | business rule | WHEN the session's account ID is not numeric or no authorization is selected, THE Authorization Detail screen SHALL flag an error and show the screen with every authorization detail field blank. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:173-198, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:208-228, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-294, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:431-491 |
| CAPAM-BR-123 | Detail view requires a valid account and a selected authorization | legacy interaction | WHEN the operator presses a key other than Enter, PF3, PF5 or PF8, THE Authorization Detail screen SHALL reload the selected authorization and show the invalid-key message. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:173-198, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:208-228, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-294, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:431-491 |
| CAPAM-BR-124 | Retrieve selected pending authorization | design note | WHEN the detail view shows, refreshes, moves to the next, or switches the fraud status of an authorization, THE authorization detail view SHALL first read the account's authorization summary by account number and, only when it is found (status ' ' or 'FW'), read the selected authorization by its key. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:216, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:234, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:273, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:431-489 |
| CAPAM-BR-125 | Read account authorization summary successfully | design note | WHEN the detail view reads an authorization, THE authorization detail view SHALL open the pending-authorization database session (PSBPAUTB), read the account's authorization summary by account number, and when it is found (status ' ' or 'FW') treat authorizations as available. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:76, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:431-448, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:574-591 |
| CAPAM-BR-126 | Read selected authorization detail successfully | design note | WHEN the account's authorization summary was found, THE authorization detail view SHALL read the selected authorization under that account by its authorization key and, when the read succeeds (status ' ' or 'FW'), treat the authorization as available. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:80, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:464-474 |
| CAPAM-BR-127 | Retrieve selected pending authorization | error handling | WHEN the account's authorization summary is not found (status 'GE') or the database is at end (status 'GB'), THE authorization detail view SHALL mark authorizations as exhausted and skip reading the selected authorization. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:216, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:234, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:273, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:431-489 |
| CAPAM-BR-128 | Flag missing account authorization summary | business rule | WHEN the pending authorization summary for the account cannot be found (IMS status 'GE' segment not found, or 'GB' end of database), THE Pending Authorization Detail screen SHALL treat the account as having no authorizations and SHALL NOT read the authorization detail, without showing an error message. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:439-470, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:80-84 |
| CAPAM-BR-129 | Flag missing selected authorization detail | error handling | WHEN reading the selected authorization returns not found (status 'GE') or end of database (status 'GB'), THE authorization detail view SHALL mark authorizations as exhausted, without showing an error message. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:472-477 |
| CAPAM-BR-130 | Format authorization date, time and amount | formatting | WHEN no error occurred while loading the authorization, THE authorization detail screen SHALL show the card number, the authorization date (stored as YYMMDD) as MM/DD/YY and the authorization time (stored as HHMMSS) as HH:MM:SS. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:52, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-317, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:336-350, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:22-26 |
| CAPAM-BR-131 | Format authorization date, time and amount | formatting | THE authorization detail screen SHALL show the approved amount with two decimals, leading zeros suppressed, and a '-' in the first position for a negative amount (blank for a positive one). | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:52, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-317, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:336-350, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:22-26 |
| CAPAM-BR-132 | Authorization detail presentation (amount, date, time, expiry) | formatting | THE authorization detail screen SHALL show the card expiry (stored as MMYY) as MM/YY. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:52, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-317, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:336-350, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:22-26 |
| CAPAM-BR-133 | Authorization detail presentation (amount, date, time, expiry) | formatting | WHEN the authorization response code is '00', THE authorization detail screen SHALL show the response as 'A' in green; otherwise it SHALL show 'D' in red. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:52, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-317, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:336-350, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:22-26 |
| CAPAM-BR-134 | Look up decline reason description | formatting | WHEN the authorization's response reason code is in the reason table ('0000' APPROVED, '3100' INVALID CARD, '4100' INSUFFICNT FUND, '4200' CARD NOT ACTIVE, '4300' ACCOUNT CLOSED, '4400' EXCED DAILY LMT, '5100' CARD FRAUD, '5200' MERCHANT FRAUD, '5300' LOST CARD, '9000' UNKNOWN), THE authorization detail screen SHALL show the reason as code, '-', description. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:56-73, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:319-328 |
| CAPAM-BR-135 | Look up decline reason description | formatting | WHEN the authorization's response reason code is not in the reason table, THE authorization detail screen SHALL show the reason as '9999-ERROR'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:56-73, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:319-328 |
| CAPAM-BR-136 | Authorization detail presentation (amount, date, time, expiry) | formatting | WHEN the authorization's fraud status is 'F' (confirmed) or 'R' (removed), THE authorization detail screen SHALL show the status, '-' and the fraud report date; otherwise it SHALL show '-'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:52, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-317, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:336-350, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:22-26 |
| CAPAM-BR-137 | Show next authorization on PF8 | legacy interaction | WHEN the user presses PF8 on the authorization detail screen, THE authorization detail view SHALL re-read the currently shown authorization for the account, move to the next authorization stored after it for that account, make it the selected authorization and display its details. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:190-192, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:268-289, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:380-395, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:493-506 |
| CAPAM-BR-138 | Advance to next authorization | legacy interaction | WHEN the user presses PF8 and no authorization follows the one shown, THE authorization detail view SHALL keep the current screen contents (sent without erasing) and show the message 'Already at the last Authorization...'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:190-192, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:268-289, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:380-395, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:493-506 |

### Worked examples

- CAPAM-BR-121: Account ID = 00000012345; Selected authorization = a valid key; Key pressed = Enter → The selected authorization's details are read again and redisplayed.
- CAPAM-BR-122: Account ID = 00000012345; Selected authorization = spaces → No authorization is read and the detail fields are blank.
- CAPAM-BR-123: Key pressed = PF7 → The authorization is redisplayed with the common invalid-key message.
- CAPAM-BR-124: Key pressed = Enter; Account summary = found → The selected authorization is read under the account.
- CAPAM-BR-125: Account = 00000012345; Summary read status = ' ' → The account summary is read and authorizations are treated as available.
- CAPAM-BR-126: Account summary = found; Selected key = K1; Detail read status = ' ' → Authorization K1 is loaded and shown.
- CAPAM-BR-127: Account summary read status = GE → No authorization detail is read and authorizations are treated as exhausted.
- CAPAM-BR-128: Account ID = 00000000099; Authorization summary read status = 'GE' → Authorizations are marked as exhausted for the account; no authorization detail is read and no error message is set.
- CAPAM-BR-128: Account ID = 00000000123; Authorization summary read status = 'GB' → Authorizations are marked as exhausted; no authorization detail is read.
- CAPAM-BR-129: Selected key = K9 (no longer on file); Detail read status = GE → Authorizations are marked exhausted; no error message is set.
- CAPAM-BR-130: Authorization date = 261205; Authorization time = 143015 → The screen shows date 12/05/26 and time 14:30:15.
- CAPAM-BR-132: Card expiry = 1228 → The expiry shows 12/28.
- CAPAM-BR-133: Response code = 00 → The response shows 'A' in green.
- CAPAM-BR-133: Response code = 05 → The response shows 'D' in red.
- CAPAM-BR-136: Fraud status = blank → The fraud field shows '-'.
- CAPAM-BR-137: Account = 00000012345; Authorizations on account = K1, K2; Shown authorization = K1; Key pressed = PF8 → K2 becomes the selected authorization and its details are shown.
- CAPAM-BR-138: Authorizations on account = K1, K2; Shown authorization = K2; Key pressed = PF8 → K2 stays on screen and the message 'Already at the last Authorization...' is shown.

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


## Design notes

- CAPAM-BR-124: Every show, refresh, next and fraud switch looks up the authorization through its account: first a keyed lookup of the account's pending authorization summary by account number, then the authorization by its key within that account only. Never fetch an authorization by its key alone.
- CAPAM-BR-125: The pending authorization store needs a keyed lookup of the account summary by account number. When the summary is found, the account's authorizations are available. Access is read-only, through the same data service that the list screen uses.
- CAPAM-BR-126: Authorizations are a child collection of the account summary, keyed by authorization key (date and time), so the selected one can be read directly. 'Next' needs an ordered read, in stored order, of the authorization after the current key within the same account.

## Open questions

- SME-149: On the authorization detail screen, what should PF3 do? (Business analyst / authorization business owner) On CAPAM-BR-126, CAPAM-BR-127, CAPAM-BR-129, CAPAM-BR-125, CAPAM-BR-128, CAPAM-BR-135, CAPAM-BR-131, CAPAM-BR-121, CAPAM-BR-122, CAPAM-BR-137, CAPAM-BR-138.
- SME-150: On the authorization detail screen, what should happen, and what should the user see, when reading the authorization summary or detail returns an unexpected result (anything other than found, not found, or end of data)? (Business analyst / authorization business owner) On CAPAM-BR-126, CAPAM-BR-127, CAPAM-BR-129, CAPAM-BR-125, CAPAM-BR-128, CAPAM-BR-135, CAPAM-BR-131, CAPAM-BR-121, CAPAM-BR-122, CAPAM-BR-137, CAPAM-BR-138.
- SME-151: When the request to record an authorization as fraud does not complete normally, what should happen and what message should the operator see? (Authorization business owner) On CAPAM-BR-126, CAPAM-BR-127, CAPAM-BR-129, CAPAM-BR-125, CAPAM-BR-128, CAPAM-BR-135, CAPAM-BR-131, CAPAM-BR-122, CAPAM-BR-138.
- SME-152: When marking or unmarking fraud fails for a reason other than a duplicate (adding the fraud record or updating an existing one), what status and message should be returned, and should database diagnostic codes be shown? (Authorization business owner) On CAPAM-BR-126, CAPAM-BR-127, CAPAM-BR-129, CAPAM-BR-125, CAPAM-BR-128, CAPAM-BR-135, CAPAM-BR-131, CAPAM-BR-122, CAPAM-BR-138.
- SME-153: When an authorization is tagged as fraud, both a fraud record and the authorization detail are updated. If the second update fails, must the first be reversed so both succeed or fail together? (Data architecture team) On CAPAM-BR-126, CAPAM-BR-127, CAPAM-BR-129, CAPAM-BR-125, CAPAM-BR-128, CAPAM-BR-135, CAPAM-BR-131, CAPAM-BR-122, CAPAM-BR-138.
- SME-154: The fraud-tagging error message reads ' System error while FRAUD Tagging, ROLLBACK\|\|', with a leading space and '\|\|' at the end. Should those characters appear in the displayed text? (Authorization business owner) On CAPAM-BR-126, CAPAM-BR-127, CAPAM-BR-129, CAPAM-BR-125, CAPAM-BR-128, CAPAM-BR-135, CAPAM-BR-131, CAPAM-BR-122, CAPAM-BR-138.
- SME-155: For declined authorizations, should the detail screen show the approved amount (so declines show 0.00) instead of the requested amount? (Fraud operations lead) On CAPAM-BR-136.
- DEF-022: Is this intended? When the account is not numeric or no authorization is selected, the screen comes back blank with no message. When the summary or detail is not found, nothing is reported either, and the screen is filled from whatever detail record is in memory. (Subject-matter expert) On CAPAM-BR-121, CAPAM-BR-122, CAPAM-BR-123.
- DEF-097: Is this intended? PF8 asks for the next authorization even when re-reading the shown one failed (summary or detail not found), so what comes back after a failed position may be the account's first authorization or nothing, not the one after the shown one. (Subject-matter expert) On CAPAM-BR-137, CAPAM-BR-138.
- DEF-118: Is this intended? On Enter (or first display) a selected authorization that is not found leaves the error flag off, so the screen is filled from whatever detail data is in memory instead of saying the authorization was not found. (Subject-matter expert) On CAPAM-BR-129.
- DEF-122: Is this intended? When the summary is not found, no error flag is set, so the detail screen is still filled from whatever authorization detail record is in working storage (not freshly read) and no 'not found' message is shown to the user. (Subject-matter expert) On CAPAM-BR-128.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (21 in all).