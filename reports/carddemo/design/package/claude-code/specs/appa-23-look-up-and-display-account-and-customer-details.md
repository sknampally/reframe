# Look up and display account and customer details (APPA-C23)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Shows an account's financial details and its customer's personal details, looked up by account number through the customer and card linked to the account. It must show whatever was found and report precisely what was not. It must not lose the first problem it reports. It shows the customer's full Social Security number, a compliance point the team must handle deliberately.

**User story:** As a staff user or cardholder, I want to see an account's financial details and its customer's personal details by account number, so that I can review the account profile.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C23-N-01**: The system shall find the customer and card linked to an account from its account number, and stop with 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>' when the account has no such link. (restates APPA-REQ-F-134, APPA-REQ-F-135)
- **APPA-C23-N-02**: The system shall load the account and its linked customer, reporting 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>' or 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' for whichever is missing, and still look for the customer when the account is missing. (restates APPA-REQ-F-136, APPA-REQ-F-137)
- **APPA-C23-N-03**: The system shall report any other failure to read account information as 'File Error: READ on <file> returned RESP <code>,RESP2 <code>', and stop the lookup when the customer link cannot be read. (restates APPA-REQ-F-138)
- **APPA-C23-N-04**: The system shall keep the first not-found message of a lookup rather than replace it with a later not-found message, but shall let a later read failure replace it. (restates APPA-REQ-F-139)
- **APPA-C23-N-05**: The system shall show the account's status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiry and reissue dates, and group id whenever the account or customer was found. (restates APPA-REQ-F-140)
- **APPA-C23-N-06**: The system shall show the customer's id, FICO score, date of birth, names, address, city, state, ZIP, country, both phone numbers, government-issued id, EFT account id and primary cardholder indicator when the customer is found, and blank customer fields with the customer error when it is not. (restates APPA-REQ-F-141, APPA-REQ-F-142)
- **APPA-C23-N-07**: The system shall show the customer's full Social Security number, unmasked, as NNN-NN-NNNN when the customer is found. (restates APPA-REQ-N-001)

## Requirements

### Requirement 1: APPA-REQ-F-134 (business rule)

**Business need (APPA-C23-N-01):** The system shall find the customer and card linked to an account from its account number, and stop with 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>' when the account has no such link.

**As built today:** When a valid account number has been entered, the system shall look up the card cross-reference by account number (file CXACAIX) and keep the customer id and card number linked to that account.

#### Acceptance criteria

1. When a valid account number has been entered, the system shall look up the card cross-reference by account number (file CXACAIX) and keep the customer id and card number linked to that account. (rules APPA-BR-169)
2. GIVEN Account number: 00000000001; Cross-reference record: customer 000000001, card 4111111111111111 WHEN the Account View processes these inputs THEN Customer 000000001 and card 4111111111111111 are kept for the next reads (APPA-C23-AC-01; APPA-BR-169)

### Requirement 2: APPA-REQ-F-135 (business rule)

**Business need (APPA-C23-N-01):** The system shall find the customer and card linked to an account from its account number, and stop with 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>' when the account has no such link.

**As built today:** If the account is not in the card cross-reference, then the system shall stop the lookup and show 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>'.

#### Acceptance criteria

1. If the account is not in the card cross-reference, then the system shall stop the lookup and show 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>'. (rules APPA-BR-170)
2. GIVEN Account 00000000099 has no card cross-reference entry WHEN The user searches for account 00000000099 on the Account View screen THEN The lookup stops without reading the account or customer, and 'Account:00000000099 not found in Cross ref file. Resp:<code> Reas:<code>' is shown (APPA-C23-AC-06; APPA-BR-170)

### Requirement 3: APPA-REQ-F-136 (business rule)

**Business need (APPA-C23-N-02):** The system shall load the account and its linked customer, reporting 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>' or 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' for whichever is missing, and still look for the customer when the account is missing.

**As built today:** When the cross-reference was found, the system shall read the account master (ACCTDAT) by account number and, if the account is not there, show 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>'.

#### Acceptance criteria

1. When the cross-reference was found, the system shall read the account master (ACCTDAT) by account number and, if the account is not there, show 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>'. (rules APPA-BR-171)
2. GIVEN Account 00000000011 has a cross-reference entry but no account record WHEN The user searches for account 00000000011 THEN 'Account:00000000011 not found in Acct Master file.Resp:<code> Reas:<code>' is shown (APPA-C23-AC-07; APPA-BR-171)

### Requirement 4: APPA-REQ-F-137 (business rule)

**Business need (APPA-C23-N-02):** The system shall load the account and its linked customer, reporting 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>' or 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' for whichever is missing, and still look for the customer when the account is missing.

**As built today:** When the cross-reference was found, the system shall read the customer master (CUSTDAT) by the customer id from the cross-reference, even when the account master read failed, and if the customer is not there show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>'.

#### Acceptance criteria

1. When the cross-reference was found, the system shall read the customer master (CUSTDAT) by the customer id from the cross-reference, even when the account master read failed, and if the customer is not there show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>'. (rules APPA-BR-172)
2. GIVEN Account master: no record; Customer master: found WHEN the Account View processes these inputs THEN Customer is still read; the account-not-found message is kept (APPA-C23-AC-02; APPA-BR-172)

### Requirement 5: APPA-REQ-F-138 (error handling)

**Business need (APPA-C23-N-03):** The system shall report any other failure to read account information as 'File Error: READ on <file> returned RESP <code>,RESP2 <code>', and stop the lookup when the customer link cannot be read.

**As built today:** If reading the card cross-reference, account master or customer master fails for any reason other than not found, then the system shall show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' naming CXACAIX, ACCTDAT or CUSTDAT, and a cross-reference failure shall stop the lookup.

#### Acceptance criteria

1. If reading the card cross-reference, account master or customer master fails for any reason other than not found, then the system shall show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' naming CXACAIX, ACCTDAT or CUSTDAT, and a cross-reference failure shall stop the lookup. (rules APPA-BR-173)
2. GIVEN Reading the card cross-reference fails for a reason other than not found WHEN The user searches for a valid account number THEN 'File Error: READ on CXACAIX returned RESP <code>,RESP2 <code>' is shown and neither the account nor the customer is read (APPA-C23-AC-08; APPA-BR-173)
3. GIVEN The cross-reference and account are read, but reading the customer fails for a reason other than not found WHEN The user searches for the account THEN 'File Error: READ on CUSTDAT returned RESP <code>,RESP2 <code>' is shown (APPA-C23-AC-09; APPA-BR-173)

### Requirement 6: APPA-REQ-F-139 (error handling)

**Business need (APPA-C23-N-04):** The system shall keep the first not-found message of a lookup rather than replace it with a later not-found message, but shall let a later read failure replace it.

**As built today:** While an earlier lookup step has already set a message, the system shall keep it rather than replace it with a later not-found message, but shall replace it with a later file error message.

#### Acceptance criteria

1. While an earlier lookup step has already set a message, the system shall keep it rather than replace it with a later not-found message, but shall replace it with a later file error message. (rules APPA-BR-174)
2. GIVEN Account 00000000011 is not in the account records and its customer 000000050 is not in the customer records WHEN The user searches for account 00000000011 THEN The message shown is 'Account:00000000011 not found in Acct Master file.Resp:<code> Reas:<code>', not the customer not-found message (APPA-C23-AC-10; APPA-BR-174)
3. GIVEN Account 00000000011 is not in the account records, and reading its customer fails for a reason other than not found WHEN The user searches for account 00000000011 THEN The message shown is 'File Error: READ on CUSTDAT returned RESP <code>,RESP2 <code>' (APPA-C23-AC-11; APPA-BR-174)

### Requirement 7: APPA-REQ-F-140 (formatting)

**Business need (APPA-C23-N-05):** The system shall show the account's status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiry and reissue dates, and group id whenever the account or customer was found.

**As built today:** When the account or the customer was found, the system shall show the account status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiry and reissue dates, and group id.

#### Acceptance criteria

1. When the account or the customer was found, the system shall show the account status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiry and reissue dates, and group id. (rules APPA-BR-175)
2. GIVEN Account master: found, status Y, balance 1500.00, credit limit 5000.00 WHEN the Account View processes these inputs THEN Status 'Y', balance 1500.00 and credit limit 5000.00 are shown (APPA-C23-AC-03; APPA-BR-175)

### Requirement 8: APPA-REQ-F-141 (formatting)

**Business need (APPA-C23-N-06):** The system shall show the customer's id, FICO score, date of birth, names, address, city, state, ZIP, country, both phone numbers, government-issued id, EFT account id and primary cardholder indicator when the customer is found, and blank customer fields with the customer error when it is not.

**As built today:** When the customer linked to the requested account is found in the customer master, the system shall show the customer id, FICO score, date of birth, first, middle and last name, address lines, city, state, ZIP, country, both phone numbers, government-issued id, EFT account id and primary cardholder indicator.

#### Acceptance criteria

1. When the customer linked to the requested account is found in the customer master, the system shall show the customer id, FICO score, date of birth, first, middle and last name, address lines, city, state, ZIP, country, both phone numbers, government-issued id, EFT account id and primary cardholder indicator. (rules APPA-BR-176, APPA-BR-177)
2. GIVEN Customer number: 000000001; FICO score: 720; Last name: Smith WHEN the Account View screen processes these inputs THEN The screen shows customer 000000001, FICO 720 and last name Smith with the rest of the customer's details. (APPA-C23-AC-04; APPA-BR-177)
3. GIVEN Customer record: not found WHEN the Account View screen processes these inputs THEN The customer section of the screen is left empty. (APPA-C23-AC-05; APPA-BR-177)

### Requirement 9: APPA-REQ-N-001 (business rule)

**Business need (APPA-C23-N-07):** The system shall show the customer's full Social Security number, unmasked, as NNN-NN-NNNN when the customer is found.

**As built today:** When the customer linked to the requested account is found in the customer master, the system shall show the customer's full Social Security number, unmasked, formatted as NNN-NN-NNNN.

#### Acceptance criteria

1. When the customer linked to the requested account is found in the customer master, the system shall show the customer's full Social Security number, unmasked, formatted as NNN-NN-NNNN. (rules APPA-BR-178, APPA-BR-179)
2. GIVEN The customer linked to the requested account is found and has SSN 123456789 WHEN The account is displayed THEN The SSN is shown in full, unmasked, as '123-45-6789' (APPA-C23-AC-12; APPA-BR-178, APPA-BR-179)

### Requirement 10: APPA-REQ-F-142 (formatting)

**Business need (APPA-C23-N-06):** The system shall show the customer's id, FICO score, date of birth, names, address, city, state, ZIP, country, both phone numbers, government-issued id, EFT account id and primary cardholder indicator when the customer is found, and blank customer fields with the customer error when it is not.

**As built today:** When the account was found but the customer was not, the system shall show the account details with all customer fields blank, together with the error message from the failed customer read.

#### Acceptance criteria

1. When the account was found but the customer was not, the system shall show the account details with all customer fields blank, together with the error message from the failed customer read. (rules APPA-BR-180)
2. GIVEN Account 00000000011 is found but its customer 000000050 is not WHEN The account is displayed THEN The account details are shown, every customer field is blank, and 'CustId:000000050 not found in customer master.Resp: <code> REAS:<code>' is shown (APPA-C23-AC-13; APPA-BR-180)

## Screens and components

### Account (S-ACCOUNT-VIEW)

Look up an account by number and see the account, its balances and its customer together, with the next actions (update, pay) one click away.

Prototype: `ui-reference/index.html#/S-ACCOUNT-VIEW`. Replaces the legacy screens CACTVWA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Show account | button | Looks up the cross-reference, account and customer; only Enter and the buttons act |  |  | APPA-REQ-F-134 |
| Lookup result | message | Error: 'Account:<account> not found in Cross ref file.', 'Account:<account> not found in Acct Master file.', 'CustId:<customer id> not found in customer master.' or the file error; the first not-found message is kept |  |  | APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-142 |
| Account | section | Status, open, expiry and reissue dates, account group |  |  | APPA-REQ-F-140 |
| Customer | section | Blank, with the lookup message, when the customer is not found |  |  | APPA-REQ-F-141, APPA-REQ-F-142 |
| SSN | display | NNN-NN-NNNN, masked to the last four digits until Reveal SSN is pressed (the legacy showed it in full) |  |  | APPA-REQ-N-001 |


## Data models

#### CSMSG02Y

File record of COACTVWC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CVACT01Y

File record of COACTVWC. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COACTVWC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCUS01Y

File record of COACTVWC. Source: `app/cpy/CVCUS01Y.cpy`.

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

- COCOM01Y (working storage of COACTVWC): see data-contracts.md.
- COTTL01Y (working storage of COACTVWC): see data-contracts.md.
- CSDAT01Y (working storage of COACTVWC): see data-contracts.md.
- CSMSG01Y (working storage of COACTVWC): see data-contracts.md.
- CSSTRPFY (working storage of COACTVWC): see data-contracts.md.
- CSUSR01Y (working storage of COACTVWC): see data-contracts.md.
- CVACT02Y (working storage of COACTVWC): see data-contracts.md.
- CVCRD01Y (working storage of COACTVWC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-169 | Orchestrate account and customer retrieval | business rule | WHEN a valid account number has been entered, THE Account View SHALL look up the card cross-reference by account number (file CXACAIX) and keep the customer id and card number linked to that account. | high | app/cbl/COACTVWC.cbl:687-718, app/cbl/COACTVWC.cbl:723-769, app/cbl/COACTVWC.cbl:774-819, app/cbl/COACTVWC.cbl:825-868 |
| APPA-BR-170 | Look up customer via card cross-reference | business rule | WHEN the account is not in the card cross-reference, THE Account View SHALL stop the lookup and show 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>'. | high | app/cbl/COACTVWC.cbl:687-718, app/cbl/COACTVWC.cbl:723-769, app/cbl/COACTVWC.cbl:774-819, app/cbl/COACTVWC.cbl:825-868 |
| APPA-BR-171 | Read account master record | business rule | WHEN the cross-reference was found, THE Account View SHALL read the account master (ACCTDAT) by account number and, if the account is not there, show 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>'. | high | app/cbl/COACTVWC.cbl:687-718, app/cbl/COACTVWC.cbl:723-769, app/cbl/COACTVWC.cbl:774-819, app/cbl/COACTVWC.cbl:825-868 |
| APPA-BR-172 | Read customer master record | business rule | WHEN the cross-reference was found, THE Account View SHALL read the customer master (CUSTDAT) by the customer id from the cross-reference, even when the account master read failed, and if the customer is not there show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>'. | high | app/cbl/COACTVWC.cbl:687-718, app/cbl/COACTVWC.cbl:723-769, app/cbl/COACTVWC.cbl:774-819, app/cbl/COACTVWC.cbl:825-868 |
| APPA-BR-173 | Look up customer via card cross-reference | error handling | WHEN reading the card cross-reference, account master or customer master fails for any reason other than not found, THE Account View SHALL show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' naming CXACAIX, ACCTDAT or CUSTDAT; a cross-reference failure stops the lookup. | high | app/cbl/COACTVWC.cbl:687-718, app/cbl/COACTVWC.cbl:723-769, app/cbl/COACTVWC.cbl:774-819, app/cbl/COACTVWC.cbl:825-868 |
| APPA-BR-174 | Account view lookup chain: card cross-reference, then account master, then customer master | error handling | WHEN an earlier step has already set a message, THE Account View SHALL keep it rather than replace it with a later not-found message, but a later file error message SHALL replace it. | high | app/cbl/COACTVWC.cbl:687-718, app/cbl/COACTVWC.cbl:723-769, app/cbl/COACTVWC.cbl:774-819, app/cbl/COACTVWC.cbl:825-868 |
| APPA-BR-175 | Display account financial details | formatting | WHEN the account or the customer was found, THE Account View SHALL show the account status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiry and reissue dates, and group id. | high | app/cbl/COACTVWC.cbl:460-525, app/cbl/COACTVWC.cbl:532, app/cbl/COACTVWC.cbl:394-395, app/cbl/COACTVWC.cbl:825-858 |
| APPA-BR-176 | Which account and customer details are displayed | formatting | WHEN the customer was found, THE Account View SHALL show the customer id, SSN, FICO score, date of birth, first, middle and last name, address lines, state, ZIP, country, both phone numbers, government id, EFT account and primary-cardholder flag. | high | app/cbl/COACTVWC.cbl:460-525, app/cbl/COACTVWC.cbl:532, app/cbl/COACTVWC.cbl:394-395, app/cbl/COACTVWC.cbl:825-858 |
| APPA-BR-177 | Display customer personal details | formatting | WHEN the customer linked to the requested account is found in the customer master (FOUND-CUST-IN-MASTER), THE Account View screen SHALL show the customer number, FICO score, date of birth, first, middle and last name, address lines, city, state, ZIP, country, both phone numbers, government-issued id, EFT account id and primary cardholder indicator. | high | app/cbl/COACTVWC.cbl:493-523, app/cpy/CVCUS01Y.cpy:17, app/cbl/COACTVWC.cbl:825-838 |
| APPA-BR-178 | Which account and customer details are displayed | business rule | WHEN the customer was found, THE Account View SHALL show the customer's full Social Security number unmasked, formatted as NNN-NN-NNNN. | high | app/cbl/COACTVWC.cbl:460-525, app/cbl/COACTVWC.cbl:532, app/cbl/COACTVWC.cbl:394-395, app/cbl/COACTVWC.cbl:825-858 |
| APPA-BR-179 | Display customer personal details | business rule | WHEN the customer linked to the requested account is found in the customer master, THE Account View screen SHALL show the customer's full Social Security Number, unmasked, formatted as NNN-NN-NNNN. | high | app/cbl/COACTVWC.cbl:493-523, app/cpy/CVCUS01Y.cpy:17, app/cbl/COACTVWC.cbl:825-838 |
| APPA-BR-180 | Which account and customer details are displayed | formatting | WHEN the account was found but the customer was not, THE Account View SHALL show the account details with all customer fields blank, together with the error message from the failed customer read. | high | app/cbl/COACTVWC.cbl:460-525, app/cbl/COACTVWC.cbl:532, app/cbl/COACTVWC.cbl:394-395, app/cbl/COACTVWC.cbl:825-858 |

### Worked examples

- APPA-BR-169: Account number = 00000000001; Cross-reference record = customer 000000001, card 4111111111111111 → Customer 000000001 and card 4111111111111111 are kept for the next reads
- APPA-BR-172: Account master = no record; Customer master = found → Customer is still read; the account-not-found message is kept
- APPA-BR-175: Account master = found, status Y, balance 1500.00, credit limit 5000.00 → Status 'Y', balance 1500.00 and credit limit 5000.00 are shown
- APPA-BR-177: Customer number = 000000001; FICO score = 720; Last name = Smith → The screen shows customer 000000001, FICO 720 and last name Smith with the rest of the customer's details.
- APPA-BR-177: Customer record = not found → The customer section of the screen is left empty.

## Decision tables

#### Account View result by record found

| Account in card cross-reference | Account in account master | Customer in customer master | What the Account View shows | Rule |
|---|---|---|---|---|
| No | - | - | Lookup stopped; 'Account:<account> not found in Cross ref file...' | APPA-BR-170 |
| Yes | Yes | Yes | Account financial details and customer details shown | APPA-BR-175 |
| Yes | Yes | No | Account details with all customer fields blank, plus the customer not-found message | APPA-BR-180 |
| Yes | No | Yes | Customer still read; account financial details section and customer details shown, with the 'not found in Acct Master file' message kept | APPA-BR-172 |
| Yes | No | No | Earlier 'not found in Acct Master file' message kept rather than replaced by the customer not-found message | APPA-BR-174 |
| Yes | No | No | **Gap:** No rule says whether any account or customer details are shown when neither the account nor the customer is found. | |
| Yes | No | Yes | **Gap:** R55 shows account financial details when only the customer was found; no rule says what values those fields hold when the account was not found. | |


## Design notes

None.

## Open questions

- SME-073: On the account view screen, if the account is not found, should the system stop and not go on to look up the customer? Because of a mismatched message, the legacy code may continue to the customer lookup. (Product owner, account servicing) On APPA-BR-173, APPA-BR-172, APPA-BR-175, APPA-BR-179.
- SME-074: On the account view screen, the error message says the account number must be a non-zero 11-digit number, but only numeric and non-zero are checked. Should exactly 11 digits be required, and should the message keep its current wording, including the double space? (Product owner, account servicing) On APPA-BR-173, APPA-BR-172, APPA-BR-175, APPA-BR-179.
- SME-075: On the account view screen, when no account number is entered, the system sets two different messages: 'Account number not provided' and 'No input received'. Which one should the operator see? (Business analyst) On APPA-BR-173, APPA-BR-172, APPA-BR-175, APPA-BR-179.
- SME-076: On the account view screen, should account details be shown only when the account record is found? Today they also show when only the customer record is found, and they show next to a 'customer not found' or customer-file error message. (Product owner, account servicing) On APPA-BR-173, APPA-BR-172, APPA-BR-175, APPA-BR-180, APPA-BR-179.
- SME-077: The account view screen shows the customer's full Social Security number to anyone who can open it. Should it be masked, for example as ***-**-6789? (Information security / compliance officer) On APPA-BR-179.
- SME-078: How critical is the account view lookup (card cross-reference, then the account, then the customer)? Is it core to the system's purpose, or a rule that is costly only if it goes wrong? (Business analyst) On APPA-BR-174.
- DEF-040: Is this intended? When the account is missing from the account master but present in the cross-reference, the lookup does not stop: the customer master is still read and, if found, the screen shows customer details next to empty account fields, with the account-not-found message. (Subject-matter expert) On APPA-BR-173, APPA-BR-172, APPA-BR-174.
- DEF-093: Is this intended? Because the account-not-found case does not stop the lookup, a customer found for an account missing from the account master makes the screen show the account fields from an unread account record alongside the customer details. (Subject-matter expert) On APPA-BR-175, APPA-BR-180.
- DEF-094: Confirm this is deliberate: The full nine-digit SSN is shown on screen with no masking; the commented-out direct move shows that the full formatted value was chosen on purpose. (Subject-matter expert) On APPA-BR-179.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).
