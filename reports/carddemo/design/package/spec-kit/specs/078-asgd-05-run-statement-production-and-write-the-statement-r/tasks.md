# Tasks: Run statement production and write the statement reports (ASGD-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 13 of 152, read-only. Read-only, so first: it touches reporting only; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ASGD-C05-T1 [api] Build the scheduled job. Requirements: ASGD-REQ-F-029, ASGD-REQ-F-030. Rules: ASGD-BR-033, ASGD-BR-034.
  - ASGD-BR-033: A scheduled job step that starts statement generation only after the preparation steps report success, reading transactions by card, card cross-references, accounts and customers.
  - ASGD-BR-034: Write the text and HTML statement outputs to new files or objects per run, published atomically on success and removed on failure; the 80- and 100-byte record lengths need not be kept.
- [ ] ASGD-C05-T2 [test-generation] Write a test for every acceptance criterion. Requirements: ASGD-REQ-F-029, ASGD-REQ-F-030. Criteria: ASGD-C05-AC-01, ASGD-C05-AC-02, ASGD-C05-AC-03, ASGD-C05-AC-04. After: ASGD-C05-T1.
  - 4 acceptance criteria, each a test named by its ID.
