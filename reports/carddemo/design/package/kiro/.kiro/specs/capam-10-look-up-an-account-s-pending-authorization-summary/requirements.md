# Requirements: Look up an account's pending authorization summary (CAPAM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Lets a customer service operator enter an account number, or arrive with one from another screen. It shows the customer, the credit and cash limits and the account's pending-authorization totals. It must accept only a numeric account number, show zeros when the account has no pending-authorization summary, and say plainly which record could not be found.

**User story:** As a customer service operator, I want to enter an account number and see the customer, credit limits and pending authorization totals, so that I can review the account's authorization activity.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C10-N-01**: The system shall open the pending authorizations screen with the account passed from the previous screen when it is numeric, showing its details and first page, and otherwise open with the Account ID empty. (restates CAPAM-REQ-F-070)
- **CAPAM-C10-N-02**: The system shall require an Account ID: 'Please enter Acct Id...' when it is blank and 'Acct Id must be Numeric ...' when it is not all digits. An 11-digit numeric Account ID becomes the current account for the session and is looked up. (restates CAPAM-REQ-F-071, CAPAM-REQ-F-072, CAPAM-REQ-F-073)
- **CAPAM-C10-N-03**: The system shall find the account's card, account and customer through the card cross-reference, keep the customer and card number for the session, and say which record is missing. The messages are 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>', 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' and 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>'. (restates CAPAM-REQ-F-074, CAPAM-REQ-F-075, CAPAM-REQ-F-076, CAPAM-REQ-F-077, CAPAM-REQ-F-078)
- **CAPAM-C10-N-04**: The system shall show for a valid account its customer number, name, address, first phone number, credit limit and cash credit limit, starting the authorization list from its first page. (restates CAPAM-REQ-F-079, CAPAM-REQ-F-080)
- **CAPAM-C10-N-05**: The system shall show the account's approved and declined counts and amounts and its credit and cash balances from its pending-authorization summary, or zeros when it has none. It shall show ' System error while reading AUTH Summary: Code:' with the code when the summary cannot be read. (restates CAPAM-REQ-F-081, CAPAM-REQ-F-082, CAPAM-REQ-F-083, CAPAM-REQ-F-084)

## Requirements

### Requirement 1: CAPAM-REQ-F-070 (legacy interaction)

**Business need (CAPAM-C10-N-01):** The system shall open the pending authorizations screen with the account passed from the previous screen when it is numeric, showing its details and first page, and otherwise open with the Account ID empty.

**As built today:** When the pending authorization summary screen is first entered from another program, the system shall pre-fill the Account ID with the account passed in when it is numeric (otherwise leave it blank and do no lookup), show that account's details and first page, and display the screen in full.

#### Acceptance criteria

1. When the pending authorization summary screen is first entered from another program, the system shall pre-fill the Account ID with the account passed in when it is numeric (otherwise leave it blank and do no lookup), show that account's details and first page, and display the screen in full. (rules CAPAM-BR-074)
2. GIVEN the operator opens Pending authorizations from another screen with account 00000000001 WHEN the screen opens THEN the Account ID shows 00000000001 and the account's details and first page of pending authorizations are shown (CAPAM-C10-AC-12; CAPAM-BR-074)
3. GIVEN the operator opens Pending authorizations from another screen with a non-numeric account value WHEN the screen opens THEN the Account ID is blank and no account lookup is made (CAPAM-C10-AC-13; CAPAM-BR-074)

### Requirement 2: CAPAM-REQ-F-071 (business rule)

**Business need (CAPAM-C10-N-02):** The system shall require an Account ID: 'Please enter Acct Id...' when it is blank and 'Acct Id must be Numeric ...' when it is not all digits. An 11-digit numeric Account ID becomes the current account for the session and is looked up.

**As built today:** If the operator presses Enter with the Account ID field blank, then the system shall do no account lookup, flag an error, show 'Please enter Acct Id...', leave the Account ID blank and put the cursor on it.

#### Acceptance criteria

1. If the operator presses Enter with the Account ID field blank, then the system shall do no account lookup, flag an error, show 'Please enter Acct Id...', leave the Account ID blank and put the cursor on it. (rules CAPAM-BR-075)
2. GIVEN Key: Enter; Account ID: (blank) WHEN the pending authorization summary screen processes these inputs THEN No lookup; message 'Please enter Acct Id...' and cursor on Account ID (CAPAM-C10-AC-01; CAPAM-BR-075) *Legacy interaction: Enter, enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CAPAM-REQ-F-072 (business rule)

**Business need (CAPAM-C10-N-02):** The system shall require an Account ID: 'Please enter Acct Id...' when it is blank and 'Acct Id must be Numeric ...' when it is not all digits. An 11-digit numeric Account ID becomes the current account for the session and is looked up.

**As built today:** If the operator presses Enter with an Account ID that is not entirely digits, then the system shall do no account lookup, flag an error, show 'Acct Id must be Numeric ...', blank the Account ID and put the cursor on it.

#### Acceptance criteria

1. If the operator presses Enter with an Account ID that is not entirely digits, then the system shall do no account lookup, flag an error, show 'Acct Id must be Numeric ...', blank the Account ID and put the cursor on it. (rules CAPAM-BR-076)
2. GIVEN Key: Enter; Account ID: 12A45678901 WHEN the pending authorization summary screen processes these inputs THEN No lookup; message 'Acct Id must be Numeric ...' (CAPAM-C10-AC-02; CAPAM-BR-076) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: CAPAM-REQ-F-073 (business rule)

**Business need (CAPAM-C10-N-02):** The system shall require an Account ID: 'Please enter Acct Id...' when it is blank and 'Acct Id must be Numeric ...' when it is not all digits. An 11-digit numeric Account ID becomes the current account for the session and is looked up.

**As built today:** When the operator presses Enter with an 11-digit numeric Account ID, the system shall keep it as the current account for the session and look up that account's details and pending authorizations.

#### Acceptance criteria

1. When the operator presses Enter with an 11-digit numeric Account ID, the system shall keep it as the current account for the session and look up that account's details and pending authorizations. (rules CAPAM-BR-077)
2. GIVEN Key: Enter; Account ID: 00000000001 WHEN the pending authorization summary screen processes these inputs THEN Account 00000000001 becomes the current account and its pending authorizations are shown (CAPAM-C10-AC-03; CAPAM-BR-077) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CAPAM-REQ-F-074 (design note)

**Business need (CAPAM-C10-N-03):** The system shall find the account's card, account and customer through the card cross-reference, keep the customer and card number for the session, and say which record is missing. The messages are 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>', 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' and 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>'.

**As built today:** When an account number is looked up, the system shall find its card cross-reference by account number, read the account using the account number from the cross-reference, and read the customer using the customer number from the cross-reference.

#### Acceptance criteria

1. When an account number is looked up, the system shall find its card cross-reference by account number, read the account using the account number from the cross-reference, and read the customer using the customer number from the cross-reference. (rules CAPAM-BR-078)
2. GIVEN Account number: 00000000001; Cross-reference: customer 000000001, card 4111111111111111 WHEN the Pending Authorization Summary processes these inputs THEN Account 00000000001 and customer 000000001 are read to fill the screen header (CAPAM-C10-AC-04; CAPAM-BR-078)

### Requirement 6: CAPAM-REQ-F-075 (design note)

**Business need (CAPAM-C10-N-03):** The system shall find the account's card, account and customer through the card cross-reference, keep the customer and card number for the session, and say which record is missing. The messages are 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>', 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' and 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>'.

**As built today:** When the card cross-reference for the account is found, the system shall keep the customer number and card number from it for the rest of the session.

#### Acceptance criteria

1. When the card cross-reference for the account is found, the system shall keep the customer number and card number from it for the rest of the session. (rules CAPAM-BR-079)
2. GIVEN Account number: 00000000001; Cross-reference: customer 000000001, card 4111111111111111 WHEN the Pending Authorization Summary processes these inputs THEN Customer 000000001 and card 4111111111111111 are kept for the session (CAPAM-C10-AC-05; CAPAM-BR-079)

### Requirement 7: CAPAM-REQ-F-076 (business rule)

**Business need (CAPAM-C10-N-03):** The system shall find the account's card, account and customer through the card cross-reference, keep the customer and card number for the session, and say which record is missing. The messages are 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>', 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' and 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>'.

**As built today:** If the account has no card cross-reference, then the system shall show the message 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>'.

#### Acceptance criteria

1. If the account has no card cross-reference, then the system shall show the message 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>'. (rules CAPAM-BR-080)
2. GIVEN account 00000000099 has no card cross-reference WHEN the operator searches for account 00000000099 THEN the message 'Account:00000000099 not found in XREF file. Resp:<code> Reas:<code>' is shown (CAPAM-C10-AC-14; CAPAM-BR-080)

### Requirement 8: CAPAM-REQ-F-077 (business rule)

**Business need (CAPAM-C10-N-03):** The system shall find the account's card, account and customer through the card cross-reference, keep the customer and card number for the session, and say which record is missing. The messages are 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>', 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' and 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>'.

**As built today:** If the account named by the cross-reference is not in the account file, then the system shall show the message 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>'.

#### Acceptance criteria

1. If the account named by the cross-reference is not in the account file, then the system shall show the message 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>'. (rules CAPAM-BR-081)
2. GIVEN the card cross-reference for account 00000000099 names an account that is not in the account records WHEN the operator searches for account 00000000099 THEN the message 'Account:00000000099 not found in ACCT file. Resp:<code> Reas:<code>' is shown (CAPAM-C10-AC-15; CAPAM-BR-081)

### Requirement 9: CAPAM-REQ-F-078 (business rule)

**Business need (CAPAM-C10-N-03):** The system shall find the account's card, account and customer through the card cross-reference, keep the customer and card number for the session, and say which record is missing. The messages are 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>', 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' and 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>'.

**As built today:** If the customer named by the cross-reference is not in the customer file, then the system shall show the message 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>'.

#### Acceptance criteria

1. If the customer named by the cross-reference is not in the customer file, then the system shall show the message 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>'. (rules CAPAM-BR-082)
2. GIVEN the card cross-reference for the account names customer 000000123, which is not in the customer records WHEN the operator searches for the account THEN the message 'Customer:000000123 not found in CUST file. Resp:<code> Reas:<code>' is shown (CAPAM-C10-AC-16; CAPAM-BR-082)

### Requirement 10: CAPAM-REQ-F-079 (formatting)

**Business need (CAPAM-C10-N-04):** The system shall show for a valid account its customer number, name, address, first phone number, credit limit and cash credit limit, starting the authorization list from its first page.

**As built today:** When a valid account is entered, the system shall reset the page number to 0, show the account's customer name, address, phone, credit and cash limits and authorization summary totals, clear the five list rows, and fill the first page if the account has a pending authorization summary.

#### Acceptance criteria

1. When a valid account is entered, the system shall reset the page number to 0, show the account's customer name, address, phone, credit and cash limits and authorization summary totals, clear the five list rows, and fill the first page if the account has a pending authorization summary. (rules CAPAM-BR-083)
2. GIVEN Account ID: 00000000001; Pending summary exists: yes WHEN the pending authorization summary screen processes these inputs THEN Customer and account details shown and first page of authorizations listed (CAPAM-C10-AC-06; CAPAM-BR-083) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account ID: 00000000002; Pending summary exists: no WHEN the pending authorization summary screen processes these inputs THEN Details shown, totals shown as zero, list rows empty (CAPAM-C10-AC-07; CAPAM-BR-083) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 11: CAPAM-REQ-F-080 (formatting)

**Business need (CAPAM-C10-N-04):** The system shall show for a valid account its customer number, name, address, first phone number, credit limit and cash credit limit, starting the authorization list from its first page.

**As built today:** When an account is looked up, the system shall show in the header the customer number; the name as first name, middle initial and last name; the address as line 1,line 2 and as line 3,state,first five digits of the ZIP code; the first phone number; and the account's credit limit and cash credit limit.

#### Acceptance criteria

1. When an account is looked up, the system shall show in the header the customer number; the name as first name, middle initial and last name; the address as line 1,line 2 and as line 3,state,first five digits of the ZIP code; the first phone number; and the account's credit limit and cash credit limit. (rules CAPAM-BR-084)
2. GIVEN an account whose customer is number 000000123, named John Q Smith at line 1 '12 Main St', line 2 'Apt 4', line 3 'Springfield', state 'IL', ZIP '627011234', with credit limit 5000.00 and cash credit limit 1000.00 WHEN the operator searches for the account THEN the header shows customer 000000123, name 'John Q Smith', address '12 Main St,Apt 4' and 'Springfield,IL,62701', the first phone number, credit limit 5000.00 and cash credit limit 1000.00 (CAPAM-C10-AC-17; CAPAM-BR-084)

### Requirement 12: CAPAM-REQ-F-081 (design note)

**Business need (CAPAM-C10-N-05):** The system shall show the account's approved and declined counts and amounts and its credit and cash balances from its pending-authorization summary, or zeros when it has none. It shall show ' System error while reading AUTH Summary: Code:' with the code when the summary cannot be read.

**As built today:** When the pending authorization summary for the current account is needed, the system shall read the account's summary from the pending authorization database and mark it found when read, or not found when no summary exists.

#### Acceptance criteria

1. When the pending authorization summary for the current account is needed, the system shall read the account's summary from the pending authorization database and mark it found when read, or not found when no summary exists. (rules CAPAM-BR-085)
2. GIVEN Account ID: 00000000001; Summary on file: yes WHEN the pending authorization lookup processes these inputs THEN Summary found; totals and list shown (CAPAM-C10-AC-08; CAPAM-BR-085)
3. GIVEN Account ID: 00000000002; Summary on file: no WHEN the pending authorization lookup processes these inputs THEN Summary not found; totals shown as zero, no list (CAPAM-C10-AC-09; CAPAM-BR-085)

### Requirement 13: CAPAM-REQ-F-082 (error handling)

**Business need (CAPAM-C10-N-05):** The system shall show the account's approved and declined counts and amounts and its credit and cash balances from its pending-authorization summary, or zeros when it has none. It shall show ' System error while reading AUTH Summary: Code:' with the code when the summary cannot be read.

**As built today:** If reading the pending authorization summary returns any other status, then the system shall flag an error and show ' System error while reading AUTH Summary: Code:' followed by the status code.

#### Acceptance criteria

1. If reading the pending authorization summary returns any other status, then the system shall flag an error and show ' System error while reading AUTH Summary: Code:' followed by the status code. (rules CAPAM-BR-086)
2. GIVEN reading the account's pending-authorization summary returns a status other than found or not found, e.g. 'AI' WHEN the operator searches for the account THEN an error is flagged and ' System error while reading AUTH Summary: Code:AI' is shown (CAPAM-C10-AC-18; CAPAM-BR-086)

### Requirement 14: CAPAM-REQ-F-083 (formatting)

**Business need (CAPAM-C10-N-05):** The system shall show the account's approved and declined counts and amounts and its credit and cash balances from its pending-authorization summary, or zeros when it has none. It shall show ' System error while reading AUTH Summary: Code:' with the code when the summary cannot be read.

**As built today:** When a pending authorization summary exists for the entered account, the system shall show its approved count, declined count, approved amount, declined amount, credit balance and cash balance in the header.

#### Acceptance criteria

1. When a pending authorization summary exists for the entered account, the system shall show its approved count, declined count, approved amount, declined amount, credit balance and cash balance in the header. (rules CAPAM-BR-087)
2. GIVEN Approved authorizations: 3 totalling 250.00; Declined authorizations: 1 totalling 80.00; Credit balance: 1200.00; Cash balance: 100.00 WHEN the Pending Authorization Summary processes these inputs THEN The header shows approved count 003, declined count 001, approved amount 250.00, declined amount 80.00, credit balance 1200.00 and cash balance 100.00 (CAPAM-C10-AC-10; CAPAM-BR-087)

### Requirement 15: CAPAM-REQ-F-084 (formatting)

**Business need (CAPAM-C10-N-05):** The system shall show the account's approved and declined counts and amounts and its credit and cash balances from its pending-authorization summary, or zeros when it has none. It shall show ' System error while reading AUTH Summary: Code:' with the code when the summary cannot be read.

**As built today:** When no pending authorization summary exists for the entered account, the system shall show zero for the approved and declined counts and amounts and for the credit and cash balances.

#### Acceptance criteria

1. When no pending authorization summary exists for the entered account, the system shall show zero for the approved and declined counts and amounts and for the credit and cash balances. (rules CAPAM-BR-088)
2. GIVEN Account number: 00000000005; Pending authorization summary: none WHEN the Pending Authorization Summary processes these inputs THEN All six totals in the header show zeros and no authorizations are listed (CAPAM-C10-AC-11; CAPAM-BR-088)
