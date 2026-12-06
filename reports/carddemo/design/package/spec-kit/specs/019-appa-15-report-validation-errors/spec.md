# Feature specification: Report validation errors

**Feature:** APPA-C15 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C15)

As an operator, I want every failing field flagged but only one clear message shown, so that I can fix the errors one at a time in screen order.

Decides how validation errors are shown on the account update screen. Every field that fails is flagged so the user can see all of them, but only one message is shown: the first failure in the screen's checking order. Account Status is checked first and Primary Card Holder last. It must never hide a failing field, and must never replace an earlier field's message with a later one.

**Acceptance scenarios:**

1. **Given** Credit Limit entered: ABC; Current Balance entered: (blank), **when** the Account Update screen processes these inputs, **then** Only 'Credit Limit is not valid' is shown (APPA-C15-AC-01)
2. **Given** Phone Number 1 area code: 201; Phone Number 1 prefix: 555; Phone Number 1 line number: 1234, **when** the account update screen processes these inputs, **then** All three parts are marked valid (APPA-C15-AC-02)
3. **Given** On the Update account screen, an earlier field has already raised its error message, and both the open date and the customer's date of birth are invalid, **when** The user submits the changes, **then** Every date check still runs and both date fields are flagged, but the message shown is the one raised by the earlier field, not a date message (APPA-C15-AC-03)
4. **Given** No other field has an error, and both the open date and the expiry date are invalid, **when** The user submits the changes, **then** Both date fields are flagged, and only the message raised for the open date (the first date checked) is shown (APPA-C15-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C15-N-01**: When several fields fail at once, the system shall flag every failing field but show only the message of the first one in the screen's checking order, with Account Status checked first and Primary Card Holder last. (restates APPA-REQ-F-086)
- **APPA-C15-N-02**: When more than one date problem is found, the system shall still run every check but keep the first message raised, including any message an earlier field already raised. (restates APPA-REQ-F-087)

## Requirements

### Functional requirements

- **APPA-REQ-F-086** (business rule): When several fields fail at once, the system shall flag every failing field but show only the message of the first one in the screen's checking order, with Account Status checked first and Primary Card Holder last. *As built today:* When several fields fail validation at once, the system shall flag every failing field but show only the message of the first failing field in the order the screen checks them, checking Account Status before the other fields and Primary Card Holder last. Rules: APPA-BR-114, APPA-BR-115, APPA-BR-116, APPA-BR-104.
- **APPA-REQ-F-087** (formatting): When more than one date problem is found, the system shall still run every check but keep the first message raised, including any message an earlier field already raised. *As built today:* When more than one date problem is found on the screen, the system shall still run every check but show only the first message raised, and keep any message already raised by an earlier field. Rules: APPA-BR-117.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-114 | Validate required alphabetic fields | formatting | WHEN several fields fail validation at once, THE Account Update screen SHALL flag every failing field but show only the message of the first failing field in screen order. | high | app/cbl/COACTUPC.cbl:1557-1662, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2012-2059, app/cbl/COACTUPC.cbl:1824-1854 |
| APPA-BR-115 | Require yes or no indicator | formatting | WHEN several fields fail validation, THE Account Update screen SHALL show only the first error message found, checking Account Status before the other fields and Primary Card Holder last. | high | app/cbl/COACTUPC.cbl:1856-1896, app/cbl/COACTUPC.cbl:76-80, app/cbl/COACTUPC.cbl:1064-1070, app/cbl/COACTUPC.cbl:1418-1424 |
| APPA-BR-116 | Validate signed monetary amount | formatting | WHEN more than one field fails validation, THE Account Update screen SHALL show only the message for the first field that failed, in the order the screen checks them. | high | app/cbl/COACTUPC.cbl:1073-1140, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1462-1527, app/cbl/COACTUPC.cbl:757-795 |
| APPA-BR-104 | Accept valid phone prefix | business rule | WHEN a phone number is checked, THE account update screen SHALL check the area code, prefix and line number separately, mark each part that passes as valid, carry on to the next part after a failure, and show only the first error message found on the screen. | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |
| APPA-BR-117 | Validate date year and century | formatting | WHEN more than one date problem is found on the screen, THE account update SHALL still run every check but show only the first message raised, and keep any message already raised by an earlier field. | high | app/cpy/CSUTLDPY.cpy:18-87, app/cpy/CSUTLDPY.cpy:91-147, app/cpy/CSUTLDPY.cpy:150-207, app/cpy/CSUTLDPY.cpy:209-282 |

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

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-116, APPA-BR-104.
- SME-066: When the date-checking service reports a problem with a date, the legacy system still marks the date as valid, so later checks such as 'date of birth cannot be in the future' still run. Should a date the service rejects be treated as invalid, or is accepting it intended? (Business analyst, account servicing) On APPA-BR-117.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-116, APPA-BR-104.
- DEF-034: Is this intended? When the calendar date service rejects a date, the code jumps to the exit of that check, which is followed by the statement that marks the date valid, so the date's error flags are reset to valid although the input error and message stand; the field is not flagged and, for Date of Birth, the future-date check still runs. (Subject-matter expert) On APPA-BR-117.
- DEF-037: Is this intended? The edit has no size or range check. A valid number with more than 10 whole digits fits the 15-character input but is converted into a 10-digit amount with no size-error handling, so it may be stored truncated. The cycle credit and cycle debit amounts are also labelled 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit' in messages. (Subject-matter expert) On APPA-BR-116.
- DEF-038: Is this intended? The check for a phone left blank tests the area code twice and never tests the line number for spaces: the third condition reads 'area code = spaces OR line number = low-values', where it should check the line number. Because blank screen fields are turned into low-values before this check, the slip has no visible effect today. (Subject-matter expert) On APPA-BR-104.

### Decision table gaps

None.
