# Tasks: Identify the account and card for a new transaction (OTEI-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 46 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y, CVACT03Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] OTEI-C05-T1 [data] Model the data the capability reads and writes. Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045, OTEI-REQ-F-046, OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049, OTEI-REQ-F-050.
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
- [ ] OTEI-C05-T2 [business-rules] Implement the business rules. Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045, OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049. Rules: OTEI-BR-042, OTEI-BR-043, OTEI-BR-044, OTEI-BR-045, OTEI-BR-047, OTEI-BR-048, OTEI-BR-049. After: OTEI-C05-T1.
  - Keep each business rule exactly as specified.
- [ ] OTEI-C05-T3 [business-rules] Implement error handling and messages. Requirements: OTEI-REQ-F-046, OTEI-REQ-F-050. Rules: OTEI-BR-046, OTEI-BR-050. After: OTEI-C05-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] OTEI-C05-T4 [api] Build the services behind the screens. Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045, OTEI-REQ-F-046, OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049, OTEI-REQ-F-050. Rules: OTEI-BR-042, OTEI-BR-043, OTEI-BR-044, OTEI-BR-045, OTEI-BR-046, OTEI-BR-047, OTEI-BR-048, OTEI-BR-049, OTEI-BR-050. After: OTEI-C05-T1, OTEI-C05-T2, OTEI-C05-T3.
  - Expose the rules as the service the screens call.
- [ ] OTEI-C05-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD). Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-045, OTEI-REQ-F-047, OTEI-REQ-F-049. Rules: OTEI-BR-042, OTEI-BR-043, OTEI-BR-045, OTEI-BR-047, OTEI-BR-049. After: OTEI-C05-T2, OTEI-C05-T3, OTEI-C05-T4.
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - text "Account ID": 'Account or Card Number must be entered...'; 'Account ID must be Numeric...'; 'Account ID NOT found...'.
  - text "Card number": 'Card Number must be Numeric...'; 'Card Number NOT found...'.
- [ ] OTEI-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045, OTEI-REQ-F-046, OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049, OTEI-REQ-F-050. Criteria: OTEI-C05-AC-01, OTEI-C05-AC-02, OTEI-C05-AC-03, OTEI-C05-AC-04, OTEI-C05-AC-05, OTEI-C05-AC-06, OTEI-C05-AC-07, OTEI-C05-AC-08, OTEI-C05-AC-09, OTEI-C05-AC-10. Golden cases: OTEI-C05-GD-01, OTEI-C05-GD-02, OTEI-C05-GD-03, OTEI-C05-GD-04, OTEI-C05-GD-05, OTEI-C05-GD-06, OTEI-C05-GD-07, OTEI-C05-GD-08, OTEI-C05-GD-09, OTEI-C05-GD-10, OTEI-C05-GD-11, OTEI-C05-GD-12, OTEI-C05-GD-13, OTEI-C05-GD-14, OTEI-C05-GD-15, OTEI-C05-GD-16, OTEI-C05-GD-17, OTEI-C05-GD-18, OTEI-C05-GD-19. After: OTEI-C05-T1, OTEI-C05-T2, OTEI-C05-T3, OTEI-C05-T4, OTEI-C05-T5.
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C05.json: 19 cases, 12 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] OTEI-C05-T7 [compliance] Review the handling of card data, personal data. Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045, OTEI-REQ-F-046, OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049, OTEI-REQ-F-050. After: OTEI-C05-T1, OTEI-C05-T2, OTEI-C05-T3, OTEI-C05-T4, OTEI-C05-T5.
  - Check storage, logs, screens and audit against the rules.
