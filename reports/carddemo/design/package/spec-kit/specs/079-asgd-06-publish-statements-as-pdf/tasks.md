# Tasks: Publish statements as PDF (ASGD-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 14 of 152, read-only. Read-only, so first: it touches reporting only; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ASGD-C06-T1 [api] Build the scheduled job. Requirements: ASGD-REQ-F-031, ASGD-REQ-F-032. Rules: ASGD-BR-035, ASGD-BR-036.
  - ASGD-BR-035: A scheduled job triggered by completion of the statement creation job; the conversion step runs unconditionally.
  - ASGD-BR-036: A text-to-PDF conversion (any PDF library) reading the text statement output in shared, read-only mode and writing a PDF alongside it, in place of the TXT2PDF routine.
- [ ] ASGD-C06-T2 [test-generation] Write a test for every acceptance criterion. Requirements: ASGD-REQ-F-031, ASGD-REQ-F-032. Criteria: ASGD-C06-AC-01, ASGD-C06-AC-02. After: ASGD-C06-T1.
  - 2 acceptance criteria, each a test named by its ID.
