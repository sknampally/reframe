# Requirements: Fetch account and customer for update (APPA-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk high

## Introduction

Loads an account and its customer by account number for editing. It goes from the account to its customer and card, then reads the account and the customer. Cancelling reloads the stored values and drops unsaved edits. It must never show details for an account with no customer link or with a missing customer, and must say clearly which lookup failed.

**User story:** As a staff user, I want to bring up an account and its customer by account number on the account update screen, so that I can review and edit their profile.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C17-N-01**: The system shall find an account's customer and card from the account number, then load the account and that customer, so that their details can be shown for editing. (restates APPA-REQ-F-090)
- **APPA-C17-N-02**: The system shall reload the stored account and customer details whenever a new account number is entered or the user cancels their changes, dropping any unsaved edits. (restates APPA-REQ-F-091)
- **APPA-C17-N-03**: The system shall not show details for an account that has no customer link, and shall report it with 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>'. (restates APPA-REQ-F-092)
- **APPA-C17-N-04**: The system shall report an account missing from the account records with 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', and still show the details if the customer is found. (restates APPA-REQ-F-093)
- **APPA-C17-N-05**: The system shall not show details when the linked customer is missing, and shall report it with 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' unless an earlier message is already shown. (restates APPA-REQ-F-094)
- **APPA-C17-N-06**: The system shall treat any other failure to read the customer link, account or customer as a failed lookup, and report it with 'File Error: READ on <file> returned RESP <code>,RESP2 <code>'. (restates APPA-REQ-F-095)

## Requirements

### Requirement 1: APPA-REQ-F-090 (business rule)

**Business need (APPA-C17-N-01):** The system shall find an account's customer and card from the account number, then load the account and that customer, so that their details can be shown for editing.

**As built today:** When a valid account number is submitted to fetch an account for update, or the user presses F12 to cancel changes, the system shall look up the card cross-reference by account number to get the customer id and card number, then read the account master, then read the customer master by that customer id.

#### Acceptance criteria

1. When a valid account number is submitted to fetch an account for update, or the user presses F12 to cancel changes, the system shall look up the card cross-reference by account number to get the customer id and card number, then read the account master, then read the customer master by that customer id. (rules APPA-BR-121)
2. GIVEN Account number: 00000000042; Cross-reference: customer 000000042, card 4111111111111111; Account and customer records: both exist WHEN the Account Update screen processes these inputs THEN The account and customer details are fetched, kept as the snapshot that later edits are compared against, and shown for update. (APPA-C17-AC-01; APPA-BR-121) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-091 (business rule)

**Business need (APPA-C17-N-02):** The system shall reload the stored account and customer details whenever a new account number is entered or the user cancels their changes, dropping any unsaved edits.

**As built today:** When no account is yet on screen and the user enters a valid account number, or the user presses F12 after details were shown, the system shall read the account and customer records again and, when the customer is found, show the details for editing (state 'S'), dropping any unsaved edits.

#### Acceptance criteria

1. When no account is yet on screen and the user enters a valid account number, or the user presses F12 after details were shown, the system shall read the account and customer records again and, when the customer is found, show the details for editing (state 'S'), dropping any unsaved edits. (rules APPA-BR-122)
2. GIVEN Screen state: no account fetched; Account number: 00000000001 (exists, customer found); Key: Enter WHEN the account update screen processes these inputs THEN Account and customer details are shown for editing (state 'S'). (APPA-C17-AC-02; APPA-BR-122) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Screen state: 'N' (changes validated, awaiting F5); Key: F12 WHEN the account update screen processes these inputs THEN The stored account and customer are re-read and shown unchanged in state 'S'; the pending edits are discarded. (APPA-C17-AC-03; APPA-BR-122) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: APPA-REQ-F-092 (business rule)

**Business need (APPA-C17-N-03):** The system shall not show details for an account that has no customer link, and shall report it with 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>'.

**As built today:** If the account number is not in the card cross-reference, then the system shall show 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>', stop the lookup and not show the details.

#### Acceptance criteria

1. If the account number is not in the card cross-reference, then the system shall show 'Account:<account number> not found in Cross ref file. Resp:<code> Reas:<code>', stop the lookup and not show the details. (rules APPA-BR-123)
2. GIVEN Account number 00000000099 has no card cross-reference entry WHEN The user enters 00000000099 on the Update account screen to fetch it THEN The message 'Account:00000000099 not found in Cross ref file. Resp:<code> Reas:<code>' is shown, no account or customer is read, and no details are shown (APPA-C17-AC-04; APPA-BR-123)

### Requirement 4: APPA-REQ-F-093 (business rule)

**Business need (APPA-C17-N-04):** The system shall report an account missing from the account records with 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', and still show the details if the customer is found.

**As built today:** If the account number is not in the account master, then the system shall show 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', still read the customer and, if the customer is found, show the details screen.

#### Acceptance criteria

1. If the account number is not in the account master, then the system shall show 'Account:<account number> not found in Acct Master file.Resp:<code> Reas:<code>', still read the customer and, if the customer is found, show the details screen. (rules APPA-BR-124)
2. GIVEN Account number 00000000011 has a cross-reference entry for a customer that exists, but no account record WHEN The user fetches account 00000000011 for update THEN 'Account:00000000011 not found in Acct Master file.Resp:<code> Reas:<code>' is shown, the customer is still read, and the details are shown (APPA-C17-AC-05; APPA-BR-124)

### Requirement 5: APPA-REQ-F-094 (business rule)

**Business need (APPA-C17-N-05):** The system shall not show details when the linked customer is missing, and shall report it with 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' unless an earlier message is already shown.

**As built today:** If the customer named in the cross-reference is not in the customer master, then the system shall show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' (unless an earlier message is already set) and not show the details.

#### Acceptance criteria

1. If the customer named in the cross-reference is not in the customer master, then the system shall show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' (unless an earlier message is already set) and not show the details. (rules APPA-BR-125)
2. GIVEN Account 00000000011 is in the cross-reference and the account records, but its customer id 000000050 is not in the customer records WHEN The user fetches account 00000000011 for update THEN 'CustId:000000050 not found in customer master.Resp: <code> REAS:<code>' is shown and the details are not shown (APPA-C17-AC-06; APPA-BR-125)
3. GIVEN Neither the account record nor the customer record is found, so the account not-found message is already set WHEN The user fetches the account for update THEN The account not-found message stays as the message shown, and the details are not shown (APPA-C17-AC-07; APPA-BR-125)

### Requirement 6: APPA-REQ-F-095 (error handling)

**Business need (APPA-C17-N-06):** The system shall treat any other failure to read the customer link, account or customer as a failed lookup, and report it with 'File Error: READ on <file> returned RESP <code>,RESP2 <code>'.

**As built today:** If a read of the cross-reference (CXACAIX), account master (ACCTDAT) or customer master (CUSTDAT) fails for a reason other than not found, then the system shall show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' and treat the lookup as failed.

#### Acceptance criteria

1. If a read of the cross-reference (CXACAIX), account master (ACCTDAT) or customer master (CUSTDAT) fails for a reason other than not found, then the system shall show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' and treat the lookup as failed. (rules APPA-BR-126)
2. GIVEN Reading the account records fails for a reason other than not found WHEN The user fetches an account for update THEN 'File Error: READ on ACCTDAT returned RESP <code>,RESP2 <code>' is shown and the lookup is treated as failed (APPA-C17-AC-08; APPA-BR-126)
