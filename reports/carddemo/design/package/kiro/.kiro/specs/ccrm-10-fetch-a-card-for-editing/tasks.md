# Implementation plan: Fetch a card for editing (CCRM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 42 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110_
- [ ] 2. CCRM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109_
  - _Rules: CCRM-BR-121_
  - _After: CCRM-C10-T1_
- [ ] 3. CCRM-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-110_
  - _Rules: CCRM-BR-122_
  - _After: CCRM-C10-T1_
- [ ] 4. CCRM-C10-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110_
  - _Rules: CCRM-BR-121, CCRM-BR-122_
  - _After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3_
- [ ] 5. CCRM-C10-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Find card"
  - button "Cancel changes"
  - _Requirements: CCRM-REQ-F-109_
  - _Rules: CCRM-BR-121_
  - _After: CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4_
- [ ] 6. CCRM-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C10.json: 3 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110_
  - _Criteria: CCRM-C10-AC-01, CCRM-C10-AC-02, CCRM-C10-AC-03_
  - _Golden cases: CCRM-C10-GD-01, CCRM-C10-GD-02, CCRM-C10-GD-03_
  - _After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4, CCRM-C10-T5_
- [ ] 7. CCRM-C10-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110_
  - _After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4, CCRM-C10-T5_
