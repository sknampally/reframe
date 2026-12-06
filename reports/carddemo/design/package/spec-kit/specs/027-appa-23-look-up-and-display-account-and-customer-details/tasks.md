# Tasks: Look up and display account and customer details (APPA-C23)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 87 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C23-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
- [ ] APPA-C23-T2 [business-rules] Implement the business rules. Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-N-001. Rules: APPA-BR-169, APPA-BR-170, APPA-BR-171, APPA-BR-172, APPA-BR-178, APPA-BR-179. After: APPA-C23-T1.
  - Keep each business rule exactly as specified.
- [ ] APPA-C23-T3 [business-rules] Implement error handling and messages. Requirements: APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-F-142. Rules: APPA-BR-173, APPA-BR-174, APPA-BR-175, APPA-BR-176, APPA-BR-177, APPA-BR-180. After: APPA-C23-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] APPA-C23-T4 [api] Build the services behind the screens. Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142. Rules: APPA-BR-169, APPA-BR-170, APPA-BR-171, APPA-BR-172, APPA-BR-173, APPA-BR-174, APPA-BR-175, APPA-BR-176, APPA-BR-177, APPA-BR-178, APPA-BR-179, APPA-BR-180. After: APPA-C23-T1, APPA-C23-T2, APPA-C23-T3.
  - Expose the rules as the service the screens call.
- [ ] APPA-C23-T5 [ui-modernization] Build the screen Account (S-ACCOUNT-VIEW). Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142. Rules: APPA-BR-169, APPA-BR-170, APPA-BR-171, APPA-BR-172, APPA-BR-173, APPA-BR-174, APPA-BR-175, APPA-BR-176, APPA-BR-177, APPA-BR-178, APPA-BR-179, APPA-BR-180. After: APPA-C23-T2, APPA-C23-T3, APPA-C23-T4.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-VIEW.
  - button "Show account"
  - message "Lookup result"
  - section "Account"
  - section "Customer"
  - display "SSN"
- [ ] APPA-C23-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142. Criteria: APPA-C23-AC-01, APPA-C23-AC-02, APPA-C23-AC-03, APPA-C23-AC-04, APPA-C23-AC-05, APPA-C23-AC-06, APPA-C23-AC-07, APPA-C23-AC-08, APPA-C23-AC-09, APPA-C23-AC-10, APPA-C23-AC-11, APPA-C23-AC-12, APPA-C23-AC-13. Golden cases: APPA-C23-GD-01, APPA-C23-GD-02, APPA-C23-GD-03, APPA-C23-GD-04, APPA-C23-GD-05, APPA-C23-GD-06, APPA-C23-GD-07, APPA-C23-GD-08, APPA-C23-GD-09, APPA-C23-GD-10. After: APPA-C23-T1, APPA-C23-T2, APPA-C23-T3, APPA-C23-T4, APPA-C23-T5.
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C23.json: 10 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] APPA-C23-T7 [compliance] Review the handling of card data, money, personal data. Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142. After: APPA-C23-T1, APPA-C23-T2, APPA-C23-T3, APPA-C23-T4, APPA-C23-T5.
  - Check storage, logs, screens and audit against the rules.
