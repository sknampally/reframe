# Requirements: Look up and display account and customer details (APPA-C23)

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
