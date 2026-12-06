# Implementation plan: Select a card from the list to view or update (CCRM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 35 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. CCRM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
- [ ] 2. CCRM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _Rules: CCRM-BR-032, CCRM-BR-033, CCRM-BR-034, CCRM-BR-035, CCRM-BR-036_
  - _After: CCRM-C03-T1_
- [ ] 3. CCRM-C03-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _Rules: CCRM-BR-032, CCRM-BR-033, CCRM-BR-034, CCRM-BR-035, CCRM-BR-036_
  - _After: CCRM-C03-T1, CCRM-C03-T2_
- [ ] 4. CCRM-C03-T4 [ui-modernization] Build the screen Cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - button "View": No action code is typed, so 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and 'INVALID ACTION CODE' cannot arise; row actions are offered only while the filters are valid.
  - button "Edit"
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _Rules: CCRM-BR-032, CCRM-BR-033, CCRM-BR-034, CCRM-BR-035, CCRM-BR-036_
  - _After: CCRM-C03-T2, CCRM-C03-T3_
- [ ] 5. CCRM-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C03.json: 11 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _Criteria: CCRM-C03-AC-01, CCRM-C03-AC-02, CCRM-C03-AC-03, CCRM-C03-AC-04, CCRM-C03-AC-05, CCRM-C03-AC-06_
  - _Golden cases: CCRM-C03-GD-01, CCRM-C03-GD-02, CCRM-C03-GD-03, CCRM-C03-GD-04, CCRM-C03-GD-05, CCRM-C03-GD-06, CCRM-C03-GD-07, CCRM-C03-GD-08, CCRM-C03-GD-09, CCRM-C03-GD-10, CCRM-C03-GD-11_
  - _After: CCRM-C03-T1, CCRM-C03-T2, CCRM-C03-T3, CCRM-C03-T4_
- [ ] 6. CCRM-C03-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _After: CCRM-C03-T1, CCRM-C03-T2, CCRM-C03-T3, CCRM-C03-T4_
