# Tasks: Record pending authorizations and account totals (CAPAM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 104 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C02-T1 [data] Model the data the capability reads and writes. Requirements: CAPAM-REQ-F-012, CAPAM-REQ-F-013, CAPAM-REQ-F-014, CAPAM-REQ-F-015.
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
- [ ] CAPAM-C02-T2 [business-rules] Implement the business rules. Requirements: CAPAM-REQ-F-012. Rules: CAPAM-BR-013. After: CAPAM-C02-T1.
  - Keep each business rule exactly as specified.
- [ ] CAPAM-C02-T3 [business-rules] Implement error handling and messages. Requirements: CAPAM-REQ-F-014. Rules: CAPAM-BR-015. After: CAPAM-C02-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CAPAM-C02-T4 [api] Build the services behind the screens. Requirements: CAPAM-REQ-F-013, CAPAM-REQ-F-015. Rules: CAPAM-BR-014, CAPAM-BR-016. After: CAPAM-C02-T1, CAPAM-C02-T2, CAPAM-C02-T3.
  - CAPAM-BR-014: An upsert of the summary keyed by account id, in the same transaction as the authorization detail it reflects.
  - CAPAM-BR-016: Store the authorization date and time to the millisecond and index details by account and time descending, so they read newest first. The inverted date and time key (99999 minus the date, 999999999 minus the time) is needed only where data is exchanged with the legacy store.
- [ ] CAPAM-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-012, CAPAM-REQ-F-013, CAPAM-REQ-F-014, CAPAM-REQ-F-015. Criteria: CAPAM-C02-AC-01, CAPAM-C02-AC-02, CAPAM-C02-AC-03, CAPAM-C02-AC-04, CAPAM-C02-AC-05, CAPAM-C02-AC-06, CAPAM-C02-AC-07, CAPAM-C02-AC-08. Golden cases: CAPAM-C02-GD-01, CAPAM-C02-GD-02, CAPAM-C02-GD-03, CAPAM-C02-GD-04. After: CAPAM-C02-T1, CAPAM-C02-T2, CAPAM-C02-T3, CAPAM-C02-T4.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C02.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CAPAM-C02-T6 [compliance] Review the handling of card data, money. Requirements: CAPAM-REQ-F-012, CAPAM-REQ-F-013, CAPAM-REQ-F-014, CAPAM-REQ-F-015. After: CAPAM-C02-T1, CAPAM-C02-T2, CAPAM-C02-T3, CAPAM-C02-T4.
  - Check storage, logs, screens and audit against the rules.
