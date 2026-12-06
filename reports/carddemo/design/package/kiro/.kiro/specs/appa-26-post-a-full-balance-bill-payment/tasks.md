# Implementation plan: Post a full-balance bill payment (APPA-C26)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 90 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C26-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156, APPA-REQ-F-157_
- [ ] 2. APPA-C26-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156_
  - _Rules: APPA-BR-192, APPA-BR-193, APPA-BR-194, APPA-BR-195, APPA-BR-196, APPA-BR-197, APPA-BR-198_
  - _After: APPA-C26-T1_
- [ ] 3. APPA-C26-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-157_
  - _Rules: APPA-BR-199_
  - _After: APPA-C26-T1_
- [ ] 4. APPA-C26-T4 [api] Build the services behind the screens
  - APPA-BR-197: The payment needs a keyed lookup from account ID to the card number linked to that account (the card-account link looked up by account rather than by card), so the card number can be stamped on the payment transaction; an index or query on account ID in the card-account link store serves this.
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156, APPA-REQ-F-157_
  - _Rules: APPA-BR-192, APPA-BR-193, APPA-BR-194, APPA-BR-195, APPA-BR-196, APPA-BR-197, APPA-BR-198, APPA-BR-199_
  - _After: APPA-C26-T1, APPA-C26-T2, APPA-C26-T3_
- [ ] 5. APPA-C26-T5 [ui-modernization] Build the screen Pay balance (S-BILL-PAYMENT)
  - To the prototype: ui-reference/index.html#/S-BILL-PAYMENT.
  - dialog "Pay the balance now?": Only Pay or Cancel can be chosen, so 'Invalid value. Valid values are (Y/N)...' cannot arise
  - button "Pay"
  - message "Payment result"
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156, APPA-REQ-F-157_
  - _Rules: APPA-BR-192, APPA-BR-193, APPA-BR-194, APPA-BR-195, APPA-BR-196, APPA-BR-197, APPA-BR-198, APPA-BR-199_
  - _After: APPA-C26-T2, APPA-C26-T3, APPA-C26-T4_
- [ ] 6. APPA-C26-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C26.json: 8 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156, APPA-REQ-F-157_
  - _Criteria: APPA-C26-AC-01, APPA-C26-AC-02, APPA-C26-AC-03, APPA-C26-AC-04, APPA-C26-AC-05, APPA-C26-AC-06, APPA-C26-AC-07, APPA-C26-AC-08, APPA-C26-AC-09, APPA-C26-AC-10_
  - _Golden cases: APPA-C26-GD-01, APPA-C26-GD-02, APPA-C26-GD-03, APPA-C26-GD-04, APPA-C26-GD-05, APPA-C26-GD-06, APPA-C26-GD-07, APPA-C26-GD-08_
  - _After: APPA-C26-T1, APPA-C26-T2, APPA-C26-T3, APPA-C26-T4, APPA-C26-T5_
- [ ] 7. APPA-C26-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156, APPA-REQ-F-157_
  - _After: APPA-C26-T1, APPA-C26-T2, APPA-C26-T3, APPA-C26-T4, APPA-C26-T5_
