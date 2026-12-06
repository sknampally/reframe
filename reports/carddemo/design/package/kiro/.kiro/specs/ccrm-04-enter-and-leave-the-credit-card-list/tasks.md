# Implementation plan: Enter and leave the credit card list (CCRM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 36 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. CCRM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037_
- [ ] 2. CCRM-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CCRM-BR-039, CCRM-BR-040.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037_
  - _Rules: CCRM-BR-037, CCRM-BR-038, CCRM-BR-039, CCRM-BR-040_
  - _After: CCRM-C04-T1_
- [ ] 3. CCRM-C04-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037_
  - _Rules: CCRM-BR-037, CCRM-BR-038, CCRM-BR-039, CCRM-BR-040_
  - _After: CCRM-C04-T1, CCRM-C04-T2_
- [ ] 4. CCRM-C04-T4 [ui-modernization] Build the screen Cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - page "Cards"
  - link "Back to main navigation"
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-037_
  - _Rules: CCRM-BR-037, CCRM-BR-039, CCRM-BR-040_
  - _After: CCRM-C04-T2, CCRM-C04-T3_
- [ ] 5. CCRM-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C04.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037_
  - _Criteria: CCRM-C04-AC-01, CCRM-C04-AC-02, CCRM-C04-AC-03_
  - _Golden cases: CCRM-C04-GD-01, CCRM-C04-GD-02, CCRM-C04-GD-03_
  - _After: CCRM-C04-T1, CCRM-C04-T2, CCRM-C04-T3, CCRM-C04-T4_
- [ ] 6. CCRM-C04-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037_
  - _After: CCRM-C04-T1, CCRM-C04-T2, CCRM-C04-T3, CCRM-C04-T4_
