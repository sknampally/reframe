# Tasks: Purge expired pending authorizations (CAPAM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 143 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C03-T1 [data] Model the data the capability reads and writes. Requirements: CAPAM-REQ-F-016, CAPAM-REQ-F-017, CAPAM-REQ-F-018, CAPAM-REQ-F-019, CAPAM-REQ-F-020, CAPAM-REQ-F-021, CAPAM-REQ-F-022, CAPAM-REQ-F-023, CAPAM-REQ-F-024, CAPAM-REQ-F-025, CAPAM-REQ-F-026, CAPAM-REQ-F-027, CAPAM-REQ-F-028.
  - Stored records (file records, tables or entities): CIPAUSMY (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY.
- [ ] CAPAM-C03-T2 [business-rules] Implement the business rules. Requirements: CAPAM-REQ-F-017, CAPAM-REQ-F-018, CAPAM-REQ-F-020, CAPAM-REQ-F-021, CAPAM-REQ-F-022, CAPAM-REQ-F-023, CAPAM-REQ-F-024, CAPAM-REQ-F-028. Rules: CAPAM-BR-018, CAPAM-BR-019, CAPAM-BR-021, CAPAM-BR-022, CAPAM-BR-023, CAPAM-BR-024, CAPAM-BR-025, CAPAM-BR-029. After: CAPAM-C03-T1.
  - Keep each business rule exactly as specified.
- [ ] CAPAM-C03-T3 [business-rules] Implement error handling and messages. Requirements: CAPAM-REQ-F-019, CAPAM-REQ-F-025, CAPAM-REQ-F-026. Rules: CAPAM-BR-020, CAPAM-BR-026, CAPAM-BR-027. After: CAPAM-C03-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CAPAM-C03-T4 [api] Build the scheduled job. Requirements: CAPAM-REQ-F-016, CAPAM-REQ-F-027. Rules: CAPAM-BR-017, CAPAM-BR-028. After: CAPAM-C03-T1, CAPAM-C03-T2, CAPAM-C03-T3.
  - CAPAM-BR-017: A batch pass over all account summaries in key order, checking each summary's details, deleting the expired ones and then deciding on the summary. It commits per summary at checkpoint intervals so it can restart from the last committed account, and it stops on the first error.
  - CAPAM-BR-028: A scheduled job in the batch scheduler running the purge with job parameters '00,00001,00001,Y': expiry days, checkpoint frequency, checkpoint-message frequency, debug flag.
- [ ] CAPAM-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-016, CAPAM-REQ-F-017, CAPAM-REQ-F-018, CAPAM-REQ-F-019, CAPAM-REQ-F-020, CAPAM-REQ-F-021, CAPAM-REQ-F-022, CAPAM-REQ-F-023, CAPAM-REQ-F-024, CAPAM-REQ-F-025, CAPAM-REQ-F-026, CAPAM-REQ-F-027, CAPAM-REQ-F-028. Criteria: CAPAM-C03-AC-01, CAPAM-C03-AC-02, CAPAM-C03-AC-03, CAPAM-C03-AC-04, CAPAM-C03-AC-05, CAPAM-C03-AC-06, CAPAM-C03-AC-07, CAPAM-C03-AC-08, CAPAM-C03-AC-09, CAPAM-C03-AC-10, CAPAM-C03-AC-11, CAPAM-C03-AC-12, CAPAM-C03-AC-13, CAPAM-C03-AC-14, CAPAM-C03-AC-15, CAPAM-C03-AC-16, CAPAM-C03-AC-17, CAPAM-C03-AC-18, CAPAM-C03-AC-19. Golden cases: CAPAM-C03-GD-01, CAPAM-C03-GD-02, CAPAM-C03-GD-03, CAPAM-C03-GD-04, CAPAM-C03-GD-05, CAPAM-C03-GD-06, CAPAM-C03-GD-07, CAPAM-C03-GD-08, CAPAM-C03-GD-09, CAPAM-C03-GD-10, CAPAM-C03-GD-11, CAPAM-C03-GD-12, CAPAM-C03-GD-13, CAPAM-C03-GD-14, CAPAM-C03-GD-15, CAPAM-C03-GD-16, CAPAM-C03-GD-17. After: CAPAM-C03-T1, CAPAM-C03-T2, CAPAM-C03-T3, CAPAM-C03-T4.
  - 19 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C03.json: 17 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CAPAM-C03-T6 [compliance] Review the handling of card data, money. Requirements: CAPAM-REQ-F-016, CAPAM-REQ-F-017, CAPAM-REQ-F-018, CAPAM-REQ-F-019, CAPAM-REQ-F-020, CAPAM-REQ-F-021, CAPAM-REQ-F-022, CAPAM-REQ-F-023, CAPAM-REQ-F-024, CAPAM-REQ-F-025, CAPAM-REQ-F-026, CAPAM-REQ-F-027, CAPAM-REQ-F-028. After: CAPAM-C03-T1, CAPAM-C03-T2, CAPAM-C03-T3, CAPAM-C03-T4.
  - Check storage, logs, screens and audit against the rules.
