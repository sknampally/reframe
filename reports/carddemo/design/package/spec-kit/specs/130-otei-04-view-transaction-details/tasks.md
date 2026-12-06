# Tasks: View transaction details (OTEI-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 141 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] OTEI-C04-T1 [data] Model the data the capability reads and writes. Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041.
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] OTEI-C04-T2 [business-rules] Implement the business rules. Requirements: OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-036. Rules: OTEI-BR-032, OTEI-BR-033, OTEI-BR-036. After: OTEI-C04-T1.
  - Keep each business rule exactly as specified.
- [ ] OTEI-C04-T3 [business-rules] Implement error handling and messages. Requirements: OTEI-REQ-F-037, OTEI-REQ-F-034, OTEI-REQ-F-035. Rules: OTEI-BR-034, OTEI-BR-035, OTEI-BR-037. After: OTEI-C04-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] OTEI-C04-T4 [api] Build the services behind the screens. Requirements: OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037. Rules: OTEI-BR-032, OTEI-BR-033, OTEI-BR-034, OTEI-BR-035, OTEI-BR-036, OTEI-BR-037. After: OTEI-C04-T1, OTEI-C04-T2, OTEI-C04-T3.
  - Expose the rules as the service the screens call.
- [ ] OTEI-C04-T5 [ui-modernization] Build the screen Transaction details (S-TRANSACTION-VIEW). Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041. Rules: OTEI-BR-030, OTEI-BR-031, OTEI-BR-032, OTEI-BR-034, OTEI-BR-035, OTEI-BR-036, OTEI-BR-037, OTEI-BR-038, OTEI-BR-039, OTEI-BR-040, OTEI-BR-041. After: OTEI-C04-T2, OTEI-C04-T3, OTEI-C04-T4.
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-VIEW.
  - page "Transaction details"
  - search "Transaction ID": Required: 'Tran ID can NOT be empty...'. Unknown: 'Transaction ID NOT found...'; the field keeps focus.
  - button "Look up"
  - button "Clear"
  - display "Transaction ID"
  - display "Amount"
  - link "Back to transactions"
  - message "Page message": Only the shortcuts shown act; any other key changes nothing and the page says 'Invalid key pressed. Please see below...'.
- [ ] OTEI-C04-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041. Criteria: OTEI-C04-AC-01, OTEI-C04-AC-02, OTEI-C04-AC-03, OTEI-C04-AC-04, OTEI-C04-AC-05, OTEI-C04-AC-06, OTEI-C04-AC-07, OTEI-C04-AC-08, OTEI-C04-AC-09, OTEI-C04-AC-10, OTEI-C04-AC-11, OTEI-C04-AC-12. Golden cases: OTEI-C04-GD-01, OTEI-C04-GD-02, OTEI-C04-GD-03, OTEI-C04-GD-04, OTEI-C04-GD-05, OTEI-C04-GD-06, OTEI-C04-GD-07, OTEI-C04-GD-08, OTEI-C04-GD-09, OTEI-C04-GD-10, OTEI-C04-GD-11, OTEI-C04-GD-12, OTEI-C04-GD-13. After: OTEI-C04-T1, OTEI-C04-T2, OTEI-C04-T3, OTEI-C04-T4, OTEI-C04-T5.
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C04.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] OTEI-C04-T7 [compliance] Review the handling of card data, money. Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041. After: OTEI-C04-T1, OTEI-C04-T2, OTEI-C04-T3, OTEI-C04-T4, OTEI-C04-T5.
  - Check storage, logs, screens and audit against the rules.
