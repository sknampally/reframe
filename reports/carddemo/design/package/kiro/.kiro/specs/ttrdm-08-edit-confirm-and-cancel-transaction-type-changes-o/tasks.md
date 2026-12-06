# Implementation plan: Edit, confirm and cancel transaction type changes on the maintenance screen (TTRDM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 50 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] 1. TTRDM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094, TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106, TTRDM-REQ-F-107_
- [ ] 2. TTRDM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-094, TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100_
  - _Rules: TTRDM-BR-104, TTRDM-BR-105, TTRDM-BR-106, TTRDM-BR-107, TTRDM-BR-108, TTRDM-BR-109, TTRDM-BR-110, TTRDM-BR-111, TTRDM-BR-112, TTRDM-BR-113_
  - _After: TTRDM-C08-T1_
- [ ] 3. TTRDM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106, TTRDM-REQ-F-107_
  - _Rules: TTRDM-BR-115, TTRDM-BR-116, TTRDM-BR-117, TTRDM-BR-118, TTRDM-BR-119, TTRDM-BR-120_
  - _After: TTRDM-C08-T1_
- [ ] 4. TTRDM-C08-T4 [api] Build the services behind the screens
  - TTRDM-BR-102: Model the maintenance screen as an explicit state machine (search, shown, not found, new entry, changes not OK, awaiting confirmation, saved, save failed, delete pending, deleted, delete failed); the default submit action normalises and validates the entered values and returns the next state with the values to display.
  - TTRDM-BR-103: Same handler as the default submit: exit, delete, add/save and cancel are their own endpoints or actions, and every other submission goes through one validate-and-transition operation.
  - _Requirements: TTRDM-REQ-F-093_
  - _Rules: TTRDM-BR-102, TTRDM-BR-103_
  - _After: TTRDM-C08-T1, TTRDM-C08-T2, TTRDM-C08-T3_
- [ ] 5. TTRDM-C08-T5 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - page "Transaction type"
  - text "Description": Required: 'Transaction Desc must be supplied.' Letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.' Unchanged: 'No change detected with respect to database values.'
  - button "Save"
  - _Requirements: TTRDM-REQ-F-094, TTRDM-REQ-F-096, TTRDM-REQ-F-101_
  - _Rules: TTRDM-BR-104, TTRDM-BR-105, TTRDM-BR-107, TTRDM-BR-114_
  - _After: TTRDM-C08-T2, TTRDM-C08-T3, TTRDM-C08-T4_
- [ ] 6. TTRDM-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 19 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C08.json: 23 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094, TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106, TTRDM-REQ-F-107_
  - _Criteria: TTRDM-C08-AC-01, TTRDM-C08-AC-02, TTRDM-C08-AC-03, TTRDM-C08-AC-04, TTRDM-C08-AC-05, TTRDM-C08-AC-06, TTRDM-C08-AC-07, TTRDM-C08-AC-08, TTRDM-C08-AC-09, TTRDM-C08-AC-10, TTRDM-C08-AC-11, TTRDM-C08-AC-12, TTRDM-C08-AC-13, TTRDM-C08-AC-14, TTRDM-C08-AC-15, TTRDM-C08-AC-16, TTRDM-C08-AC-17, TTRDM-C08-AC-18, TTRDM-C08-AC-19_
  - _Golden cases: TTRDM-C08-GD-01, TTRDM-C08-GD-02, TTRDM-C08-GD-03, TTRDM-C08-GD-04, TTRDM-C08-GD-05, TTRDM-C08-GD-06, TTRDM-C08-GD-07, TTRDM-C08-GD-08, TTRDM-C08-GD-09, TTRDM-C08-GD-10, TTRDM-C08-GD-11, TTRDM-C08-GD-12, TTRDM-C08-GD-13, TTRDM-C08-GD-14, TTRDM-C08-GD-15, TTRDM-C08-GD-16, TTRDM-C08-GD-17, TTRDM-C08-GD-18, TTRDM-C08-GD-19, TTRDM-C08-GD-20, TTRDM-C08-GD-21, TTRDM-C08-GD-22, TTRDM-C08-GD-23_
  - _After: TTRDM-C08-T1, TTRDM-C08-T2, TTRDM-C08-T3, TTRDM-C08-T4, TTRDM-C08-T5_
