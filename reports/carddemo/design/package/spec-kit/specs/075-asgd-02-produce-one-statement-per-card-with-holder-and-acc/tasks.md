# Tasks: Produce one statement per card with holder and account details (ASGD-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 100 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ASGD-C02-T1 [data] Model the data the capability reads and writes. Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016.
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
- [ ] ASGD-C02-T2 [business-rules] Implement the business rules. Requirements: ASGD-REQ-F-008. Rules: ASGD-BR-009. After: ASGD-C02-T1.
  - Keep each business rule exactly as specified.
- [ ] ASGD-C02-T3 [business-rules] Implement error handling and messages. Requirements: ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016. Rules: ASGD-BR-010, ASGD-BR-011, ASGD-BR-012, ASGD-BR-013, ASGD-BR-014, ASGD-BR-015, ASGD-BR-016, ASGD-BR-017. After: ASGD-C02-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ASGD-C02-T4 [api] Build the scheduled job. Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016. Rules: ASGD-BR-009, ASGD-BR-010, ASGD-BR-011, ASGD-BR-012, ASGD-BR-013, ASGD-BR-014, ASGD-BR-015, ASGD-BR-016, ASGD-BR-017. After: ASGD-C02-T1, ASGD-C02-T2, ASGD-C02-T3.
  - Build the scheduled job: CBSTM03A in the legacy source.
- [ ] ASGD-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016. Criteria: ASGD-C02-AC-01, ASGD-C02-AC-02, ASGD-C02-AC-03, ASGD-C02-AC-04, ASGD-C02-AC-05, ASGD-C02-AC-06, ASGD-C02-AC-07, ASGD-C02-AC-08, ASGD-C02-AC-09, ASGD-C02-AC-10. Golden cases: ASGD-C02-GD-01, ASGD-C02-GD-02. After: ASGD-C02-T1, ASGD-C02-T2, ASGD-C02-T3, ASGD-C02-T4.
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASGD-C02.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ASGD-C02-T6 [compliance] Review the handling of card data, money, personal data. Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016. After: ASGD-C02-T1, ASGD-C02-T2, ASGD-C02-T3, ASGD-C02-T4.
  - Check storage, logs, screens and audit against the rules.
