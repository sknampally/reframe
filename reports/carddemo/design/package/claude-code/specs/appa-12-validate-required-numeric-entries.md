# Validate required numeric entries (APPA-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Checks that the FICO score, ZIP, funds transfer (EFT) account and each part of the SSN are present, all digits and not zero whenever an operator changes account details. It must never save any of them blank, with a non-digit character, or as zero.

**User story:** As an operator, I want FICO Score, Zip, EFT Account Id and SSN parts checked as non-zero numbers, so that these identifiers and scores are complete and usable.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C12-N-01**: The system shall treat a FICO score entered as '*' or left blank as not supplied, and otherwise take the entered score as the proposed new score. (restates APPA-REQ-F-065)
- **APPA-C12-N-02**: The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing. (restates APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069)

## Requirements

### Requirement 1: APPA-REQ-F-065 (design note)

**Business need (APPA-C12-N-01):** The system shall treat a FICO score entered as '*' or left blank as not supplied, and otherwise take the entered score as the proposed new score.

**As built today:** When the operator submits the account update screen, the system shall treat a FICO credit score of '*' or blank as not supplied and clear the staged new score, and otherwise keep the entered score as the new value.

#### Acceptance criteria

1. When the operator submits the account update screen, the system shall treat a FICO credit score of '*' or blank as not supplied and clear the staged new score, and otherwise keep the entered score as the new value. (rules APPA-BR-093)
2. GIVEN FICO score: 720 WHEN the account update screen processes these inputs THEN The new FICO score is staged as 720. (APPA-C12-AC-01; APPA-BR-093) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN FICO score: '*' WHEN the account update screen processes these inputs THEN The new FICO score is treated as not entered. (APPA-C12-AC-02; APPA-BR-093) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-066 (business rule)

**Business need (APPA-C12-N-02):** The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing.

**As built today:** If a required numeric entry (FICO Score, Zip, EFT Account Id, or a part of the SSN) is left empty or blank on the account update screen, then the system shall reject the changes, mark the field as blank and show '<field> must be supplied.' if no earlier message is showing.

#### Acceptance criteria

1. If a required numeric entry (FICO Score, Zip, EFT Account Id, or a part of the SSN) is left empty or blank on the account update screen, then the system shall reject the changes, mark the field as blank and show '<field> must be supplied.' if no earlier message is showing. (rules APPA-BR-094)
2. GIVEN Account details are shown, no other error message is showing, and the operator changes the details, leaving Zip blank WHEN the changes are submitted THEN the changes are rejected, Zip is marked as blank and 'Zip must be supplied.' is shown (APPA-C12-AC-05; APPA-BR-094)
3. GIVEN Account details are shown and an earlier field has already failed with its message showing, and the operator has left EFT Account Id blank WHEN the changes are submitted THEN the changes are rejected and EFT Account Id is marked as blank, but the earlier message stays shown instead of 'EFT Account Id must be supplied.' (APPA-C12-AC-06; APPA-BR-094)

### Requirement 3: APPA-REQ-F-067 (business rule)

**Business need (APPA-C12-N-02):** The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing.

**As built today:** If a required numeric entry has any character that is not a digit anywhere in its full length (5 for Zip, 10 for EFT Account Id, 3 for FICO Score), then the system shall reject the changes, mark the field invalid and show '<field> must be all numeric.' if no earlier message is showing.

#### Acceptance criteria

1. If a required numeric entry has any character that is not a digit anywhere in its full length (5 for Zip, 10 for EFT Account Id, 3 for FICO Score), then the system shall reject the changes, mark the field invalid and show '<field> must be all numeric.' if no earlier message is showing. (rules APPA-BR-095)
2. GIVEN Account details are shown, no other error message is showing, and the operator enters EFT Account Id '12345A7890' WHEN the changes are submitted THEN the changes are rejected, EFT Account Id is marked invalid and 'EFT Account Id must be all numeric.' is shown (APPA-C12-AC-07; APPA-BR-095)
3. GIVEN Account details are shown, no other error message is showing, and the operator enters Zip '1234 ' (only four digits across its 5-character length) WHEN the changes are submitted THEN the changes are rejected, Zip is marked invalid and 'Zip must be all numeric.' is shown (APPA-C12-AC-08; APPA-BR-095)

### Requirement 4: APPA-REQ-F-068 (business rule)

**Business need (APPA-C12-N-02):** The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing.

**As built today:** If a required numeric entry is all digits but its value is zero, then the system shall reject the changes, mark the field invalid and show '<field> must not be zero.' if no earlier message is showing.

#### Acceptance criteria

1. If a required numeric entry is all digits but its value is zero, then the system shall reject the changes, mark the field invalid and show '<field> must not be zero.' if no earlier message is showing. (rules APPA-BR-096)
2. GIVEN Account details are shown, no other error message is showing, and the operator enters Zip '00000' WHEN the changes are submitted THEN the changes are rejected, Zip is marked invalid and 'Zip must not be zero.' is shown (APPA-C12-AC-09; APPA-BR-096)

### Requirement 5: APPA-REQ-F-069 (business rule)

**Business need (APPA-C12-N-02):** The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing.

**As built today:** When a required numeric entry is supplied, all digits and not zero, the system shall accept that field as valid.

#### Acceptance criteria

1. When a required numeric entry is supplied, all digits and not zero, the system shall accept that field as valid. (rules APPA-BR-097)
2. GIVEN EFT Account Id: 1234567890 WHEN the Account Update processes these inputs THEN Field accepted (APPA-C12-AC-03; APPA-BR-097)
3. GIVEN Zip: 10001 WHEN the Account Update processes these inputs THEN Field accepted (APPA-C12-AC-04; APPA-BR-097)

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| SSN | text | NNN-NN-NNNN in one field, masked until focused | Each part: '<part> must be supplied.', '<part> must be all numeric.', '<part> must not be zero.'; 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999' |  | APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069 |
| FICO score | number | 3 digits | 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.'; outside 300-850: 'FICO Score: should be between 300 and 850' |  | APPA-REQ-F-065 |
| ZIP code | text | 5 digits | 'Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'; with State: 'Invalid zip code for state' |  | APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068 |
| EFT account ID | text | 10 digits | 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.', 'EFT Account Id must not be zero.' |  | APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068 |

Also in its journeys, with nothing of this capability: Account (S-ACCOUNT-VIEW).

## Data models

#### CSMSG02Y

File record of COACTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT01Y

File record of COACTUPC. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

#### CVACT03Y

File record of COACTUPC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COACTUPC. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |

- COCOM01Y (working storage of COACTUPC): see data-contracts.md.
- COTTL01Y (working storage of COACTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COACTUPC): see data-contracts.md.
- CSLKPCDY (working storage of COACTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COACTUPC): see data-contracts.md.
- CSSETATY (working storage of COACTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COACTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COACTUPC): see data-contracts.md.
- CSUTLDPY (working storage of COACTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COACTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COACTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-093 | Interpret entered credit score | design note | WHEN the operator submits the account update screen, THE account update screen SHALL treat a FICO credit score of '*' or blank as not supplied and clear the staged new score, and otherwise keep the entered score as the new value. | medium | app/cbl/COACTUPC.cbl:1279-1284 |
| APPA-BR-094 | Reject missing required numeric field | business rule | WHEN a required numeric entry (FICO Score, Zip, EFT Account Id, or a part of the SSN) is left empty or blank on the account update screen, THE Account Update SHALL reject the changes, mark the field as blank and show '<field> must be supplied.' if no earlier message is showing. | high | app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551, app/cbl/COACTUPC.cbl:1604-1611, app/cbl/COACTUPC.cbl:1647-1655 |
| APPA-BR-095 | Reject non-numeric required numeric field | business rule | WHEN a required numeric entry has any character that is not a digit anywhere in its full length (5 for Zip, 10 for EFT Account Id, 3 for FICO Score), THE Account Update SHALL reject the changes, mark the field invalid and show '<field> must be all numeric.' if no earlier message is showing. | high | app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551, app/cbl/COACTUPC.cbl:1604-1611, app/cbl/COACTUPC.cbl:1647-1655 |
| APPA-BR-096 | Reject zero mandatory numeric entry | business rule | WHEN a required numeric entry is all digits but its value is zero, THE Account Update SHALL reject the changes, mark the field invalid and show '<field> must not be zero.' if no earlier message is showing. | high | app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551, app/cbl/COACTUPC.cbl:1604-1611, app/cbl/COACTUPC.cbl:1647-1655 |
| APPA-BR-097 | Accept valid mandatory numeric entry | business rule | WHEN a required numeric entry is supplied, all digits and not zero, THE Account Update SHALL accept that field as valid. | high | app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551, app/cbl/COACTUPC.cbl:1604-1611, app/cbl/COACTUPC.cbl:1647-1655 |

### Worked examples

- APPA-BR-093: FICO score = 720 → The new FICO score is staged as 720.
- APPA-BR-093: FICO score = '*' → The new FICO score is treated as not entered.
- APPA-BR-097: EFT Account Id = 1234567890 → Field accepted
- APPA-BR-097: Zip = 10001 → Field accepted

## Decision tables

#### Required numeric entry checks

| Entry supplied | All digits | Value | Result | Rule |
|---|---|---|---|---|
| No (empty or blank) | n/a | n/a | Reject: '<field> must be supplied.' | APPA-BR-094 |
| Yes | No | n/a | Reject: '<field> must be all numeric.' | APPA-BR-095 |
| Yes | Yes | zero | Reject: '<field> must not be zero.' | APPA-BR-096 |
| Yes | Yes | not zero | Accept | APPA-BR-097 |
| SSN part | any | any | **Gap:** The rules give full lengths for Zip, EFT Account Id and FICO Score but not for the SSN parts; confirm the length each SSN part is checked against. | |


## Design notes

- APPA-BR-093: FICO score input: normalise blank or '*' to empty, clearing any previously proposed score, so the required-numeric check reports it; otherwise bind the entered text for the numeric and 300–850 range checks.

## Open questions

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-097.
- SME-067: Should operators be able to change an account's customer identifier on the account update screen? The legacy screen collects it and checks it for changes, but a note in the source says it is not editable. (Product owner, account administration) On APPA-BR-093.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-097.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
