# Tasks: Enter Bill Payment from an active session (APPA-C24)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 88 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C24-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-143, APPA-REQ-N-002.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] APPA-C24-T2 [business-rules] Implement the business rules. Requirements: APPA-REQ-N-002. Rules: APPA-BR-182. After: APPA-C24-T1.
  - Keep each business rule exactly as specified.
- [ ] APPA-C24-T3 [business-rules] Implement error handling and messages. Requirements: APPA-REQ-F-143. Rules: APPA-BR-181. After: APPA-C24-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] APPA-C24-T4 [api] Build the services behind the screens. Requirements: APPA-REQ-F-143, APPA-REQ-N-002. Rules: APPA-BR-181, APPA-BR-182. After: APPA-C24-T1, APPA-C24-T2, APPA-C24-T3.
  - Expose the rules as the service the screens call.
- [ ] APPA-C24-T5 [ui-modernization] Build the screen Pay balance (S-BILL-PAYMENT). Requirements: APPA-REQ-F-143. Rules: APPA-BR-181. After: APPA-C24-T2, APPA-C24-T3, APPA-C24-T4.
  - To the prototype: ui-reference/index.html#/S-BILL-PAYMENT.
  - form "Account to pay"
- [ ] APPA-C24-T6 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL). Requirements: APPA-REQ-N-002. Rules: APPA-BR-182. After: APPA-C24-T2, APPA-C24-T3, APPA-C24-T4.
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - message "Session required"
- [ ] APPA-C24-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: APPA-REQ-F-143, APPA-REQ-N-002. Criteria: APPA-C24-AC-01, APPA-C24-AC-02. Golden cases: APPA-C24-GD-01, APPA-C24-GD-02. After: APPA-C24-T1, APPA-C24-T2, APPA-C24-T3, APPA-C24-T4, APPA-C24-T5, APPA-C24-T6.
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C24.json: 2 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] APPA-C24-T8 [compliance] Review the handling of security. Requirements: APPA-REQ-F-143, APPA-REQ-N-002. After: APPA-C24-T1, APPA-C24-T2, APPA-C24-T3, APPA-C24-T4, APPA-C24-T5, APPA-C24-T6.
  - Check storage, logs, screens and audit against the rules.
