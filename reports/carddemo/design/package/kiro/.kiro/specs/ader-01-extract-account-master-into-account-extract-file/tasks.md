# Implementation plan: Extract account master into account extract file (ADER-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds ADER-C02 Build account balance array record, ADER-C03 Write variable-length account status and balance records**, which only move or prepare data for this capability: their business needs are built here.

**Order of replacement:** 72 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk.

- [ ] 1. ADER-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
  - Working records it passes or builds: CODATECN.
  - _Requirements: ADER-REQ-F-001, ADER-REQ-F-002, ADER-REQ-F-003, ADER-REQ-F-004, ADER-REQ-F-005, ADER-REQ-F-006, ADER-REQ-F-007, ADER-REQ-F-008, ADER-REQ-F-009, ADER-REQ-F-010_
- [ ] 2. ADER-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ADER-BR-008, ADER-BR-009.
  - _Requirements: ADER-REQ-F-003, ADER-REQ-F-008, ADER-REQ-F-009_
  - _Rules: ADER-BR-003, ADER-BR-008, ADER-BR-009_
  - _After: ADER-C01-T1_
- [ ] 3. ADER-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ADER-REQ-F-005, ADER-REQ-F-010_
  - _Rules: ADER-BR-005, ADER-BR-010_
  - _After: ADER-C01-T1_
- [ ] 4. ADER-C01-T4 [api] Build the scheduled job
  - ADER-BR-001: Each run replaces the previous extract outputs: clear or supersede the earlier extract before writing the new one, so consumers never see a mix of old and new data.
  - ADER-BR-002: A scheduled batch job that reads all accounts read-only (without blocking online use) and writes three outputs: the account extract, the balance array extract and the status/balance extract. Write them atomically, e.g. to staging and publish on success, so a failed run leaves no partial outputs.
  - ADER-BR-004: Iterate over all accounts in key order and finish normally when none remain; release the account source at the end.
  - ADER-BR-006: Map each account's attributes field for field into the extract record, with no recalculation or rounding.
  - ADER-BR-007: Format the reissue date as YYYYMMDD in the extract with an ordinary date formatter. No separate date-conversion service is needed; keep the field 10 characters wide if consumers expect that layout.
  - ADER-BR-008: Agreed behaviour: when the account's current-cycle debit is zero, the extract's current-cycle debit is the constant 2525.00. Put it in a named, documented constant so it can be found and confirmed.
  - _Requirements: ADER-REQ-F-001, ADER-REQ-F-002, ADER-REQ-F-004, ADER-REQ-F-006, ADER-REQ-F-007_
  - _Rules: ADER-BR-001, ADER-BR-002, ADER-BR-004, ADER-BR-006, ADER-BR-007_
  - _After: ADER-C01-T1, ADER-C01-T2, ADER-C01-T3_
- [ ] 5. ADER-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ADER-C01.json: 7 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ADER-REQ-F-001, ADER-REQ-F-002, ADER-REQ-F-003, ADER-REQ-F-004, ADER-REQ-F-005, ADER-REQ-F-006, ADER-REQ-F-007, ADER-REQ-F-008, ADER-REQ-F-009, ADER-REQ-F-010_
  - _Criteria: ADER-C01-AC-01, ADER-C01-AC-02, ADER-C01-AC-03, ADER-C01-AC-04, ADER-C01-AC-05, ADER-C01-AC-06, ADER-C01-AC-07, ADER-C01-AC-08, ADER-C01-AC-09, ADER-C01-AC-10, ADER-C01-AC-11, ADER-C01-AC-12, ADER-C01-AC-13_
  - _Golden cases: ADER-C01-GD-01, ADER-C01-GD-02, ADER-C01-GD-03, ADER-C01-GD-04, ADER-C01-GD-05, ADER-C01-GD-06, ADER-C01-GD-07_
  - _After: ADER-C01-T1, ADER-C01-T2, ADER-C01-T3, ADER-C01-T4_
- [ ] 6. ADER-C01-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ADER-REQ-F-001, ADER-REQ-F-002, ADER-REQ-F-003, ADER-REQ-F-004, ADER-REQ-F-005, ADER-REQ-F-006, ADER-REQ-F-007, ADER-REQ-F-008, ADER-REQ-F-009, ADER-REQ-F-010_
  - _After: ADER-C01-T1, ADER-C01-T2, ADER-C01-T3, ADER-C01-T4_
