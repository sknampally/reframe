# Tasks: Calculate monthly interest per category balance (DTPIP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds DTPIP-C09 Reload disclosure group and category balance masters**, which only move or prepare data for this capability: their business needs are built here.

**Order of replacement:** 116 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] DTPIP-C06-T1 [data] Model the data the capability reads and writes. Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-028, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-036, DTPIP-REQ-F-037.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA02Y, CVTRA05Y (see data-contracts.md).
- [ ] DTPIP-C06-T2 [business-rules] Implement the business rules. Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-037, DTPIP-REQ-F-036. Rules: DTPIP-BR-033, DTPIP-BR-035, DTPIP-BR-036, DTPIP-BR-037, DTPIP-BR-038, DTPIP-BR-039, DTPIP-BR-040, DTPIP-BR-041, DTPIP-BR-042. After: DTPIP-C06-T1.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: DTPIP-BR-041.
- [ ] DTPIP-C06-T3 [api] Build the scheduled job. Requirements: DTPIP-REQ-F-028. Rules: DTPIP-BR-034. After: DTPIP-C06-T1, DTPIP-C06-T2.
  - DTPIP-BR-034: A monthly scheduled job. It reads the category balances in account order, looks up the card by account id and the rate by group, type and category, and updates accounts while other readers may still read these data.
- [ ] DTPIP-C06-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-028, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-036, DTPIP-REQ-F-037. Criteria: DTPIP-C06-AC-01, DTPIP-C06-AC-02, DTPIP-C06-AC-03, DTPIP-C06-AC-04, DTPIP-C06-AC-05, DTPIP-C06-AC-06, DTPIP-C06-AC-07, DTPIP-C06-AC-08, DTPIP-C06-AC-09, DTPIP-C06-AC-10, DTPIP-C06-AC-11, DTPIP-C06-AC-12, DTPIP-C06-AC-13, DTPIP-C06-AC-14, DTPIP-C06-AC-15, DTPIP-C06-AC-16. Golden cases: DTPIP-C06-GD-01, DTPIP-C06-GD-02, DTPIP-C06-GD-03, DTPIP-C06-GD-04, DTPIP-C06-GD-05, DTPIP-C06-GD-06, DTPIP-C06-GD-07, DTPIP-C06-GD-08, DTPIP-C06-GD-09, DTPIP-C06-GD-10, DTPIP-C06-GD-11, DTPIP-C06-GD-12, DTPIP-C06-GD-13, DTPIP-C06-GD-14, DTPIP-C06-GD-15, DTPIP-C06-GD-16, DTPIP-C06-GD-17, DTPIP-C06-GD-18, DTPIP-C06-GD-19. After: DTPIP-C06-T1, DTPIP-C06-T2, DTPIP-C06-T3.
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C06.json: 19 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] DTPIP-C06-T5 [compliance] Review the handling of card data, money. Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-028, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-036, DTPIP-REQ-F-037. After: DTPIP-C06-T1, DTPIP-C06-T2, DTPIP-C06-T3.
  - Check storage, logs, screens and audit against the rules.
