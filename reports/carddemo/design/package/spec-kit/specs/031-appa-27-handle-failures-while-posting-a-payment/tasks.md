# Tasks: Handle failures while posting a payment (APPA-C27)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 91 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C27-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] APPA-C27-T2 [business-rules] Implement error handling and messages. Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162. Rules: APPA-BR-200, APPA-BR-201, APPA-BR-202, APPA-BR-203, APPA-BR-204. After: APPA-C27-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] APPA-C27-T3 [api] Build the services behind the screens. Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162. Rules: APPA-BR-200, APPA-BR-201, APPA-BR-202, APPA-BR-203, APPA-BR-204. After: APPA-C27-T1, APPA-C27-T2.
  - Expose the rules as the service the screens call.
- [ ] APPA-C27-T4 [ui-modernization] Build the screen Pay balance (S-BILL-PAYMENT). Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162. Rules: APPA-BR-200, APPA-BR-201, APPA-BR-202, APPA-BR-203, APPA-BR-204. After: APPA-C27-T2, APPA-C27-T3.
  - To the prototype: ui-reference/index.html#/S-BILL-PAYMENT.
  - message "Payment result"
- [ ] APPA-C27-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162. Criteria: APPA-C27-AC-01, APPA-C27-AC-02, APPA-C27-AC-03, APPA-C27-AC-04, APPA-C27-AC-05. Golden cases: APPA-C27-GD-01, APPA-C27-GD-02, APPA-C27-GD-03, APPA-C27-GD-04, APPA-C27-GD-05, APPA-C27-GD-06, APPA-C27-GD-07, APPA-C27-GD-08, APPA-C27-GD-09, APPA-C27-GD-10, APPA-C27-GD-11. After: APPA-C27-T1, APPA-C27-T2, APPA-C27-T3, APPA-C27-T4.
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C27.json: 11 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] APPA-C27-T6 [compliance] Review the handling of card data, money. Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162. After: APPA-C27-T1, APPA-C27-T2, APPA-C27-T3, APPA-C27-T4.
  - Check storage, logs, screens and audit against the rules.
