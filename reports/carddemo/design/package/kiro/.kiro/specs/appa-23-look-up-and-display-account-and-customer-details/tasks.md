# Implementation plan: Look up and display account and customer details (APPA-C23)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 87 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C23-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142_
- [ ] 2. APPA-C23-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-N-001_
  - _Rules: APPA-BR-169, APPA-BR-170, APPA-BR-171, APPA-BR-172, APPA-BR-178, APPA-BR-179_
  - _After: APPA-C23-T1_
- [ ] 3. APPA-C23-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-F-142_
  - _Rules: APPA-BR-173, APPA-BR-174, APPA-BR-175, APPA-BR-176, APPA-BR-177, APPA-BR-180_
  - _After: APPA-C23-T1_
- [ ] 4. APPA-C23-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142_
  - _Rules: APPA-BR-169, APPA-BR-170, APPA-BR-171, APPA-BR-172, APPA-BR-173, APPA-BR-174, APPA-BR-175, APPA-BR-176, APPA-BR-177, APPA-BR-178, APPA-BR-179, APPA-BR-180_
  - _After: APPA-C23-T1, APPA-C23-T2, APPA-C23-T3_
- [ ] 5. APPA-C23-T5 [ui-modernization] Build the screen Account (S-ACCOUNT-VIEW)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-VIEW.
  - button "Show account"
  - message "Lookup result"
  - section "Account"
  - section "Customer"
  - display "SSN"
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142_
  - _Rules: APPA-BR-169, APPA-BR-170, APPA-BR-171, APPA-BR-172, APPA-BR-173, APPA-BR-174, APPA-BR-175, APPA-BR-176, APPA-BR-177, APPA-BR-178, APPA-BR-179, APPA-BR-180_
  - _After: APPA-C23-T2, APPA-C23-T3, APPA-C23-T4_
- [ ] 6. APPA-C23-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C23.json: 10 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142_
  - _Criteria: APPA-C23-AC-01, APPA-C23-AC-02, APPA-C23-AC-03, APPA-C23-AC-04, APPA-C23-AC-05, APPA-C23-AC-06, APPA-C23-AC-07, APPA-C23-AC-08, APPA-C23-AC-09, APPA-C23-AC-10, APPA-C23-AC-11, APPA-C23-AC-12, APPA-C23-AC-13_
  - _Golden cases: APPA-C23-GD-01, APPA-C23-GD-02, APPA-C23-GD-03, APPA-C23-GD-04, APPA-C23-GD-05, APPA-C23-GD-06, APPA-C23-GD-07, APPA-C23-GD-08, APPA-C23-GD-09, APPA-C23-GD-10_
  - _After: APPA-C23-T1, APPA-C23-T2, APPA-C23-T3, APPA-C23-T4, APPA-C23-T5_
- [ ] 7. APPA-C23-T7 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142_
  - _After: APPA-C23-T1, APPA-C23-T2, APPA-C23-T3, APPA-C23-T4, APPA-C23-T5_
