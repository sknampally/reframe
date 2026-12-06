# Implementation plan: Select account and confirm a bill payment (APPA-C25)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 89 of 152, money, security and audit. Money, security or audit, so last: it touches money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C25-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-146, APPA-REQ-F-147, APPA-REQ-F-148, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
- [ ] 2. APPA-C25-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-147, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
  - _Rules: APPA-BR-183, APPA-BR-184, APPA-BR-186, APPA-BR-187, APPA-BR-189, APPA-BR-190, APPA-BR-191_
  - _After: APPA-C25-T1_
- [ ] 3. APPA-C25-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-146, APPA-REQ-F-148_
  - _Rules: APPA-BR-185, APPA-BR-188_
  - _After: APPA-C25-T1_
- [ ] 4. APPA-C25-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-146, APPA-REQ-F-147, APPA-REQ-F-148, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
  - _Rules: APPA-BR-183, APPA-BR-184, APPA-BR-185, APPA-BR-186, APPA-BR-187, APPA-BR-188, APPA-BR-189, APPA-BR-190, APPA-BR-191_
  - _After: APPA-C25-T1, APPA-C25-T2, APPA-C25-T3_
- [ ] 5. APPA-C25-T5 [ui-modernization] Build the screen Pay balance (S-BILL-PAYMENT)
  - To the prototype: ui-reference/index.html#/S-BILL-PAYMENT.
  - text "Account ID": Blank: 'Acct ID can NOT be empty...'; unknown: 'Account ID NOT found...'
  - display "Current balance": Zero or less: 'You have nothing to pay...' and Pay is not offered
  - dialog "Pay the balance now?": Only Pay or Cancel can be chosen, so 'Invalid value. Valid values are (Y/N)...' cannot arise
  - button "Pay"
  - button "Cancel"
  - message "Payment result"
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-146, APPA-REQ-F-147, APPA-REQ-F-148, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
  - _Rules: APPA-BR-183, APPA-BR-184, APPA-BR-185, APPA-BR-186, APPA-BR-187, APPA-BR-188, APPA-BR-189, APPA-BR-190, APPA-BR-191_
  - _After: APPA-C25-T2, APPA-C25-T3, APPA-C25-T4_
- [ ] 6. APPA-C25-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C25.json: 19 cases, 11 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-146, APPA-REQ-F-147, APPA-REQ-F-148, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
  - _Criteria: APPA-C25-AC-01, APPA-C25-AC-02, APPA-C25-AC-03, APPA-C25-AC-04, APPA-C25-AC-05, APPA-C25-AC-06, APPA-C25-AC-07, APPA-C25-AC-08, APPA-C25-AC-09, APPA-C25-AC-10, APPA-C25-AC-11_
  - _Golden cases: APPA-C25-GD-01, APPA-C25-GD-02, APPA-C25-GD-03, APPA-C25-GD-04, APPA-C25-GD-05, APPA-C25-GD-06, APPA-C25-GD-07, APPA-C25-GD-08, APPA-C25-GD-09, APPA-C25-GD-10, APPA-C25-GD-11, APPA-C25-GD-12, APPA-C25-GD-13, APPA-C25-GD-14, APPA-C25-GD-15, APPA-C25-GD-16, APPA-C25-GD-17, APPA-C25-GD-18, APPA-C25-GD-19_
  - _After: APPA-C25-T1, APPA-C25-T2, APPA-C25-T3, APPA-C25-T4, APPA-C25-T5_
- [ ] 7. APPA-C25-T7 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-146, APPA-REQ-F-147, APPA-REQ-F-148, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
  - _After: APPA-C25-T1, APPA-C25-T2, APPA-C25-T3, APPA-C25-T4, APPA-C25-T5_
