# Implementation plan: Select the period's transactions sorted by card (DTRB-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of DTRB-C04 Print transaction details with page, account and grand totals.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

**Order of replacement:** 67 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk.

- [ ] 1. DTRB-C02-T1 [business-rules] Within DTRB-C04 Print transaction details with page, account and grand totals: implement the business rules
  - Build this inside DTRB-C04 Print transaction details with page, account and grand totals, not as a step of its own: this capability only moves or prepares data for it.
  - Keep each business rule exactly as specified.
  - _Requirements: DTRB-REQ-F-004_
  - _Rules: DTRB-BR-004_
- [ ] 2. DTRB-C02-T2 [business-rules] Within DTRB-C04 Print transaction details with page, account and grand totals: implement error handling and messages
  - Build this inside DTRB-C04 Print transaction details with page, account and grand totals, not as a step of its own: this capability only moves or prepares data for it.
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTRB-REQ-F-006, DTRB-REQ-F-007_
  - _Rules: DTRB-BR-006_
- [ ] 3. DTRB-C02-T3 [api] Within DTRB-C04 Print transaction details with page, account and grand totals: build the scheduled job
  - Build this inside DTRB-C04 Print transaction details with page, account and grand totals, not as a step of its own: this capability only moves or prepares data for it.
  - DTRB-BR-005: The report needs its input in ascending card number order. A query against the latest backup, filtered on processing date and ordered by card number, is enough. The selected transactions keep the same fields as the backup, and no separate stored copy is needed unless it is wanted for re-runs.
  - DTRB-BR-007: The report step runs only after the selection succeeds, as the next step of the same scheduled job. It needs keyed lookups to the card-to-account cross-reference, the transaction types and the transaction categories, and it reads the reporting start and end dates from the date parameter.
  - DTRB-BR-008: Store each run's report as a new, retained report version in a fixed-width printable layout of 133-character lines. Publish it only when the run succeeds and discard it when the run fails, so readers never see a partial report.
  - _Requirements: DTRB-REQ-F-005, DTRB-REQ-F-008, DTRB-REQ-F-009_
  - _Rules: DTRB-BR-005, DTRB-BR-007, DTRB-BR-008_
  - _After: DTRB-C02-T1, DTRB-C02-T2_
- [ ] 4. DTRB-C02-T4 [test-generation] Within DTRB-C04 Print transaction details with page, account and grand totals: write a test for every acceptance criterion, and run the golden dataset
  - Build this inside DTRB-C04 Print transaction details with page, account and grand totals, not as a step of its own: this capability only moves or prepares data for it.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTRB-C02.json: 5 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTRB-REQ-F-004, DTRB-REQ-F-005, DTRB-REQ-F-006, DTRB-REQ-F-007, DTRB-REQ-F-008, DTRB-REQ-F-009_
  - _Criteria: DTRB-C02-AC-01, DTRB-C02-AC-02, DTRB-C02-AC-03, DTRB-C02-AC-04, DTRB-C02-AC-05, DTRB-C02-AC-06, DTRB-C02-AC-07, DTRB-C02-AC-08, DTRB-C02-AC-09_
  - _Golden cases: DTRB-C02-GD-01, DTRB-C02-GD-02, DTRB-C02-GD-03, DTRB-C02-GD-04, DTRB-C02-GD-05_
  - _After: DTRB-C02-T1, DTRB-C02-T2, DTRB-C02-T3_
- [ ] 5. DTRB-C02-T5 [compliance] Within DTRB-C04 Print transaction details with page, account and grand totals: review the handling of card data
  - Build this inside DTRB-C04 Print transaction details with page, account and grand totals, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTRB-REQ-F-004, DTRB-REQ-F-005, DTRB-REQ-F-006, DTRB-REQ-F-007, DTRB-REQ-F-008, DTRB-REQ-F-009_
  - _After: DTRB-C02-T1, DTRB-C02-T2, DTRB-C02-T3_
