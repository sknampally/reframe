# Feature specification: Validate yes/no indicators

**Feature:** APPA-C11 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C11)

As an operator, I want Account Status and Primary Card Holder checked as Y or N, so that these flags always hold a valid value.

Ensures the account status and the primary card holder indicator always hold Y or N when an operator changes account details. It must never save either flag empty, as zero, or with any value other than Y or N.

**Acceptance scenarios:**

1. **Given** Primary Card Holder: N, **when** the Account Update validation processes these inputs, **then** Accepted; no error for this field. (APPA-C11-AC-01)
2. **Given** Account details are shown and the operator changes the details, leaving Account Status blank, **when** the changes are submitted, **then** an input error is flagged with 'Account Status must be supplied.' (APPA-C11-AC-02)
3. **Given** Account details are shown and the operator changes the details, entering Primary Card Holder as '0', **when** the changes are submitted, **then** an input error is flagged with 'Primary Card Holder must be supplied.' (APPA-C11-AC-03)
4. **Given** Account details are shown and the operator changes the details, entering Account Status as '*', **when** the changes are submitted, **then** an input error is flagged with 'Account Status must be supplied.' (APPA-C11-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C11-N-01**: The system shall accept Account Status and Primary Card Holder only as 'Y' or 'N', rejecting a missing value (blank, '0' or '*') with '<field name> must be supplied.' and any other value with '<field name> must be Y or N.' (restates APPA-REQ-F-063, APPA-REQ-F-064)

## Requirements

### Functional requirements

- **APPA-REQ-F-063** (business rule): The system shall accept Account Status and Primary Card Holder only as 'Y' or 'N', rejecting a missing value (blank, '0' or '*') with '<field name> must be supplied.' and any other value with '<field name> must be Y or N.' *As built today:* If the user changes account details and Account Status or Primary Card Holder is blank, zero ('0'), or '*' or spaces on the screen, then the system shall flag an input error with '<field name> must be supplied.' (for example 'Account Status must be supplied.'). Rules: APPA-BR-091.
- **APPA-REQ-F-064** (business rule): The system shall accept Account Status and Primary Card Holder only as 'Y' or 'N', rejecting a missing value (blank, '0' or '*') with '<field name> must be supplied.' and any other value with '<field name> must be Y or N.' *As built today:* If the user changes account details and Account Status or Primary Card Holder holds any value other than 'Y' or 'N', then the system shall flag an input error with '<field name> must be Y or N.', accepting 'Y' and 'N'. Rules: APPA-BR-092.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-091 | Validate yes or no indicator | business rule | WHEN the user changes account details and Account Status or Primary Card Holder is blank, zero ('0'), or '*' or spaces on the screen, THE Account Update validation SHALL flag an input error with '<field name> must be supplied.' (for example 'Account Status must be supplied.'). | high | app/cbl/COACTUPC.cbl:1856-1896, app/cbl/COACTUPC.cbl:76-80, app/cbl/COACTUPC.cbl:1064-1070, app/cbl/COACTUPC.cbl:1418-1424 |
| APPA-BR-092 | Validate yes or no indicator | business rule | WHEN the user changes account details and Account Status or Primary Card Holder holds any value other than 'Y' or 'N', THE Account Update validation SHALL flag an input error with '<field name> must be Y or N.'; 'Y' and 'N' are accepted. | high | app/cbl/COACTUPC.cbl:1856-1896, app/cbl/COACTUPC.cbl:76-80, app/cbl/COACTUPC.cbl:1064-1070, app/cbl/COACTUPC.cbl:1418-1424 |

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

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-092.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-092.

### Decision table gaps

None.
