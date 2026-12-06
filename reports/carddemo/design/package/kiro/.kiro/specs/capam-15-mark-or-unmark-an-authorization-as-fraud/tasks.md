# Implementation plan: Mark or unmark an authorization as fraud (CAPAM-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 137 of 152, money, security and audit. Money, security or audit, so last: it touches audit, card data, money, personal data, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

- [ ] 1. CAPAM-C15-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): AUTHFRDS (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
  - _Requirements: CAPAM-REQ-F-127, CAPAM-REQ-F-128, CAPAM-REQ-F-129, CAPAM-REQ-F-130, CAPAM-REQ-F-131, CAPAM-REQ-F-132, CAPAM-REQ-F-133, CAPAM-REQ-F-134, CAPAM-REQ-F-135, CAPAM-REQ-F-136, CAPAM-REQ-F-137, CAPAM-REQ-F-138, CAPAM-REQ-F-139, CAPAM-REQ-F-140, CAPAM-REQ-F-141_
- [ ] 2. CAPAM-C15-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-127, CAPAM-REQ-F-128, CAPAM-REQ-F-129, CAPAM-REQ-F-130, CAPAM-REQ-F-131, CAPAM-REQ-F-133, CAPAM-REQ-F-134, CAPAM-REQ-F-136_
  - _Rules: CAPAM-BR-139, CAPAM-BR-140, CAPAM-BR-141, CAPAM-BR-142, CAPAM-BR-143, CAPAM-BR-145, CAPAM-BR-146, CAPAM-BR-148_
  - _After: CAPAM-C15-T1_
- [ ] 3. CAPAM-C15-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-135, CAPAM-REQ-F-137, CAPAM-REQ-F-138, CAPAM-REQ-F-139, CAPAM-REQ-F-140, CAPAM-REQ-F-141_
  - _Rules: CAPAM-BR-147, CAPAM-BR-149, CAPAM-BR-150, CAPAM-BR-151, CAPAM-BR-152, CAPAM-BR-153_
  - _After: CAPAM-C15-T1_
- [ ] 4. CAPAM-C15-T4 [api] Build the services behind the screens
  - CAPAM-BR-144: The fraud log is keyed by card number and authorization timestamp. Store the authorization's real date and time (to the millisecond) on the authorization itself, so the fraud log key can be taken directly. Only data migrated from the old store needs the time recovered as 999999999 minus the complemented time key.
  - _Requirements: CAPAM-REQ-F-132_
  - _Rules: CAPAM-BR-144_
  - _After: CAPAM-C15-T1, CAPAM-C15-T2, CAPAM-C15-T3_
- [ ] 5. CAPAM-C15-T5 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - button "Mark as fraud / Remove fraud mark"
  - dialog "Confirm fraud change"
  - message "Fraud change result"
  - _Requirements: CAPAM-REQ-F-128, CAPAM-REQ-F-129, CAPAM-REQ-F-137, CAPAM-REQ-F-140_
  - _Rules: CAPAM-BR-140, CAPAM-BR-141, CAPAM-BR-147, CAPAM-BR-149, CAPAM-BR-152_
  - _After: CAPAM-C15-T2, CAPAM-C15-T3, CAPAM-C15-T4_
- [ ] 6. CAPAM-C15-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 19 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C15.json: 17 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-127, CAPAM-REQ-F-128, CAPAM-REQ-F-129, CAPAM-REQ-F-130, CAPAM-REQ-F-131, CAPAM-REQ-F-132, CAPAM-REQ-F-133, CAPAM-REQ-F-134, CAPAM-REQ-F-135, CAPAM-REQ-F-136, CAPAM-REQ-F-137, CAPAM-REQ-F-138, CAPAM-REQ-F-139, CAPAM-REQ-F-140, CAPAM-REQ-F-141_
  - _Criteria: CAPAM-C15-AC-01, CAPAM-C15-AC-02, CAPAM-C15-AC-03, CAPAM-C15-AC-04, CAPAM-C15-AC-05, CAPAM-C15-AC-06, CAPAM-C15-AC-07, CAPAM-C15-AC-08, CAPAM-C15-AC-09, CAPAM-C15-AC-10, CAPAM-C15-AC-11, CAPAM-C15-AC-12, CAPAM-C15-AC-13, CAPAM-C15-AC-14, CAPAM-C15-AC-15, CAPAM-C15-AC-16, CAPAM-C15-AC-17, CAPAM-C15-AC-18, CAPAM-C15-AC-19_
  - _Golden cases: CAPAM-C15-GD-01, CAPAM-C15-GD-02, CAPAM-C15-GD-03, CAPAM-C15-GD-04, CAPAM-C15-GD-05, CAPAM-C15-GD-06, CAPAM-C15-GD-07, CAPAM-C15-GD-08, CAPAM-C15-GD-09, CAPAM-C15-GD-10, CAPAM-C15-GD-11, CAPAM-C15-GD-12, CAPAM-C15-GD-13, CAPAM-C15-GD-14, CAPAM-C15-GD-15, CAPAM-C15-GD-16, CAPAM-C15-GD-17_
  - _After: CAPAM-C15-T1, CAPAM-C15-T2, CAPAM-C15-T3, CAPAM-C15-T4, CAPAM-C15-T5_
- [ ] 7. CAPAM-C15-T7 [compliance] Review the handling of audit, card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-127, CAPAM-REQ-F-128, CAPAM-REQ-F-129, CAPAM-REQ-F-130, CAPAM-REQ-F-131, CAPAM-REQ-F-132, CAPAM-REQ-F-133, CAPAM-REQ-F-134, CAPAM-REQ-F-135, CAPAM-REQ-F-136, CAPAM-REQ-F-137, CAPAM-REQ-F-138, CAPAM-REQ-F-139, CAPAM-REQ-F-140, CAPAM-REQ-F-141_
  - _After: CAPAM-C15-T1, CAPAM-C15-T2, CAPAM-C15-T3, CAPAM-C15-T4, CAPAM-C15-T5_
