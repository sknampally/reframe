# Feature specification: Validate required numeric entries

**Feature:** APPA-C12 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C12)

As an operator, I want FICO Score, Zip, EFT Account Id and SSN parts checked as non-zero numbers, so that these identifiers and scores are complete and usable.

Checks that the FICO score, ZIP, funds transfer (EFT) account and each part of the SSN are present, all digits and not zero whenever an operator changes account details. It must never save any of them blank, with a non-digit character, or as zero.

**Acceptance scenarios:**

1. **Given** FICO score: 720, **when** the account update screen processes these inputs, **then** The new FICO score is staged as 720. (APPA-C12-AC-01)
2. **Given** FICO score: '*', **when** the account update screen processes these inputs, **then** The new FICO score is treated as not entered. (APPA-C12-AC-02)
3. **Given** EFT Account Id: 1234567890, **when** the Account Update processes these inputs, **then** Field accepted (APPA-C12-AC-03)
4. **Given** Zip: 10001, **when** the Account Update processes these inputs, **then** Field accepted (APPA-C12-AC-04)
5. **Given** Account details are shown, no other error message is showing, and the operator changes the details, leaving Zip blank, **when** the changes are submitted, **then** the changes are rejected, Zip is marked as blank and 'Zip must be supplied.' is shown (APPA-C12-AC-05)
6. **Given** Account details are shown and an earlier field has already failed with its message showing, and the operator has left EFT Account Id blank, **when** the changes are submitted, **then** the changes are rejected and EFT Account Id is marked as blank, but the earlier message stays shown instead of 'EFT Account Id must be supplied.' (APPA-C12-AC-06)
7. **Given** Account details are shown, no other error message is showing, and the operator enters EFT Account Id '12345A7890', **when** the changes are submitted, **then** the changes are rejected, EFT Account Id is marked invalid and 'EFT Account Id must be all numeric.' is shown (APPA-C12-AC-07)
8. **Given** Account details are shown, no other error message is showing, and the operator enters Zip '1234 ' (only four digits across its 5-character length), **when** the changes are submitted, **then** the changes are rejected, Zip is marked invalid and 'Zip must be all numeric.' is shown (APPA-C12-AC-08)
9. **Given** Account details are shown, no other error message is showing, and the operator enters Zip '00000', **when** the changes are submitted, **then** the changes are rejected, Zip is marked invalid and 'Zip must not be zero.' is shown (APPA-C12-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C12-N-01**: The system shall treat a FICO score entered as '*' or left blank as not supplied, and otherwise take the entered score as the proposed new score. (restates APPA-REQ-F-065)
- **APPA-C12-N-02**: The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing. (restates APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069)

## Requirements

### Functional requirements

- **APPA-REQ-F-065** (design note): The system shall treat a FICO score entered as '*' or left blank as not supplied, and otherwise take the entered score as the proposed new score. *As built today:* When the operator submits the account update screen, the system shall treat a FICO credit score of '*' or blank as not supplied and clear the staged new score, and otherwise keep the entered score as the new value. Rules: APPA-BR-093.
- **APPA-REQ-F-066** (business rule): The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing. *As built today:* If a required numeric entry (FICO Score, Zip, EFT Account Id, or a part of the SSN) is left empty or blank on the account update screen, then the system shall reject the changes, mark the field as blank and show '<field> must be supplied.' if no earlier message is showing. Rules: APPA-BR-094.
- **APPA-REQ-F-067** (business rule): The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing. *As built today:* If a required numeric entry has any character that is not a digit anywhere in its full length (5 for Zip, 10 for EFT Account Id, 3 for FICO Score), then the system shall reject the changes, mark the field invalid and show '<field> must be all numeric.' if no earlier message is showing. Rules: APPA-BR-095.
- **APPA-REQ-F-068** (business rule): The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing. *As built today:* If a required numeric entry is all digits but its value is zero, then the system shall reject the changes, mark the field invalid and show '<field> must not be zero.' if no earlier message is showing. Rules: APPA-BR-096.
- **APPA-REQ-F-069** (business rule): The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing. *As built today:* When a required numeric entry is supplied, all digits and not zero, the system shall accept that field as valid. Rules: APPA-BR-097.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-093 | Interpret entered credit score | design note | WHEN the operator submits the account update screen, THE account update screen SHALL treat a FICO credit score of '*' or blank as not supplied and clear the staged new score, and otherwise keep the entered score as the new value. | medium | app/cbl/COACTUPC.cbl:1279-1284 |
| APPA-BR-094 | Reject missing required numeric field | business rule | WHEN a required numeric entry (FICO Score, Zip, EFT Account Id, or a part of the SSN) is left empty or blank on the account update screen, THE Account Update SHALL reject the changes, mark the field as blank and show '<field> must be supplied.' if no earlier message is showing. | high | app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551, app/cbl/COACTUPC.cbl:1604-1611, app/cbl/COACTUPC.cbl:1647-1655 |
| APPA-BR-095 | Reject non-numeric required numeric field | business rule | WHEN a required numeric entry has any character that is not a digit anywhere in its full length (5 for Zip, 10 for EFT Account Id, 3 for FICO Score), THE Account Update SHALL reject the changes, mark the field invalid and show '<field> must be all numeric.' if no earlier message is showing. | high | app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551, app/cbl/COACTUPC.cbl:1604-1611, app/cbl/COACTUPC.cbl:1647-1655 |
| APPA-BR-096 | Reject zero mandatory numeric entry | business rule | WHEN a required numeric entry is all digits but its value is zero, THE Account Update SHALL reject the changes, mark the field invalid and show '<field> must not be zero.' if no earlier message is showing. | high | app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551, app/cbl/COACTUPC.cbl:1604-1611, app/cbl/COACTUPC.cbl:1647-1655 |
| APPA-BR-097 | Accept valid mandatory numeric entry | business rule | WHEN a required numeric entry is supplied, all digits and not zero, THE Account Update SHALL accept that field as valid. | high | app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551, app/cbl/COACTUPC.cbl:1604-1611, app/cbl/COACTUPC.cbl:1647-1655 |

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

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-097.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-093.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-097.

### Decision table gaps

- Required numeric entry checks: The rules give full lengths for Zip, EFT Account Id and FICO Score but not for the SSN parts; confirm the length each SSN part is checked against.
