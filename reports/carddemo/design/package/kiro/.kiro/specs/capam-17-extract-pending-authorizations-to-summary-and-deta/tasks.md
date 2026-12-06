# Implementation plan: Extract pending authorizations to summary and detail files (CAPAM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds CAPAM-C21 Run the pending authorization GSAM unload job**, which only move or prepare data for this capability: their business needs are built here.

**Order of replacement:** 144 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.

- [ ] 1. CAPAM-C17-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PADFLPCB, PASFLPCB, PAUTBPCB.
  - _Requirements: CAPAM-REQ-F-145, CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151, CAPAM-REQ-F-152, CAPAM-REQ-N-007_
- [ ] 2. CAPAM-C17-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CAPAM-BR-164, CAPAM-BR-165.
  - _Requirements: CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-152, CAPAM-REQ-N-007_
  - _Rules: CAPAM-BR-158, CAPAM-BR-159, CAPAM-BR-164, CAPAM-BR-165_
  - _After: CAPAM-C17-T1_
- [ ] 3. CAPAM-C17-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151_
  - _Rules: CAPAM-BR-160, CAPAM-BR-161, CAPAM-BR-162, CAPAM-BR-163_
  - _After: CAPAM-C17-T1_
- [ ] 4. CAPAM-C17-T4 [api] Build the scheduled job
  - CAPAM-BR-157: A scheduled extract job that reads all pending authorization summaries in key order and, for each, its authorizations in stored order, streaming them to two output files. A single ordered query or cursor over the store replaces the database walk until end of data.
  - _Requirements: CAPAM-REQ-F-145_
  - _Rules: CAPAM-BR-157_
  - _After: CAPAM-C17-T1, CAPAM-C17-T2, CAPAM-C17-T3_
- [ ] 5. CAPAM-C17-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C17.json: 9 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-145, CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151, CAPAM-REQ-F-152, CAPAM-REQ-N-007_
  - _Criteria: CAPAM-C17-AC-01, CAPAM-C17-AC-02, CAPAM-C17-AC-03, CAPAM-C17-AC-04, CAPAM-C17-AC-05, CAPAM-C17-AC-06, CAPAM-C17-AC-07, CAPAM-C17-AC-08, CAPAM-C17-AC-09, CAPAM-C17-AC-10, CAPAM-C17-AC-11, CAPAM-C17-AC-12_
  - _Golden cases: CAPAM-C17-GD-01, CAPAM-C17-GD-02, CAPAM-C17-GD-03, CAPAM-C17-GD-04, CAPAM-C17-GD-05, CAPAM-C17-GD-06, CAPAM-C17-GD-07, CAPAM-C17-GD-08, CAPAM-C17-GD-09_
  - _After: CAPAM-C17-T1, CAPAM-C17-T2, CAPAM-C17-T3, CAPAM-C17-T4_
- [ ] 6. CAPAM-C17-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-145, CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151, CAPAM-REQ-F-152, CAPAM-REQ-N-007_
  - _After: CAPAM-C17-T1, CAPAM-C17-T2, CAPAM-C17-T3, CAPAM-C17-T4_
