# Requirements: Look up a transaction type for maintenance (TTRDM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

On the transaction type maintenance screen, an administrator enters a transaction type code. The code is checked and then looked up, so the type can be viewed, changed, added or deleted. The screen must never look up a missing, non-numeric or zero code, and it must start from a clean search after finished or cancelled work.

**User story:** As an administrator, I want to enter a transaction type code on the maintenance screen and have it checked and looked up, so that I can view, change, add or delete that transaction type.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C07-N-01**: The system shall start the maintenance screen empty, prompting 'Enter transaction type to be maintained', whenever an administrator arrives from the admin menu or the transaction type list, cancels while viewing, adding or being offered an add, or takes the next action after a save, delete or cancelled add has finished. (restates TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092)
- **TTRDM-C07-N-02**: The system shall look up a transaction type only for a code that is supplied, numeric and not zero, holding it as two digits with a leading zero, and otherwise reject it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.', highlighting the code field. (restates TTRDM-REQ-F-080, TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-F-085, TTRDM-REQ-F-087)
- **TTRDM-C07-N-03**: The system shall not check the code again while a new type is being entered or saved changes await confirmation. (restates TTRDM-REQ-F-086)
- **TTRDM-C07-N-04**: The system shall look a code that was not found up again when the administrator resubmits it unchanged, showing the type if it now exists or again offering 'Press F05 to add. F12 to cancel'. (restates TTRDM-REQ-F-088, TTRDM-REQ-F-089)

## Requirements

### Requirement 1: TTRDM-REQ-F-075 (formatting)

**Business need (TTRDM-C07-N-01):** The system shall start the maintenance screen empty, prompting 'Enter transaction type to be maintained', whenever an administrator arrives from the admin menu or the transaction type list, cancels while viewing, adding or being offered an add, or takes the next action after a save, delete or cancelled add has finished.

**As built today:** When a user arrives from the admin menu (COADM01C) or the transaction type list (COTRTLIC) and has not yet used this screen, the system shall clear any earlier maintenance context and show an empty search screen with the prompt 'Enter transaction type to be maintained', then wait for input.

#### Acceptance criteria

1. When a user arrives from the admin menu (COADM01C) or the transaction type list (COTRTLIC) and has not yet used this screen, the system shall clear any earlier maintenance context and show an empty search screen with the prompt 'Enter transaction type to be maintained', then wait for input. (rules TTRDM-BR-083)
2. GIVEN coming from: admin menu option 6 'Transaction Type Maintenance (Db2) ' WHEN the Transaction Type Maintenance processes these inputs THEN An empty search screen appears with 'Enter transaction type to be maintained'. (TTRDM-C07-AC-01; TTRDM-BR-083) *Legacy interaction: clear, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TTRDM-REQ-F-076 (formatting)

**Business need (TTRDM-C07-N-01):** The system shall start the maintenance screen empty, prompting 'Enter transaction type to be maintained', whenever an administrator arrives from the admin menu or the transaction type list, cancels while viewing, adding or being offered an add, or takes the next action after a save, delete or cancelled add has finished.

**As built today:** When the user first enters Transaction Type Maintenance or is returned to a fresh start, the system shall show the information message 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When the user first enters Transaction Type Maintenance or is returned to a fresh start, the system shall show the information message 'Enter transaction type to be maintained'. (rules TTRDM-BR-084)
2. GIVEN coming from: admin menu (COADM01C) WHEN the Transaction Type Maintenance screen processes these inputs THEN The screen shows 'Enter transaction type to be maintained'. (TTRDM-C07-AC-02; TTRDM-BR-084) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-077 (formatting)

**Business need (TTRDM-C07-N-01):** The system shall start the maintenance screen empty, prompting 'Enter transaction type to be maintained', whenever an administrator arrives from the admin menu or the transaction type list, cancels while viewing, adding or being offered an add, or takes the next action after a save, delete or cancelled add has finished.

**As built today:** When the maintenance screen is shown on first entry, the system shall leave the code and description blank, and on later screens shall choose the values to show from the current maintenance step.

#### Acceptance criteria

1. When the maintenance screen is shown on first entry, the system shall leave the code and description blank, and on later screens shall choose the values to show from the current maintenance step. (rules TTRDM-BR-085)
2. GIVEN Arrival: from admin menu option 6 WHEN the Transaction Type Maintenance screen processes these inputs THEN Code and description are blank and the message is 'Enter transaction type to be maintained' (TTRDM-C07-AC-03; TTRDM-BR-085)

### Requirement 4: TTRDM-REQ-F-078 (legacy interaction)

**Business need (TTRDM-C07-N-01):** The system shall start the maintenance screen empty, prompting 'Enter transaction type to be maintained', whenever an administrator arrives from the admin menu or the transaction type list, cancels while viewing, adding or being offered an add, or takes the next action after a save, delete or cancelled add has finished.

**As built today:** When the previous screen reported a save result ('C' committed, 'L' or 'F' failed), a delete result ('7' done, '6' failed), or a cancelled add of a type with no stored record ('B'), the system shall treat the next key other than F3 as a fresh start and show the empty search screen, ignoring anything typed.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 5: TTRDM-REQ-F-079 (legacy interaction)

**Business need (TTRDM-C07-N-01):** The system shall start the maintenance screen empty, prompting 'Enter transaction type to be maintained', whenever an administrator arrives from the admin menu or the transaction type list, cancels while viewing, adding or being offered an add, or takes the next action after a save, delete or cancelled add has finished.

**As built today:** When the user presses F12 while viewing a record ('S'), while being offered to add a type that was not found ('X'), or while entering a new type ('R'), the system shall return to the empty search screen.

#### Acceptance criteria

1. When the user presses F12 while viewing a record ('S'), while being offered to add a type that was not found ('X'), or while entering a new type ('R'), the system shall return to the empty search screen. (rules TTRDM-BR-087)
2. GIVEN The maintenance screen is showing type 01 'Purchase' (or offering to add a type that was not found, or entering a new type) WHEN the administrator selects Cancel THEN the empty search screen is shown, with no type code or description (TTRDM-C07-AC-15; TTRDM-BR-087)

### Requirement 6: TTRDM-REQ-F-080 (design note)

**Business need (TTRDM-C07-N-02):** The system shall look up a transaction type only for a code that is supplied, numeric and not zero, holding it as two digits with a leading zero, and otherwise reject it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.', highlighting the code field.

**As built today:** When the entered transaction type code or description is '*' or blank, the system shall treat that value as not supplied, and otherwise shall keep the entered value with leading and trailing spaces removed.

#### Acceptance criteria

1. When the entered transaction type code or description is '*' or blank, the system shall treat that value as not supplied, and otherwise shall keep the entered value with leading and trailing spaces removed. (rules TTRDM-BR-088)
2. GIVEN The administrator enters type code ' 01 ' and description '*' WHEN the screen is submitted THEN the type code is taken as '01' and the description is treated as not supplied (TTRDM-C07-AC-16; TTRDM-BR-088)

### Requirement 7: TTRDM-REQ-F-081 (business rule)

**Business need (TTRDM-C07-N-02):** The system shall look up a transaction type only for a code that is supplied, numeric and not zero, holding it as two digits with a leading zero, and otherwise reject it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.', highlighting the code field.

**As built today:** If the user submits the Transaction Type maintenance screen (transaction CTTU) with the type code blank or '*', then the system shall reject the entry with 'Tran Type code must be supplied.' (unless an earlier message is already pending), skip the lookup and stay waiting for a search code.

#### Acceptance criteria

1. If the user submits the Transaction Type maintenance screen (transaction CTTU) with the type code blank or '*', then the system shall reject the entry with 'Tran Type code must be supplied.' (unless an earlier message is already pending), skip the lookup and stay waiting for a search code. (rules TTRDM-BR-089)
2. GIVEN The search screen is waiting for a code and no earlier message is pending WHEN the administrator submits with the type code blank (or '*') THEN 'Tran Type code must be supplied.' is shown, no lookup is made and the screen still waits for a search code (TTRDM-C07-AC-17; TTRDM-BR-089)

### Requirement 8: TTRDM-REQ-F-082 (business rule)

**Business need (TTRDM-C07-N-02):** The system shall look up a transaction type only for a code that is supplied, numeric and not zero, holding it as two digits with a leading zero, and otherwise reject it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.', highlighting the code field.

**As built today:** If the type code entered is not a number, then the system shall reject it with 'Tran Type code must be numeric.' (unless an earlier message is pending), skip the lookup and stay waiting for a search code.

#### Acceptance criteria

1. If the type code entered is not a number, then the system shall reject it with 'Tran Type code must be numeric.' (unless an earlier message is pending), skip the lookup and stay waiting for a search code. (rules TTRDM-BR-090)
2. GIVEN The search screen is waiting for a code and no earlier message is pending WHEN the administrator submits type code 'A1' THEN 'Tran Type code must be numeric.' is shown, no lookup is made and the screen still waits for a search code (TTRDM-C07-AC-18; TTRDM-BR-090)

### Requirement 9: TTRDM-REQ-F-083 (business rule)

**Business need (TTRDM-C07-N-02):** The system shall look up a transaction type only for a code that is supplied, numeric and not zero, holding it as two digits with a leading zero, and otherwise reject it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.', highlighting the code field.

**As built today:** If the type code entered is numeric but equal to zero, then the system shall reject it with 'Tran Type code must not be zero.' (unless an earlier message is pending), skip the lookup and stay waiting for a search code.

#### Acceptance criteria

1. If the type code entered is numeric but equal to zero, then the system shall reject it with 'Tran Type code must not be zero.' (unless an earlier message is pending), skip the lookup and stay waiting for a search code. (rules TTRDM-BR-091)
2. GIVEN The search screen is waiting for a code and no earlier message is pending WHEN the administrator submits type code '00' THEN 'Tran Type code must not be zero.' is shown, no lookup is made and the screen still waits for a search code (TTRDM-C07-AC-19; TTRDM-BR-091)

### Requirement 10: TTRDM-REQ-F-084 (business rule)

**Business need (TTRDM-C07-N-02):** The system shall look up a transaction type only for a code that is supplied, numeric and not zero, holding it as two digits with a leading zero, and otherwise reject it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.', highlighting the code field.

**As built today:** When the type code entered is supplied, numeric and not zero, the system shall accept it, store it as two digits with a leading zero where needed, and look up that code in the transaction type table.

#### Acceptance criteria

1. When the type code entered is supplied, numeric and not zero, the system shall accept it, store it as two digits with a leading zero where needed, and look up that code in the transaction type table. (rules TTRDM-BR-092)
2. GIVEN Tran Type code: '1' WHEN the Transaction Type maintenance screen processes these inputs THEN Code becomes '01' and type '01' is looked up (TTRDM-C07-AC-04; TTRDM-BR-092)
3. GIVEN Tran Type code: '12' WHEN the Transaction Type maintenance screen processes these inputs THEN Code stays '12' and type '12' is looked up (TTRDM-C07-AC-05; TTRDM-BR-092)

### Requirement 11: TTRDM-REQ-F-085 (formatting)

**Business need (TTRDM-C07-N-02):** The system shall look up a transaction type only for a code that is supplied, numeric and not zero, holding it as two digits with a leading zero, and otherwise reject it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.', highlighting the code field.

**As built today:** If the type code fails a check, then the system shall show the code field in red, and when the code was blank on a repeat submission shall show a red '*' in it, with the cursor on the code.

#### Acceptance criteria

1. If the type code fails a check, then the system shall show the code field in red, and when the code was blank on a repeat submission shall show a red '*' in it, with the cursor on the code. (rules TTRDM-BR-093)
2. GIVEN Tran Type code: (blank), second submission WHEN the Transaction Type maintenance screen processes these inputs THEN The code field shows a red '*' (TTRDM-C07-AC-06; TTRDM-BR-093) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Tran Type code: 'AB' WHEN the Transaction Type maintenance screen processes these inputs THEN The code field is shown in red (TTRDM-C07-AC-07; TTRDM-BR-093) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: TTRDM-REQ-F-086 (business rule)

**Business need (TTRDM-C07-N-03):** The system shall not check the code again while a new type is being entered or saved changes await confirmation.

**As built today:** While the screen is adding a new type (state 'R') or waiting for the user to confirm saved changes (state 'N'), the system shall not check the type code again.

#### Acceptance criteria

1. While the screen is adding a new type (state 'R') or waiting for the user to confirm saved changes (state 'N'), the system shall not check the type code again. (rules TTRDM-BR-094)
2. GIVEN Screen state: adding a new type ('R'); Tran Type code: '07' WHEN the Transaction Type maintenance screen processes these inputs THEN The code is not checked again; the program goes on to check the description (TTRDM-C07-AC-08; TTRDM-BR-094)

### Requirement 13: TTRDM-REQ-F-087 (historical artifact)

**Business need (TTRDM-C07-N-02):** The system shall look up a transaction type only for a code that is supplied, numeric and not zero, holding it as two digits with a leading zero, and otherwise reject it with 'Tran Type code must be supplied.', 'Tran Type code must be numeric.' or 'Tran Type code must not be zero.', highlighting the code field.

**As built today:** The system shall never show the message 'No input received' for a blank code, nor keep the 'invalid search keys' state ('K') for a bad code, because the 'must be supplied.' message is always already set and the 'K' state is overwritten at once by 'details not fetched'.

#### Acceptance criteria

1. The system shall never show the message 'No input received' for a blank code, nor keep the 'invalid search keys' state ('K') for a bad code, because the 'must be supplied.' message is always already set and the 'K' state is overwritten at once by 'details not fetched'. (rules TTRDM-BR-095)
2. GIVEN The search screen is waiting for a code WHEN the administrator submits with the type code blank THEN the message shown is 'Tran Type code must be supplied.', never 'No input received', and the screen is left waiting for a search code (details not fetched), not in an 'invalid search keys' state (TTRDM-C07-AC-20; TTRDM-BR-095)

### Requirement 14: TTRDM-REQ-F-088 (business rule)

**Business need (TTRDM-C07-N-04):** The system shall look a code that was not found up again when the administrator resubmits it unchanged, showing the type if it now exists or again offering 'Press F05 to add. F12 to cancel'.

**As built today:** While the last lookup found no record ('X'), when the operator presses Enter again with the same code, the system shall skip the input checks, treat the code as valid and look it up in the table again, showing the record if now found or again offering 'Press F05 to add. F12 to cancel' if still not found.

#### Acceptance criteria

1. While the last lookup found no record ('X'), when the operator presses Enter again with the same code, the system shall skip the input checks, treat the code as valid and look it up in the table again, showing the record if now found or again offering 'Press F05 to add. F12 to cancel' if still not found. (rules TTRDM-BR-096, TTRDM-BR-097)
2. GIVEN Step: 'X' for code '09'; Key: Enter; Entered code: 09 WHEN the Transaction Type Maintenance processes these inputs THEN Code '09' is looked up again; still missing gives 'Press F05 to add. F12 to cancel' (TTRDM-C07-AC-09; TTRDM-BR-096) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN previous result: type '07' not found; typed type code: '07'; key: Enter WHEN the Transaction Type Maintenance processes these inputs THEN Type '07' is read again; if still absent the screen shows 'Press F05 to add. F12 to cancel'. (TTRDM-C07-AC-10; TTRDM-BR-097) *Legacy interaction: Enter, F05, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 15: TTRDM-REQ-F-089 (design note)

**Business need (TTRDM-C07-N-04):** The system shall look a code that was not found up again when the administrator resubmits it unchanged, showing the type if it now exists or again offering 'Press F05 to add. F12 to cancel'.

**As built today:** While the last lookup found no record ('X'), when F5 was not pressed and the entered code equals the code already held, the system shall keep the code and description it already holds instead of taking them again from the screen.

#### Acceptance criteria

1. While the last lookup found no record ('X'), when F5 was not pressed and the entered code equals the code already held, the system shall keep the code and description it already holds instead of taking them again from the screen. (rules TTRDM-BR-098)
2. GIVEN Step: 'X' for code '09'; Key: Enter; Entered code: 09 WHEN the Transaction Type Maintenance processes these inputs THEN The held values for '09' are kept and not re-read from the screen (TTRDM-C07-AC-11; TTRDM-BR-098) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 16: TTRDM-REQ-F-090 (formatting)

**Business need (TTRDM-C07-N-01):** The system shall start the maintenance screen empty, prompting 'Enter transaction type to be maintained', whenever an administrator arrives from the admin menu or the transaction type list, cancels while viewing, adding or being offered an add, or takes the next action after a save, delete or cancelled add has finished.

**As built today:** While no transaction type is currently fetched, including after a blank or invalid code was entered or a delete was cancelled, the system shall show the information line 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. While no transaction type is currently fetched, including after a blank or invalid code was entered or a delete was cancelled, the system shall show the information line 'Enter transaction type to be maintained'. (rules TTRDM-BR-099)
2. GIVEN Step: 'Delete this record ? Press F4 to confirm'; Key pressed: F12 WHEN the Transaction Type Maintenance processes these inputs THEN Message 'Delete was cancelled' with the information line 'Enter transaction type to be maintained'. (TTRDM-C07-AC-12; TTRDM-BR-099) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 17: TTRDM-REQ-F-091 (formatting)

**Business need (TTRDM-C07-N-01):** The system shall start the maintenance screen empty, prompting 'Enter transaction type to be maintained', whenever an administrator arrives from the admin menu or the transaction type list, cancels while viewing, adding or being offered an add, or takes the next action after a save, delete or cancelled add has finished.

**As built today:** When the screen is shown again waiting for a new search (no record fetched, after the first display), the system shall show the type code and description empty so a new code can be entered.

#### Acceptance criteria

1. When the screen is shown again waiting for a new search (no record fetched, after the first display), the system shall show the type code and description empty so a new code can be entered. (rules TTRDM-BR-100)
2. GIVEN action: F12 on 'Delete this record ? Press F4 to confirm' WHEN the Transaction Type Maintenance screen processes these inputs THEN The type code and description fields are empty and 'Enter transaction type to be maintained' is shown. (TTRDM-C07-AC-13; TTRDM-BR-100)

### Requirement 18: TTRDM-REQ-F-092 (formatting)

**Business need (TTRDM-C07-N-01):** The system shall start the maintenance screen empty, prompting 'Enter transaction type to be maintained', whenever an administrator arrives from the admin menu or the transaction type list, cancels while viewing, adding or being offered an add, or takes the next action after a save, delete or cancelled add has finished.

**As built today:** When a looked-up transaction type is shown (state 'S'), or a new entry with no stored record has just been cancelled (state 'B'), the system shall show the information line 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When a looked-up transaction type is shown (state 'S'), or a new entry with no stored record has just been cancelled (state 'B'), the system shall show the information line 'Enter transaction type to be maintained'. (rules TTRDM-BR-101)
2. GIVEN Code searched: '42' (not found, new entry); Key pressed at save confirmation: F12 WHEN the Transaction Type Maintenance processes these inputs THEN Message 'Update was cancelled' with the information line 'Enter transaction type to be maintained'. (TTRDM-C07-AC-14; TTRDM-BR-101) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
