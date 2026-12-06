# Tasks: Convert a date between compact and dashed formats (UP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 18 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C06-T1 [business-rules] Implement the business rules. Requirements: UP-REQ-F-036, UP-REQ-F-037, UP-REQ-F-038, UP-REQ-F-039. Rules: UP-BR-039, UP-BR-040, UP-BR-041, UP-BR-042.
  - Keep each business rule exactly as specified.
- [ ] UP-C06-T2 [api] Build the scheduled job. Requirements: UP-REQ-F-034, UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-035. Rules: UP-BR-037. After: UP-C06-T1.
  - UP-BR-037: Expose the conversion as a pure function returning only the converted date; where a fixed 20-character field must be kept for compatibility, write only its leading 10 or 8 characters.
- [ ] UP-C06-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-036, UP-REQ-F-037, UP-REQ-F-038, UP-REQ-F-039. Criteria: UP-C06-AC-01, UP-C06-AC-02, UP-C06-AC-03, UP-C06-AC-04, UP-C06-AC-05, UP-C06-AC-06, UP-C06-AC-07, UP-C06-AC-08, UP-C06-AC-09. Golden cases: UP-C06-GD-01, UP-C06-GD-02, UP-C06-GD-03, UP-C06-GD-04, UP-C06-GD-05, UP-C06-GD-06, UP-C06-GD-07. After: UP-C06-T1, UP-C06-T2.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C06.json: 7 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
