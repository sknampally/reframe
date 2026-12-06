# Implementation plan: Convert a date between compact and dashed formats (UP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 18 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] 1. UP-C06-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: UP-REQ-F-036, UP-REQ-F-037, UP-REQ-F-038, UP-REQ-F-039_
  - _Rules: UP-BR-039, UP-BR-040, UP-BR-041, UP-BR-042_
- [ ] 2. UP-C06-T2 [api] Build the scheduled job
  - UP-BR-037: Expose the conversion as a pure function returning only the converted date; where a fixed 20-character field must be kept for compatibility, write only its leading 10 or 8 characters.
  - _Requirements: UP-REQ-F-034, UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-035_
  - _Rules: UP-BR-037_
  - _After: UP-C06-T1_
- [ ] 3. UP-C06-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C06.json: 7 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-036, UP-REQ-F-037, UP-REQ-F-038, UP-REQ-F-039_
  - _Criteria: UP-C06-AC-01, UP-C06-AC-02, UP-C06-AC-03, UP-C06-AC-04, UP-C06-AC-05, UP-C06-AC-06, UP-C06-AC-07, UP-C06-AC-08, UP-C06-AC-09_
  - _Golden cases: UP-C06-GD-01, UP-C06-GD-02, UP-C06-GD-03, UP-C06-GD-04, UP-C06-GD-05, UP-C06-GD-06, UP-C06-GD-07_
  - _After: UP-C06-T1, UP-C06-T2_
