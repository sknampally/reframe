# Tasks: Validate a date (OTEI-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 16 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] OTEI-C09-T1 [business-rules] Implement the business rules. Requirements: OTEI-REQ-F-092, OTEI-REQ-F-094, OTEI-REQ-F-095, OTEI-REQ-F-096, OTEI-REQ-F-097, OTEI-REQ-F-098, OTEI-REQ-F-099, OTEI-REQ-F-093. Rules: OTEI-BR-092, OTEI-BR-093, OTEI-BR-094, OTEI-BR-095, OTEI-BR-096, OTEI-BR-097, OTEI-BR-098, OTEI-BR-099.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: OTEI-BR-093.
- [ ] OTEI-C09-T2 [api] Build the services behind the screens. Requirements: OTEI-REQ-F-089, OTEI-REQ-F-091, OTEI-REQ-F-090. Rules: OTEI-BR-089, OTEI-BR-091. After: OTEI-C09-T1.
  - OTEI-BR-089: A stateless date check (a shared library function or small internal service) that takes a 10-character date and a 10-character format, checks it with a standard calendar library, and builds a new result every call. It keeps the legacy message numbers (2507, 2513, 2517, 2518, 2520, 2521) so callers can still accept 2513 as described in the add-transaction checks.
  - OTEI-BR-091: Return the severity as a typed result field (zero meaning valid) next to the message, so callers decide on the code rather than by parsing the text.
- [ ] OTEI-C09-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: OTEI-REQ-F-089, OTEI-REQ-F-090, OTEI-REQ-F-091, OTEI-REQ-F-092, OTEI-REQ-F-093, OTEI-REQ-F-094, OTEI-REQ-F-095, OTEI-REQ-F-096, OTEI-REQ-F-097, OTEI-REQ-F-098, OTEI-REQ-F-099. Criteria: OTEI-C09-AC-01, OTEI-C09-AC-02, OTEI-C09-AC-03, OTEI-C09-AC-04, OTEI-C09-AC-05, OTEI-C09-AC-06, OTEI-C09-AC-07, OTEI-C09-AC-08, OTEI-C09-AC-09, OTEI-C09-AC-10, OTEI-C09-AC-11, OTEI-C09-AC-12, OTEI-C09-AC-13. Golden cases: OTEI-C09-GD-01, OTEI-C09-GD-02, OTEI-C09-GD-03, OTEI-C09-GD-04, OTEI-C09-GD-05, OTEI-C09-GD-06, OTEI-C09-GD-07, OTEI-C09-GD-08, OTEI-C09-GD-09, OTEI-C09-GD-10, OTEI-C09-GD-11. After: OTEI-C09-T1, OTEI-C09-T2.
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C09.json: 11 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
