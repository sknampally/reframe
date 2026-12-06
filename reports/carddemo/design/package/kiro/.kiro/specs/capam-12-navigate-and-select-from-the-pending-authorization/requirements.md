# Requirements: Navigate and select from the pending authorization list (CAPAM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk medium

## Introduction

Lets the customer service operator search for an account, page the list, open the details of one listed authorization by selecting it with 'S', or go back to the main menu from the Pending authorizations screen. Only a valid selection on a listed authorization may open Authorization details. Any other selection must be rejected with a clear message.

**User story:** As a customer service operator, I want to use function keys and a selection code on the summary screen, so that I can open an authorization's details or leave to the main menu.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C12-N-01**: The system shall let the operator leave the pending authorizations screen for the main menu, clearing the screen's context. (restates CAPAM-REQ-F-099)
- **CAPAM-C12-N-02**: The system shall let the operator search for an account, which validates the account and any selection, and move to the previous or next page. Any other action shall be rejected with 'Invalid key pressed. Please see below...' and the focus on the account number. (restates CAPAM-REQ-F-100, CAPAM-REQ-F-101)
- **CAPAM-C12-N-03**: The system shall open Authorization details for the first listed authorization the operator marks with 'S' or 's', and for a numeric account remember that account for the session. (restates CAPAM-REQ-F-102, CAPAM-REQ-F-103)
- **CAPAM-C12-N-04**: The system shall reject any selection value other than 'S' or 's' with 'Invalid selection. Valid value is S' and show the account's authorization list again. (restates CAPAM-REQ-F-104)

## Requirements

### Requirement 1: CAPAM-REQ-F-099 (legacy interaction)

**Business need (CAPAM-C12-N-01):** The system shall let the operator leave the pending authorizations screen for the main menu, clearing the screen's context.

**As built today:** When the operator presses PF3 on the pending authorization summary screen, the system shall transfer to the main menu, recording transaction 'CPVS' and program 'COPAUS0C' as where it came from and resetting the context to 0.

#### Acceptance criteria

1. When the operator presses PF3 on the pending authorization summary screen, the system shall transfer to the main menu, recording transaction 'CPVS' and program 'COPAUS0C' as where it came from and resetting the context to 0. (rules CAPAM-BR-106)
2. GIVEN the operator is on Pending authorizations for account 00000000001 WHEN the operator selects Exit THEN the main menu opens, Pending authorizations is recorded as the screen the operator came from, and the screen's context is reset to 0 (CAPAM-C12-AC-04; CAPAM-BR-106)

### Requirement 2: CAPAM-REQ-F-100 (legacy interaction)

**Business need (CAPAM-C12-N-02):** The system shall let the operator search for an account, which validates the account and any selection, and move to the previous or next page. Any other action shall be rejected with 'Invalid key pressed. Please see below...' and the focus on the account number.

**As built today:** When the operator presses Enter, the system shall validate the account and any selection and redisplay with the account number shown (blank if invalid), and PF7 shall show the previous page and PF8 the next page.

#### Acceptance criteria

1. When the operator presses Enter, the system shall validate the account and any selection and redisplay with the account number shown (blank if invalid), and PF7 shall show the previous page and PF8 the next page. (rules CAPAM-BR-107)
2. GIVEN the operator has typed account 00000000001 on Pending authorizations WHEN the operator selects Search THEN the account and any selection are validated and the screen is shown again with 00000000001 in the Account ID (CAPAM-C12-AC-05; CAPAM-BR-107)
3. GIVEN the operator has typed an invalid Account ID 'ABC' WHEN the operator selects Search THEN the screen is shown again with the Account ID blank (CAPAM-C12-AC-06; CAPAM-BR-107)
4. GIVEN the list is on page 2 of an account's pending authorizations WHEN the operator selects Previous, and later Next THEN Previous shows page 1 and Next shows page 2 again (CAPAM-C12-AC-07; CAPAM-BR-107)

### Requirement 3: CAPAM-REQ-F-101 (legacy interaction)

**Business need (CAPAM-C12-N-02):** The system shall let the operator search for an account, which validates the account and any selection, and move to the previous or next page. Any other action shall be rejected with 'Invalid key pressed. Please see below...' and the focus on the account number.

**As built today:** If the operator presses a key other than Enter, PF3, PF7 or PF8 on the pending authorization list, then the system shall flag an error and redisplay with the message 'Invalid key pressed. Please see below...' and the cursor on the account number.

#### Acceptance criteria

1. If the operator presses a key other than Enter, PF3, PF7 or PF8 on the pending authorization list, then the system shall flag an error and redisplay with the message 'Invalid key pressed. Please see below...' and the cursor on the account number. (rules CAPAM-BR-108, CAPAM-BR-109)
2. GIVEN the operator is on Pending authorizations WHEN the operator triggers an action other than Search, Exit, Previous or Next THEN an error is flagged, the screen shows 'Invalid key pressed. Please see below...' and the focus is on the account number (CAPAM-C12-AC-08; CAPAM-BR-108, CAPAM-BR-109)

### Requirement 4: CAPAM-REQ-F-102 (business rule)

**Business need (CAPAM-C12-N-03):** The system shall open Authorization details for the first listed authorization the operator marks with 'S' or 's', and for a numeric account remember that account for the session.

**As built today:** When the operator presses Enter with a numeric account number, the system shall remember that account for the session and take the selection code and authorization key from the first of the five list rows (top to bottom) that has an entry, clearing the selection if no row has an entry.

#### Acceptance criteria

1. When the operator presses Enter with a numeric account number, the system shall remember that account for the session and take the selection code and authorization key from the first of the five list rows (top to bottom) that has an entry, clearing the selection if no row has an entry. (rules CAPAM-BR-110)
2. GIVEN Account number: 00000000001; Row 2 selection: X; Row 4 selection: S WHEN the Pending Authorization Summary processes these inputs THEN Only row 2 is used (code 'X', row 2's key); row 4 is ignored (CAPAM-C12-AC-01; CAPAM-BR-110) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000001; All row selections: (blank) WHEN the Pending Authorization Summary processes these inputs THEN No authorization is selected and the list for account 00000000001 is shown again (CAPAM-C12-AC-02; CAPAM-BR-110) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CAPAM-REQ-F-103 (legacy interaction)

**Business need (CAPAM-C12-N-03):** The system shall open Authorization details for the first listed authorization the operator marks with 'S' or 's', and for a numeric account remember that account for the session.

**As built today:** When the selection code is 'S' or 's' with a valid account and the selected row has an authorization key, the system shall open the authorization detail screen for that authorization, recording COPAUS0C, transaction CPVS, as the caller and marking the detail screen as being entered for the first time.

#### Acceptance criteria

1. When the selection code is 'S' or 's' with a valid account and the selected row has an authorization key, the system shall open the authorization detail screen for that authorization, recording COPAUS0C, transaction CPVS, as the caller and marking the detail screen as being entered for the first time. (rules CAPAM-BR-111, CAPAM-BR-112)
2. GIVEN valid account 00000000001 with authorizations listed, and the operator has entered 's' against the second row WHEN the operator selects Search THEN Authorization details opens for the second row's authorization, as a first entry, with Pending authorizations recorded as the caller (CAPAM-C12-AC-09; CAPAM-BR-111, CAPAM-BR-112)

### Requirement 6: CAPAM-REQ-F-104 (business rule)

**Business need (CAPAM-C12-N-04):** The system shall reject any selection value other than 'S' or 's' with 'Invalid selection. Valid value is S' and show the account's authorization list again.

**As built today:** If the selection code is anything other than 'S' or 's', then the system shall show the message 'Invalid selection. Valid value is S' and display the account's authorization list again.

#### Acceptance criteria

1. If the selection code is anything other than 'S' or 's', then the system shall show the message 'Invalid selection. Valid value is S' and display the account's authorization list again. (rules CAPAM-BR-113, CAPAM-BR-112)
2. GIVEN Row 2 selection: X WHEN the Pending Authorization Summary processes these inputs THEN 'Invalid selection. Valid value is S' is shown and the list is displayed again (CAPAM-C12-AC-03; CAPAM-BR-113)
