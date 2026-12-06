# Tasks: Build a screen map (UP-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 17 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C01-T1 [api] Build the scheduled job. Requirements: UP-REQ-F-001, UP-REQ-F-002, UP-REQ-F-003, UP-REQ-F-004. Rules: UP-BR-001, UP-BR-002, UP-BR-003, UP-BR-004.
  - UP-BR-001: A build step parameterised by screen name (the legacy sample uses the placeholder 'CICSMAP'); in the new application this is part of the front-end build pipeline, run per screen, not a scheduled business job.
  - UP-BR-002: Compiling the screen definition into its rendered form is ordinary UI build tooling; no intermediate artefact needs to be kept.
  - UP-BR-003: Publishing the built screen under its name into the deployable application bundle; temporary build outputs are discarded afterwards.
  - UP-BR-004: Generate the screen's field model (a shared typed view-model or schema) from the same definition the screen is built from, so the UI and back end share one contract.
- [ ] UP-C01-T2 [test-generation] Write a test for every acceptance criterion. Requirements: UP-REQ-F-001, UP-REQ-F-002, UP-REQ-F-003, UP-REQ-F-004. Criteria: UP-C01-AC-01, UP-C01-AC-02, UP-C01-AC-03, UP-C01-AC-04. After: UP-C01-T1.
  - 4 acceptance criteria, each a test named by its ID.
