# Implementation plan: Date validation service (SOAA-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 11 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] 1. SOAA-C04-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SOAA-REQ-F-048, SOAA-REQ-F-049, SOAA-REQ-F-055_
  - _Rules: SOAA-BR-049, SOAA-BR-050, SOAA-BR-056_
- [ ] 2. SOAA-C04-T2 [api] Build the service
  - SOAA-BR-046: A stateless date-validation function or library: given a date string and a format (for example 'YYYY-MM-DD'), it parses the date with the platform's calendar library and builds a new result on every call, keeping nothing between calls.
  - SOAA-BR-048: Return the severity as a structured value next to the message, for example a valid flag or result code where zero means valid, so callers test that value instead of parsing the text.
  - _Requirements: SOAA-REQ-F-045, SOAA-REQ-F-047, SOAA-REQ-F-046, SOAA-REQ-F-050, SOAA-REQ-F-051, SOAA-REQ-F-052, SOAA-REQ-F-053, SOAA-REQ-F-054_
  - _Rules: SOAA-BR-046, SOAA-BR-048_
  - _After: SOAA-C04-T1_
- [ ] 3. SOAA-C04-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C04.json: 9 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SOAA-REQ-F-045, SOAA-REQ-F-046, SOAA-REQ-F-047, SOAA-REQ-F-048, SOAA-REQ-F-049, SOAA-REQ-F-050, SOAA-REQ-F-051, SOAA-REQ-F-052, SOAA-REQ-F-053, SOAA-REQ-F-054, SOAA-REQ-F-055_
  - _Criteria: SOAA-C04-AC-01, SOAA-C04-AC-02, SOAA-C04-AC-03, SOAA-C04-AC-04, SOAA-C04-AC-05, SOAA-C04-AC-06, SOAA-C04-AC-07, SOAA-C04-AC-08, SOAA-C04-AC-09, SOAA-C04-AC-10, SOAA-C04-AC-11, SOAA-C04-AC-12, SOAA-C04-AC-13_
  - _Golden cases: SOAA-C04-GD-01, SOAA-C04-GD-02, SOAA-C04-GD-03, SOAA-C04-GD-04, SOAA-C04-GD-05, SOAA-C04-GD-06, SOAA-C04-GD-07, SOAA-C04-GD-08, SOAA-C04-GD-09_
  - _After: SOAA-C04-T1, SOAA-C04-T2_
