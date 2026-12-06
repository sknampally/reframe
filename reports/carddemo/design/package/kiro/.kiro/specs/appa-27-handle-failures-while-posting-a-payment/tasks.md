# Implementation plan: Handle failures while posting a payment (APPA-C27)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 91 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C27-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
- [ ] 2. APPA-C27-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
  - _Rules: APPA-BR-200, APPA-BR-201, APPA-BR-202, APPA-BR-203, APPA-BR-204_
  - _After: APPA-C27-T1_
- [ ] 3. APPA-C27-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
  - _Rules: APPA-BR-200, APPA-BR-201, APPA-BR-202, APPA-BR-203, APPA-BR-204_
  - _After: APPA-C27-T1, APPA-C27-T2_
- [ ] 4. APPA-C27-T4 [ui-modernization] Build the screen Pay balance (S-BILL-PAYMENT)
  - To the prototype: ui-reference/index.html#/S-BILL-PAYMENT.
  - message "Payment result"
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
  - _Rules: APPA-BR-200, APPA-BR-201, APPA-BR-202, APPA-BR-203, APPA-BR-204_
  - _After: APPA-C27-T2, APPA-C27-T3_
- [ ] 5. APPA-C27-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C27.json: 11 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
  - _Criteria: APPA-C27-AC-01, APPA-C27-AC-02, APPA-C27-AC-03, APPA-C27-AC-04, APPA-C27-AC-05_
  - _Golden cases: APPA-C27-GD-01, APPA-C27-GD-02, APPA-C27-GD-03, APPA-C27-GD-04, APPA-C27-GD-05, APPA-C27-GD-06, APPA-C27-GD-07, APPA-C27-GD-08, APPA-C27-GD-09, APPA-C27-GD-10, APPA-C27-GD-11_
  - _After: APPA-C27-T1, APPA-C27-T2, APPA-C27-T3, APPA-C27-T4_
- [ ] 6. APPA-C27-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
  - _After: APPA-C27-T1, APPA-C27-T2, APPA-C27-T3, APPA-C27-T4_
