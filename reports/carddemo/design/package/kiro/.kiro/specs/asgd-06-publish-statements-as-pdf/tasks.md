# Implementation plan: Publish statements as PDF (ASGD-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 14 of 152, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] 1. ASGD-C06-T1 [api] Build the scheduled job
  - ASGD-BR-035: A scheduled job triggered by completion of the statement creation job; the conversion step runs unconditionally.
  - ASGD-BR-036: A text-to-PDF conversion (any PDF library) reading the text statement output in shared, read-only mode and writing a PDF alongside it, in place of the TXT2PDF routine.
  - _Requirements: ASGD-REQ-F-031, ASGD-REQ-F-032_
  - _Rules: ASGD-BR-035, ASGD-BR-036_
- [ ] 2. ASGD-C06-T2 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: ASGD-REQ-F-031, ASGD-REQ-F-032_
  - _Criteria: ASGD-C06-AC-01, ASGD-C06-AC-02_
  - _After: ASGD-C06-T1_
