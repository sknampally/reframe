# Tasks: Run the pending authorization GSAM unload job (CAPAM-C21)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of CAPAM-C17 Extract pending authorizations to summary and detail files.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

**Order of replacement:** 65 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C21-T1 [api] Within CAPAM-C17 Extract pending authorizations to summary and detail files: build the scheduled job. Requirements: CAPAM-REQ-F-177, CAPAM-REQ-N-012. Rules: CAPAM-BR-193, CAPAM-BR-194.
  - Build this inside CAPAM-C17 Extract pending authorizations to summary and detail files, not as a step of its own: this capability only moves or prepares data for it.
  - CAPAM-BR-193: The scheduled job runs the extract of #17 with read-only access to the live store, writing summaries to the root recovery file and authorizations to the child recovery file. The file locations are job parameters.
  - CAPAM-BR-194: The job checks at the start that both recovery files exist and fails if they do not. It holds an exclusive lock on them for the whole run and never deletes or rotates them, even when the run fails.
- [ ] CAPAM-C21-T2 [test-generation] Within CAPAM-C17 Extract pending authorizations to summary and detail files: write a test for every acceptance criterion. Requirements: CAPAM-REQ-F-177, CAPAM-REQ-N-012. Criteria: CAPAM-C21-AC-01, CAPAM-C21-AC-02. After: CAPAM-C21-T1.
  - Build this inside CAPAM-C17 Extract pending authorizations to summary and detail files, not as a step of its own: this capability only moves or prepares data for it.
  - 2 acceptance criteria, each a test named by its ID.
- [ ] CAPAM-C21-T3 [compliance] Within CAPAM-C17 Extract pending authorizations to summary and detail files: review the handling of card data. Requirements: CAPAM-REQ-F-177, CAPAM-REQ-N-012. After: CAPAM-C21-T1.
  - Build this inside CAPAM-C17 Extract pending authorizations to summary and detail files, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
