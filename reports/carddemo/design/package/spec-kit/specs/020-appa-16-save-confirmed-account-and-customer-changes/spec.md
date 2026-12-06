# Feature specification: Save confirmed account and customer changes

**Feature:** APPA-C16 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C16)

As an operator, I want my confirmed changes saved to the account and customer records in a consistent format, only when nobody else has changed them, so that the master records stay correct.

Writes an operator's confirmed account and customer changes in the stored formats. Dates are saved as YYYY-MM-DD and phone numbers as (AAA)BBB-CCCC. It must never write changes unless both records are held and nobody else has changed them since they were shown, and it must never store a date or phone number in any other format.

**Acceptance scenarios:**

1. **Given** Validated changes with open date year 2020, month 01, day 15 and date of birth year 1980, month 07, day 04, and neither the account nor the customer has been changed by anyone else since they were shown, **when** The user confirms the save, **then** The account is stored with open date '2020-01-15' and the customer with date of birth '1980-07-04' (APPA-C16-AC-01)
2. **Given** Validated changes where Phone Number 1 has area code '212', prefix '555' and line number '1234', **when** The user confirms the save, **then** The customer is stored with Phone Number 1 '(212)555-1234', and the other changed fields are stored as entered (APPA-C16-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C16-N-01**: The system shall save confirmed changes only after making sure that nobody else has changed the account or the customer since they were shown, and shall store the account open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'. (restates APPA-REQ-F-088)
- **APPA-C16-N-02**: The system shall store each customer phone number as '(AAA)BBB-CCCC', built from its area code, prefix and line number, and save the other account and customer fields as entered. (restates APPA-REQ-F-089)

## Requirements

### Functional requirements

- **APPA-REQ-F-088** (design note): The system shall save confirmed changes only after making sure that nobody else has changed the account or the customer since they were shown, and shall store the account open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'. *As built today:* When confirmed changes are saved, after both the account and customer records are locked and found unchanged by anyone else, the system shall store the open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'. Rules: APPA-BR-118.
- **APPA-REQ-F-089** (design note): The system shall store each customer phone number as '(AAA)BBB-CCCC', built from its area code, prefix and line number, and save the other account and customer fields as entered. *As built today:* When confirmed changes are saved, the system shall store each customer phone number on the customer record as '(AAA)BBB-CCCC' from its area code, prefix (exchange) and line parts, and copy the other account and customer fields as entered. Rules: APPA-BR-119, APPA-BR-120.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-118 | Assemble updated account and customer records | design note | WHEN confirmed changes are saved, after both the account and customer records are locked and found unchanged by anyone else, THE account update SHALL store the open, expiry and reissue dates and the customer's date of birth as 'YYYY-MM-DD'. | high | app/cbl/COACTUPC.cbl:3888-3949, app/cbl/COACTUPC.cbl:3953-4052, app/cbl/COACTUPC.cbl:2602-2605 |
| APPA-BR-119 | Assemble updated account and customer records | design note | WHEN confirmed changes are saved, THE account update SHALL store each customer phone number as '(AAA)BBB-CCCC' from its area code, exchange and line parts, and copy the other account and customer fields as entered. | high | app/cbl/COACTUPC.cbl:3888-3949, app/cbl/COACTUPC.cbl:3953-4052, app/cbl/COACTUPC.cbl:2602-2605 |
| APPA-BR-120 | US phone numbers optional but, if given, must be valid NANP numbers | design note | WHEN a confirmed account update is saved, THE account update SHALL store each phone number on the customer record in the format '(AAA)PPP-LLLL'. | high | app/cbl/COACTUPC.cbl:2225-2429, app/cbl/COACTUPC.cbl:82-103, app/cbl/COACTUPC.cbl:1357-1378, app/cbl/COACTUPC.cbl:1632-1646 |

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

- DEF-038: Is this intended? The check for a phone left blank tests the area code twice and never tests the line number for spaces: the third condition reads 'area code = spaces OR line number = low-values', where it should check the line number. Because blank screen fields are turned into low-values before this check, the slip has no visible effect today. (Subject-matter expert) On APPA-BR-120.

### Decision table gaps

None.
