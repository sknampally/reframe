# Feature specification: Look up and display account and customer details

**Feature:** APPA-C23 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C23)

As a staff user or cardholder, I want to see an account's financial details and its customer's personal details by account number, so that I can review the account profile.

Shows an account's financial details and its customer's personal details, looked up by account number through the customer and card linked to the account. It must show whatever was found and report precisely what was not. It must not lose the first problem it reports. It shows the customer's full Social Security number, a compliance point the team must handle deliberately.

**Acceptance scenarios:**

1. **Given** Account number: 00000000001; Cross-reference record: customer 000000001, card 4111111111111111, **when** the Account View processes these inputs, **then** Customer 000000001 and card 4111111111111111 are kept for the next reads (APPA-C23-AC-01)
2. **Given** Account master: no record; Customer master: found, **when** the Account View processes these inputs, **then** Customer is still read; the account-not-found message is kept (APPA-C23-AC-02)
3. **Given** Account master: found, status Y, balance 1500.00, credit limit 5000.00, **when** the Account View processes these inputs, **then** Status 'Y', balance 1500.00 and credit limit 5000.00 are shown (APPA-C23-AC-03)
4. **Given** Customer number: 000000001; FICO score: 720; Last name: Smith, **when** the Account View screen processes these inputs, **then** The screen shows customer 000000001, FICO 720 and last name Smith with the rest of the customer's details. (APPA-C23-AC-04)
5. **Given** Customer record: not found, **when** the Account View screen processes these inputs, **then** The customer section of the screen is left empty. (APPA-C23-AC-05)
6. **Given** Account 00000000099 has no card cross-reference entry, **when** The user searches for account 00000000099 on the Account View screen, **then** The lookup stops without reading the account or customer, and 'Account:00000000099 not found in Cross ref file. Resp:<code> Reas:<code>' is shown (APPA-C23-AC-06)
7. **Given** Account 00000000011 has a cross-reference entry but no account record, **when** The user searches for account 00000000011, **then** 'Account:00000000011 not found in Acct Master file.Resp:<code> Reas:<code>' is shown (APPA-C23-AC-07)
8. **Given** Reading the card cross-reference fails for a reason other than not found, **when** The user searches for a valid account number, **then** 'File Error: READ on CXACAIX returned RESP <code>,RESP2 <code>' is shown and neither the account nor the customer is read (APPA-C23-AC-08)
9. **Given** The cross-reference and account are read, but reading the customer fails for a reason other than not found, **when** The user searches for the account, **then** 'File Error: READ on CUSTDAT returned RESP <code>,RESP2 <code>' is shown (APPA-C23-AC-09)
10. **Given** Account 00000000011 is not in the account records and its customer 000000050 is not in the customer records, **when** The user searches for account 00000000011, **then** The message shown is 'Account:00000000011 not found in Acct Master file.Resp:<code> Reas:<code>', not the customer not-found message (APPA-C23-AC-10)
11. **Given** Account 00000000011 is not in the account records, and reading its customer fails for a reason other than not found, **when** The user searches for account 00000000011, **then** The message shown is 'File Error: READ on CUSTDAT returned RESP <code>,RESP2 <code>' (APPA-C23-AC-11)
12. **Given** The customer linked to the requested account is found and has SSN 123456789, **when** The account is displayed, **then** The SSN is shown in full, unmasked, as '123-45-6789' (APPA-C23-AC-12)
13. **Given** Account 00000000011 is found but its customer 000000050 is not, **when** The account is displayed, **then** The account details are shown, every customer field is blank, and 'CustId:000000050 not found in customer master.Resp: <code> REAS:<code>' is shown (APPA-C23-AC-13)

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

### Functional requirements

- **APPA-REQ-F-134** (business rule): The system shall find the customer and card linked to an account from its account number, and stop with 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>' when the account has no such link. *As built today:* When a valid account number has been entered, the system shall look up the card cross-reference by account number (file CXACAIX) and keep the customer id and card number linked to that account. Rules: APPA-BR-169.
- **APPA-REQ-F-135** (business rule): The system shall find the customer and card linked to an account from its account number, and stop with 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>' when the account has no such link. *As built today:* If the account is not in the card cross-reference, then the system shall stop the lookup and show 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>'. Rules: APPA-BR-170.
- **APPA-REQ-F-136** (business rule): The system shall load the account and its linked customer, reporting 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>' or 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' for whichever is missing, and still look for the customer when the account is missing. *As built today:* When the cross-reference was found, the system shall read the account master (ACCTDAT) by account number and, if the account is not there, show 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>'. Rules: APPA-BR-171.
- **APPA-REQ-F-137** (business rule): The system shall load the account and its linked customer, reporting 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>' or 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' for whichever is missing, and still look for the customer when the account is missing. *As built today:* When the cross-reference was found, the system shall read the customer master (CUSTDAT) by the customer id from the cross-reference, even when the account master read failed, and if the customer is not there show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>'. Rules: APPA-BR-172.
- **APPA-REQ-F-138** (error handling): The system shall report any other failure to read account information as 'File Error: READ on <file> returned RESP <code>,RESP2 <code>', and stop the lookup when the customer link cannot be read. *As built today:* If reading the card cross-reference, account master or customer master fails for any reason other than not found, then the system shall show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' naming CXACAIX, ACCTDAT or CUSTDAT, and a cross-reference failure shall stop the lookup. Rules: APPA-BR-173.
- **APPA-REQ-F-139** (error handling): The system shall keep the first not-found message of a lookup rather than replace it with a later not-found message, but shall let a later read failure replace it. *As built today:* While an earlier lookup step has already set a message, the system shall keep it rather than replace it with a later not-found message, but shall replace it with a later file error message. Rules: APPA-BR-174.
- **APPA-REQ-F-140** (formatting): The system shall show the account's status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiry and reissue dates, and group id whenever the account or customer was found. *As built today:* When the account or the customer was found, the system shall show the account status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiry and reissue dates, and group id. Rules: APPA-BR-175.
- **APPA-REQ-F-141** (formatting): The system shall show the customer's id, FICO score, date of birth, names, address, city, state, ZIP, country, both phone numbers, government-issued id, EFT account id and primary cardholder indicator when the customer is found, and blank customer fields with the customer error when it is not. *As built today:* When the customer linked to the requested account is found in the customer master, the system shall show the customer id, FICO score, date of birth, first, middle and last name, address lines, city, state, ZIP, country, both phone numbers, government-issued id, EFT account id and primary cardholder indicator. Rules: APPA-BR-176, APPA-BR-177.
- **APPA-REQ-N-001** (business rule): The system shall show the customer's full Social Security number, unmasked, as NNN-NN-NNNN when the customer is found. *As built today:* When the customer linked to the requested account is found in the customer master, the system shall show the customer's full Social Security number, unmasked, formatted as NNN-NN-NNNN. Rules: APPA-BR-178, APPA-BR-179.
- **APPA-REQ-F-142** (formatting): The system shall show the customer's id, FICO score, date of birth, names, address, city, state, ZIP, country, both phone numbers, government-issued id, EFT account id and primary cardholder indicator when the customer is found, and blank customer fields with the customer error when it is not. *As built today:* When the account was found but the customer was not, the system shall show the account details with all customer fields blank, together with the error message from the failed customer read. Rules: APPA-BR-180.

### Business rules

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

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVACT02Y (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-073: On the account view screen, if the account is not found, should the system stop and not go on to look up the customer? Because of a mismatched message, the legacy code may continue to the customer lookup. (Product owner, account servicing) On APPA-BR-173, APPA-BR-172, APPA-BR-175, APPA-BR-179.
- SME-074: On the account view screen, the error message says the account number must be a non-zero 11-digit number, but only numeric and non-zero are checked. Should exactly 11 digits be required, and should the message keep its current wording, including the double space? (Product owner, account servicing) On APPA-BR-173, APPA-BR-172, APPA-BR-175, APPA-BR-179.
- SME-075: On the account view screen, when no account number is entered, the system sets two different messages: 'Account number not provided' and 'No input received'. Which one should the operator see? (Business analyst) On APPA-BR-173, APPA-BR-172, APPA-BR-175, APPA-BR-179.
- SME-076: On the account view screen, should account details be shown only when the account record is found? Today they also show when only the customer record is found, and they show next to a 'customer not found' or customer-file error message. (Product owner, account servicing) On APPA-BR-173, APPA-BR-172, APPA-BR-175, APPA-BR-180, APPA-BR-179.
- SME-077: The account view screen shows the customer's full Social Security number to anyone who can open it. Should it be masked, for example as ***-**-6789? (Information security / compliance officer) On APPA-BR-179.
- SME-078: How critical is the account view lookup (card cross-reference, then the account, then the customer)? Is it core to the system's purpose, or a rule that is costly only if it goes wrong? (Business analyst) On APPA-BR-174.
- DEF-040: Is this intended? When the account is missing from the account master but present in the cross-reference, the lookup does not stop: the customer master is still read and, if found, the screen shows customer details next to empty account fields, with the account-not-found message. (Subject-matter expert) On APPA-BR-173, APPA-BR-172, APPA-BR-174.
- DEF-093: Is this intended? Because the account-not-found case does not stop the lookup, a customer found for an account missing from the account master makes the screen show the account fields from an unread account record alongside the customer details. (Subject-matter expert) On APPA-BR-175, APPA-BR-180.
- DEF-094: Confirm this is deliberate: The full nine-digit SSN is shown on screen with no masking; the commented-out direct move shows that the full formatted value was chosen on purpose. (Subject-matter expert) On APPA-BR-179.

### Decision table gaps

- Account View result by record found: No rule says whether any account or customer details are shown when neither the account nor the customer is found.
- Account View result by record found: R55 shows account financial details when only the customer was found; no rule says what values those fields hold when the account was not found.
