# Tasks: Run the pending authorization database unload job (CAPAM-C20)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of CAPAM-C19 Unload pending authorization summaries and details to extract files.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

**Order of replacement:** 64 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C20-T1 [business-rules] Within CAPAM-C19 Unload pending authorization summaries and details to extract files: implement error handling and messages. Requirements: CAPAM-REQ-F-176, CAPAM-REQ-N-011. Rules: CAPAM-BR-192.
  - Build this inside CAPAM-C19 Unload pending authorization summaries and details to extract files, not as a step of its own: this capability only moves or prepares data for it.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CAPAM-C20-T2 [api] Within CAPAM-C19 Unload pending authorization summaries and details to extract files: build the scheduled job. Requirements: CAPAM-REQ-F-174, CAPAM-REQ-F-175. Rules: CAPAM-BR-190, CAPAM-BR-191. After: CAPAM-C20-T1.
  - Build this inside CAPAM-C19 Unload pending authorization summaries and details to extract files, not as a step of its own: this capability only moves or prepares data for it.
  - CAPAM-BR-190: The scheduled unload job replaces the previous root and child extracts. It should write to new names and swap them in on success rather than deleting first, and it must not fail when no previous extracts exist.
  - CAPAM-BR-191: The job runs the unload of #19 with read-only access to the live store while online work continues. It writes summaries (100-byte records) and authorizations with their account number (206-byte records) to the two new extracts.
- [ ] CAPAM-C20-T3 [test-generation] Within CAPAM-C19 Unload pending authorization summaries and details to extract files: write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-174, CAPAM-REQ-F-175, CAPAM-REQ-F-176, CAPAM-REQ-N-011. Criteria: CAPAM-C20-AC-01, CAPAM-C20-AC-02, CAPAM-C20-AC-03, CAPAM-C20-AC-04. Golden cases: CAPAM-C20-GD-01, CAPAM-C20-GD-02. After: CAPAM-C20-T1, CAPAM-C20-T2.
  - Build this inside CAPAM-C19 Unload pending authorization summaries and details to extract files, not as a step of its own: this capability only moves or prepares data for it.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C20.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CAPAM-C20-T4 [compliance] Within CAPAM-C19 Unload pending authorization summaries and details to extract files: review the handling of card data. Requirements: CAPAM-REQ-F-174, CAPAM-REQ-F-175, CAPAM-REQ-F-176, CAPAM-REQ-N-011. After: CAPAM-C20-T1, CAPAM-C20-T2.
  - Build this inside CAPAM-C19 Unload pending authorization summaries and details to extract files, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
