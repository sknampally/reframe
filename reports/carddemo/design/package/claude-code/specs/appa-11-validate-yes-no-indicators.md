# Validate yes/no indicators (APPA-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Ensures the account status and the primary card holder indicator always hold Y or N when an operator changes account details. It must never save either flag empty, as zero, or with any value other than Y or N.

**User story:** As an operator, I want Account Status and Primary Card Holder checked as Y or N, so that these flags always hold a valid value.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C11-N-01**: The system shall accept Account Status and Primary Card Holder only as 'Y' or 'N', rejecting a missing value (blank, '0' or '*') with '<field name> must be supplied.' and any other value with '<field name> must be Y or N.' (restates APPA-REQ-F-063, APPA-REQ-F-064)

## Requirements

### Requirement 1: APPA-REQ-F-063 (business rule)

**Business need (APPA-C11-N-01):** The system shall accept Account Status and Primary Card Holder only as 'Y' or 'N', rejecting a missing value (blank, '0' or '*') with '<field name> must be supplied.' and any other value with '<field name> must be Y or N.'

**As built today:** If the user changes account details and Account Status or Primary Card Holder is blank, zero ('0'), or '*' or spaces on the screen, then the system shall flag an input error with '<field name> must be supplied.' (for example 'Account Status must be supplied.').

#### Acceptance criteria

1. If the user changes account details and Account Status or Primary Card Holder is blank, zero ('0'), or '*' or spaces on the screen, then the system shall flag an input error with '<field name> must be supplied.' (for example 'Account Status must be supplied.'). (rules APPA-BR-091)
2. GIVEN Account details are shown and the operator changes the details, leaving Account Status blank WHEN the changes are submitted THEN an input error is flagged with 'Account Status must be supplied.' (APPA-C11-AC-02; APPA-BR-091)
3. GIVEN Account details are shown and the operator changes the details, entering Primary Card Holder as '0' WHEN the changes are submitted THEN an input error is flagged with 'Primary Card Holder must be supplied.' (APPA-C11-AC-03; APPA-BR-091)
4. GIVEN Account details are shown and the operator changes the details, entering Account Status as '*' WHEN the changes are submitted THEN an input error is flagged with 'Account Status must be supplied.' (APPA-C11-AC-04; APPA-BR-091)

### Requirement 2: APPA-REQ-F-064 (business rule)

**Business need (APPA-C11-N-01):** The system shall accept Account Status and Primary Card Holder only as 'Y' or 'N', rejecting a missing value (blank, '0' or '*') with '<field name> must be supplied.' and any other value with '<field name> must be Y or N.'

**As built today:** If the user changes account details and Account Status or Primary Card Holder holds any value other than 'Y' or 'N', then the system shall flag an input error with '<field name> must be Y or N.', accepting 'Y' and 'N'.

#### Acceptance criteria

1. If the user changes account details and Account Status or Primary Card Holder holds any value other than 'Y' or 'N', then the system shall flag an input error with '<field name> must be Y or N.', accepting 'Y' and 'N'. (rules APPA-BR-092)
2. GIVEN Primary Card Holder: N WHEN the Account Update validation processes these inputs THEN Accepted; no error for this field. (APPA-C11-AC-01; APPA-BR-092) *Legacy interaction: Y or N. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Update account (S-ACCOUNT-UPDATE)

Change an account and its customer in one form: fetch, edit, review the changes (every check runs and each failing field shows its own message), then confirm to save. Replaces the Enter / F5 / F12 state cycle with Review, Save and Discard buttons.

Prototype: `ui-reference/index.html#/S-ACCOUNT-UPDATE`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account active | radio | Yes / No | 'Account Status must be supplied.'; 'Account Status must be Y or N.' |  | APPA-REQ-F-063, APPA-REQ-F-064 |
| Primary card holder | radio | Yes / No | 'Primary Card Holder must be supplied.'; 'Primary Card Holder must be Y or N.' |  | APPA-REQ-F-063, APPA-REQ-F-064 |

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
| APPA-BR-091 | Validate yes or no indicator | business rule | WHEN the user changes account details and Account Status or Primary Card Holder is blank, zero ('0'), or '*' or spaces on the screen, THE Account Update validation SHALL flag an input error with '<field name> must be supplied.' (for example 'Account Status must be supplied.'). | high | app/cbl/COACTUPC.cbl:1856-1896, app/cbl/COACTUPC.cbl:76-80, app/cbl/COACTUPC.cbl:1064-1070, app/cbl/COACTUPC.cbl:1418-1424 |
| APPA-BR-092 | Validate yes or no indicator | business rule | WHEN the user changes account details and Account Status or Primary Card Holder holds any value other than 'Y' or 'N', THE Account Update validation SHALL flag an input error with '<field name> must be Y or N.'; 'Y' and 'N' are accepted. | high | app/cbl/COACTUPC.cbl:1856-1896, app/cbl/COACTUPC.cbl:76-80, app/cbl/COACTUPC.cbl:1064-1070, app/cbl/COACTUPC.cbl:1418-1424 |

### Worked examples

- APPA-BR-092: Primary Card Holder = N → Accepted; no error for this field.

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-065: Which telephone area codes are valid (the list runs from '201' to '989'), what is the full list, and how is it kept up to date? (Data governance) On APPA-BR-092.
- SME-069: If an operator enters only the last part of a phone number (the line number) and leaves the area code and prefix blank, the phone is treated as not entered and is not checked. Is that intended, or should a line number on its own trigger phone validation? (Business owner, account administration) On APPA-BR-092.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
