# Tasks: Print transaction details with page, account and grand totals (DTRB-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds DTRB-C02 Select the period's transactions sorted by card**, which only move or prepare data for this capability: their business needs are built here.

**Order of replacement:** 139 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Find the account to update: they share CVACT03Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] DTRB-C04-T1 [data] Model the data the capability reads and writes. Requirements: DTRB-REQ-F-015, DTRB-REQ-F-016, DTRB-REQ-F-017, DTRB-REQ-F-018, DTRB-REQ-F-019, DTRB-REQ-F-020, DTRB-REQ-F-021, DTRB-REQ-F-022, DTRB-REQ-F-023, DTRB-REQ-F-024.
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA03Y, CVTRA04Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: CVTRA07Y.
- [ ] DTRB-C04-T2 [business-rules] Implement the business rules. Requirements: DTRB-REQ-F-019, DTRB-REQ-F-022, DTRB-REQ-F-023, DTRB-REQ-F-024. Rules: DTRB-BR-017, DTRB-BR-020, DTRB-BR-021, DTRB-BR-022. After: DTRB-C04-T1.
  - Keep each business rule exactly as specified.
- [ ] DTRB-C04-T3 [business-rules] Implement error handling and messages. Requirements: DTRB-REQ-F-017, DTRB-REQ-F-018, DTRB-REQ-F-020, DTRB-REQ-F-021. Rules: DTRB-BR-014, DTRB-BR-015, DTRB-BR-016, DTRB-BR-018, DTRB-BR-019. After: DTRB-C04-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] DTRB-C04-T4 [api] Build the scheduled job. Requirements: DTRB-REQ-F-015, DTRB-REQ-F-016. Rules: DTRB-BR-014. After: DTRB-C04-T1, DTRB-C04-T2, DTRB-C04-T3.
  - DTRB-BR-014: Enriching each transaction needs three keyed lookups: card number to account, type code to type description, and type code plus category code to category description. The account lookup is needed only when the card number changes, so the current card's account can be held in memory. A missing reference record fails the whole run, which is reported as abend 999 with 'INVALID CARD NUMBER : ', 'INVALID TRANSACTION TYPE : ' or 'INVALID TRAN CATG KEY : ' and the key.
- [ ] DTRB-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: DTRB-REQ-F-015, DTRB-REQ-F-016, DTRB-REQ-F-017, DTRB-REQ-F-018, DTRB-REQ-F-019, DTRB-REQ-F-020, DTRB-REQ-F-021, DTRB-REQ-F-022, DTRB-REQ-F-023, DTRB-REQ-F-024. Criteria: DTRB-C04-AC-01, DTRB-C04-AC-02, DTRB-C04-AC-03, DTRB-C04-AC-04, DTRB-C04-AC-05, DTRB-C04-AC-06, DTRB-C04-AC-07, DTRB-C04-AC-08, DTRB-C04-AC-09, DTRB-C04-AC-10, DTRB-C04-AC-11, DTRB-C04-AC-12. Golden cases: DTRB-C04-GD-01, DTRB-C04-GD-02, DTRB-C04-GD-03, DTRB-C04-GD-04, DTRB-C04-GD-05, DTRB-C04-GD-06, DTRB-C04-GD-07, DTRB-C04-GD-08, DTRB-C04-GD-09, DTRB-C04-GD-10, DTRB-C04-GD-11, DTRB-C04-GD-12, DTRB-C04-GD-13. After: DTRB-C04-T1, DTRB-C04-T2, DTRB-C04-T3, DTRB-C04-T4.
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTRB-C04.json: 13 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] DTRB-C04-T6 [compliance] Review the handling of card data, money. Requirements: DTRB-REQ-F-015, DTRB-REQ-F-016, DTRB-REQ-F-017, DTRB-REQ-F-018, DTRB-REQ-F-019, DTRB-REQ-F-020, DTRB-REQ-F-021, DTRB-REQ-F-022, DTRB-REQ-F-023, DTRB-REQ-F-024. After: DTRB-C04-T1, DTRB-C04-T2, DTRB-C04-T3, DTRB-C04-T4.
  - Check storage, logs, screens and audit against the rules.
