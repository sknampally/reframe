# Implementation plan: Load the initial user security files (USPM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 147 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk.

- [ ] 1. USPM-C12-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: USPM-BR-109, USPM-BR-110.
  - _Requirements: USPM-REQ-N-007, USPM-REQ-F-091, USPM-REQ-F-092, USPM-REQ-F-093, USPM-REQ-F-094_
  - _Rules: USPM-BR-103, USPM-BR-106, USPM-BR-107, USPM-BR-108, USPM-BR-109, USPM-BR-110_
- [ ] 2. USPM-C12-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-089_
  - _Rules: USPM-BR-104_
- [ ] 3. USPM-C12-T3 [api] Build the scheduled job
  - USPM-BR-102: Keep the ten seed users as versioned seed data (a migration or seed script) for the user store, not as a fixed-length staging file.
  - USPM-BR-105: Model the user store as a table keyed by the 8-character User ID. The seed job truncates or recreates it before loading, run on demand per environment.
  - USPM-BR-108: Make the seed job idempotent and transactional: remove anything left by an earlier run, then load in one transaction that commits on success and rolls back on failure.
  - _Requirements: USPM-REQ-F-088, USPM-REQ-F-090_
  - _Rules: USPM-BR-102, USPM-BR-105_
  - _After: USPM-C12-T1, USPM-C12-T2_
- [ ] 4. USPM-C12-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C12.json: 8 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-088, USPM-REQ-N-007, USPM-REQ-F-089, USPM-REQ-F-090, USPM-REQ-F-091, USPM-REQ-F-092, USPM-REQ-F-093, USPM-REQ-F-094_
  - _Criteria: USPM-C12-AC-01, USPM-C12-AC-02, USPM-C12-AC-03, USPM-C12-AC-04, USPM-C12-AC-05, USPM-C12-AC-06, USPM-C12-AC-07, USPM-C12-AC-08, USPM-C12-AC-09, USPM-C12-AC-10, USPM-C12-AC-11_
  - _Golden cases: USPM-C12-GD-01, USPM-C12-GD-02, USPM-C12-GD-03, USPM-C12-GD-04, USPM-C12-GD-05, USPM-C12-GD-06, USPM-C12-GD-07, USPM-C12-GD-08_
  - _After: USPM-C12-T1, USPM-C12-T2, USPM-C12-T3_
- [ ] 5. USPM-C12-T5 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-088, USPM-REQ-N-007, USPM-REQ-F-089, USPM-REQ-F-090, USPM-REQ-F-091, USPM-REQ-F-092, USPM-REQ-F-093, USPM-REQ-F-094_
  - _After: USPM-C12-T1, USPM-C12-T2, USPM-C12-T3_
