# Feature specification: Fetch account and customer for update

**Feature:** APPA-C17 · Account Profile and Payment Administration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (APPA-C17)

As a staff user, I want to bring up an account and its customer by account number on the account update screen, so that I can review and edit their profile.

Loads an account and its customer by account number for editing. It goes from the account to its customer and card, then reads the account and the customer. Cancelling reloads the stored values and drops unsaved edits. It must never show details for an account with no customer link or with a missing customer, and must say clearly which lookup failed.

**Acceptance scenarios:**

1. **Given** Account number: 00000000042; Cross-reference: customer 000000042, card 4111111111111111; Account and customer records: both exist, **when** the Account Update screen processes these inputs, **then** The account and customer details are fetched, kept as the snapshot that later edits are compared against, and shown for update. (APPA-C17-AC-01)
2. **Given** Screen state: no account fetched; Account number: 00000000001 (exists, customer found); Key: Enter, **when** the account update screen processes these inputs, **then** Account and customer details are shown for editing (state 'S'). (APPA-C17-AC-02)
3. **Given** Screen state: 'N' (changes validated, awaiting F5); Key: F12, **when** the account update screen processes these inputs, **then** The stored account and customer are re-read and shown unchanged in state 'S'; the pending edits are discarded. (APPA-C17-AC-03)
4. **Given** Account number 00000000099 has no card cross-reference entry, **when** The user enters 00000000099 on the Update account screen to fetch it, **then** The message 'Account:00000000099 not found in Cross ref file. Resp:<code> Reas:<code>' is shown, no account or customer is read, and no details are shown (APPA-C17-AC-04)
5. **Given** Account number 00000000011 has a cross-reference entry for a customer that exists, but no account record, **when** The user fetches account 00000000011 for update, **then** 'Account:00000000011 not found in Acct Master file.Resp:<code> Reas:<code>' is shown, the customer is still read, and the details are shown (APPA-C17-AC-05)
6. **Given** Account 00000000011 is in the cross-reference and the account records, but its customer id 000000050 is not in the customer records, **when** The user fetches account 00000000011 for update, **then** 'CustId:000000050 not found in customer master.Resp: <code> REAS:<code>' is shown and the details are not shown (APPA-C17-AC-06)
7. **Given** Neither the account record nor the customer record is found, so the account not-found message is already set, **when** The user fetches the account for update, **then** The account not-found message stays as the message shown, and the details are not shown (APPA-C17-AC-07)
8. **Given** Reading the account records fails for a reason other than not found, **when** The user fetches an account for update, **then** 'File Error: READ on ACCTDAT returned RESP <code>,RESP2 <code>' is shown and the lookup is treated as failed (APPA-C17-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C17-N-01**: The system shall find an account's customer and card from the account number, then load the account and that customer, so that their details can be shown for editing. (restates APPA-REQ-F-090)
- **APPA-C17-N-02**: The system shall reload the stored account and customer details whenever a new account number is entered or the user cancels their changes, dropping any unsaved edits. (restates APPA-REQ-F-091)
- **APPA-C17-N-03**: The system shall not show details for an account that has no customer link, and shall report it with 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>'. (restates APPA-REQ-F-092)
- **APPA-C17-N-04**: The system shall report an account missing from the account records with 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', and still show the details if the customer is found. (restates APPA-REQ-F-093)
- **APPA-C17-N-05**: The system shall not show details when the linked customer is missing, and shall report it with 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' unless an earlier message is already shown. (restates APPA-REQ-F-094)
- **APPA-C17-N-06**: The system shall treat any other failure to read the customer link, account or customer as a failed lookup, and report it with 'File Error: READ on <file> returned RESP <code>,RESP2 <code>'. (restates APPA-REQ-F-095)

## Requirements

### Functional requirements

- **APPA-REQ-F-090** (business rule): The system shall find an account's customer and card from the account number, then load the account and that customer, so that their details can be shown for editing. *As built today:* When a valid account number is submitted to fetch an account for update, or the user presses F12 to cancel changes, the system shall look up the card cross-reference by account number to get the customer id and card number, then read the account master, then read the customer master by that customer id. Rules: APPA-BR-121.
- **APPA-REQ-F-091** (business rule): The system shall reload the stored account and customer details whenever a new account number is entered or the user cancels their changes, dropping any unsaved edits. *As built today:* When no account is yet on screen and the user enters a valid account number, or the user presses F12 after details were shown, the system shall read the account and customer records again and, when the customer is found, show the details for editing (state 'S'), dropping any unsaved edits. Rules: APPA-BR-122.
- **APPA-REQ-F-092** (business rule): The system shall not show details for an account that has no customer link, and shall report it with 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>'. *As built today:* If the account number is not in the card cross-reference, then the system shall show 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>', stop the lookup and not show the details. Rules: APPA-BR-123.
- **APPA-REQ-F-093** (business rule): The system shall report an account missing from the account records with 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', and still show the details if the customer is found. *As built today:* If the account number is not in the account master, then the system shall show 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', still read the customer and, if the customer is found, show the details screen. Rules: APPA-BR-124.
- **APPA-REQ-F-094** (business rule): The system shall not show details when the linked customer is missing, and shall report it with 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' unless an earlier message is already shown. *As built today:* If the customer named in the cross-reference is not in the customer master, then the system shall show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' (unless an earlier message is already set) and not show the details. Rules: APPA-BR-125.
- **APPA-REQ-F-095** (error handling): The system shall treat any other failure to read the customer link, account or customer as a failed lookup, and report it with 'File Error: READ on <file> returned RESP <code>,RESP2 <code>'. *As built today:* If a read of the cross-reference (CXACAIX), account master (ACCTDAT) or customer master (CUSTDAT) fails for a reason other than not found, then the system shall show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' and treat the lookup as failed. Rules: APPA-BR-126.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| APPA-BR-121 | Retrieve account and customer for update | business rule | WHEN a valid account number is submitted to fetch an account for update (or the user presses F12 to cancel changes), THE Account Update screen SHALL look up the card cross-reference by account number to get the customer id and card number, then read the account master, then read the customer master by that customer id. | high | app/cbl/COACTUPC.cbl:3608-3649, app/cbl/COACTUPC.cbl:3650-3699, app/cbl/COACTUPC.cbl:3700-3749, app/cbl/COACTUPC.cbl:3751-3798 |
| APPA-BR-122 | Fetch account details for editing | business rule | WHEN no account is yet on screen and the user enters a valid account number, or the user presses F12 after details were shown, THE account update screen SHALL read the account and customer records again and, when the customer is found, show the details for editing (state 'S'), dropping any unsaved edits. | high | app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:897-910, app/cbl/COACTUPC.cbl:975-1016, app/cbl/COACTUPC.cbl:1429-1475 |
| APPA-BR-123 | Look up customer via card cross-reference | business rule | WHEN the account number is not in the card cross-reference, THE Account Update screen SHALL show 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>', stop the lookup and not show the details. | high | app/cbl/COACTUPC.cbl:3608-3649, app/cbl/COACTUPC.cbl:3650-3699, app/cbl/COACTUPC.cbl:3700-3749, app/cbl/COACTUPC.cbl:3751-3798 |
| APPA-BR-124 | Read account master record | business rule | WHEN the account number is not in the account master, THE Account Update screen SHALL show 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', but it SHALL still read the customer and, if the customer is found, show the details screen. | high | app/cbl/COACTUPC.cbl:3608-3649, app/cbl/COACTUPC.cbl:3650-3699, app/cbl/COACTUPC.cbl:3700-3749, app/cbl/COACTUPC.cbl:3751-3798 |
| APPA-BR-125 | Read customer master record | business rule | WHEN the customer named in the cross-reference is not in the customer master, THE Account Update screen SHALL show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' (unless an earlier message is already set) and not show the details. | high | app/cbl/COACTUPC.cbl:3608-3649, app/cbl/COACTUPC.cbl:3650-3699, app/cbl/COACTUPC.cbl:3700-3749, app/cbl/COACTUPC.cbl:3751-3798 |
| APPA-BR-126 | Look up customer via card cross-reference | error handling | WHEN a read of the cross-reference (CXACAIX), account master (ACCTDAT) or customer master (CUSTDAT) fails for a reason other than not found, THE Account Update screen SHALL show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' and treat the lookup as failed. | high | app/cbl/COACTUPC.cbl:3608-3649, app/cbl/COACTUPC.cbl:3650-3699, app/cbl/COACTUPC.cbl:3700-3749, app/cbl/COACTUPC.cbl:3751-3798 |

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

- SME-072: Do the stages of an account update as described (find the account, edit, validate, confirm, save) and the moves between them match how account updates should work? (Business analyst) On APPA-BR-122.
- DEF-039: Is this intended? After the account master read fails, the lookup does not stop: the check tests a message ('Did not find this account in account master file') whose SET is commented out, so the customer is still read and, if found, the fetched data is stored and the details screen is shown for an account that is not in the account master. The same dead check follows the customer read, so the store step runs even when the customer is missing (details are then hidden because the customer-found flag is not set). (Subject-matter expert) On APPA-BR-125, APPA-BR-126.
- DEF-056: Is this intended? When F5 save cannot lock the customer record (or any save error arrives while another message is already set), the save outcome matches none of the lock, update-failed or changed-by-someone cases and falls to 'otherwise', so the screen is marked 'C' and shows 'Changes committed to database' although nothing was rewritten. Separately, the decision's branch for state 'C' is unreachable because the main program resets 'C' first. (Subject-matter expert) On APPA-BR-122.

### Decision table gaps

None.
