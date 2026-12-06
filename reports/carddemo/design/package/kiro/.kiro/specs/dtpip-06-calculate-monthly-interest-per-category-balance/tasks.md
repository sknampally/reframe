# Implementation plan: Calculate monthly interest per category balance (DTPIP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds DTPIP-C09 Reload disclosure group and category balance masters**, which only move or prepare data for this capability: their business needs are built here.

**Order of replacement:** 116 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. DTPIP-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA02Y, CVTRA05Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-028, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-036, DTPIP-REQ-F-037_
- [ ] 2. DTPIP-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: DTPIP-BR-041.
  - _Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-037, DTPIP-REQ-F-036_
  - _Rules: DTPIP-BR-033, DTPIP-BR-035, DTPIP-BR-036, DTPIP-BR-037, DTPIP-BR-038, DTPIP-BR-039, DTPIP-BR-040, DTPIP-BR-041, DTPIP-BR-042_
  - _After: DTPIP-C06-T1_
- [ ] 3. DTPIP-C06-T3 [api] Build the scheduled job
  - DTPIP-BR-034: A monthly scheduled job. It reads the category balances in account order, looks up the card by account id and the rate by group, type and category, and updates accounts while other readers may still read these data.
  - _Requirements: DTPIP-REQ-F-028_
  - _Rules: DTPIP-BR-034_
  - _After: DTPIP-C06-T1, DTPIP-C06-T2_
- [ ] 4. DTPIP-C06-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C06.json: 19 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-028, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-036, DTPIP-REQ-F-037_
  - _Criteria: DTPIP-C06-AC-01, DTPIP-C06-AC-02, DTPIP-C06-AC-03, DTPIP-C06-AC-04, DTPIP-C06-AC-05, DTPIP-C06-AC-06, DTPIP-C06-AC-07, DTPIP-C06-AC-08, DTPIP-C06-AC-09, DTPIP-C06-AC-10, DTPIP-C06-AC-11, DTPIP-C06-AC-12, DTPIP-C06-AC-13, DTPIP-C06-AC-14, DTPIP-C06-AC-15, DTPIP-C06-AC-16_
  - _Golden cases: DTPIP-C06-GD-01, DTPIP-C06-GD-02, DTPIP-C06-GD-03, DTPIP-C06-GD-04, DTPIP-C06-GD-05, DTPIP-C06-GD-06, DTPIP-C06-GD-07, DTPIP-C06-GD-08, DTPIP-C06-GD-09, DTPIP-C06-GD-10, DTPIP-C06-GD-11, DTPIP-C06-GD-12, DTPIP-C06-GD-13, DTPIP-C06-GD-14, DTPIP-C06-GD-15, DTPIP-C06-GD-16, DTPIP-C06-GD-17, DTPIP-C06-GD-18, DTPIP-C06-GD-19_
  - _After: DTPIP-C06-T1, DTPIP-C06-T2, DTPIP-C06-T3_
- [ ] 5. DTPIP-C06-T5 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-028, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-036, DTPIP-REQ-F-037_
  - _After: DTPIP-C06-T1, DTPIP-C06-T2, DTPIP-C06-T3_
