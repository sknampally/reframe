# Start here

This package was written by Reframe from aws-carddemo's legacy source (COBOL, mainframe), its reconciled requirements and rules, and the reviewers' sign-offs. It holds what
those settle. What only your team can give is marked `[FILL IN: ...]`. These steps make it ready for forward engineering.

**kiro**

- Specifications: `.kiro/specs/<capability>/` (requirements.md, design.md, tasks.md).
- Stack and house conventions: `.kiro/steering/tech.md` and `house-conventions.md`.

**claude-code**

- Specifications: `specs/`; tasks: `tasks.md`; the UI to build to: `ui-reference/index.html`.
- Stack and house conventions: `CLAUDE.md`. Skills: `.claude/skills/`.

**spec-kit**

- Specifications: `specs/<nnn-capability>/` (spec.md, plan.md, tasks.md).
- Stack, technical context and house conventions: `.specify/memory/constitution.md`. Roles: `.claude/agents/`; skills: `.claude/skills/`.

- Every form: `data-contracts.md` (the copybooks, tables or entities as typed records), `traceability.md` (every ID back to the legacy source) and `golden/`
  (each capability's golden dataset, the cases the new system must answer as the legacy one does, and `compare.py`).

## 1. Copy the package

`reframe design --package <empty folder> --form kiro|claude-code|spec-kit|all` (today: `python -m reframe.design.package --out <empty folder>`).
Work in the copy. Reframe will not copy over files you have filled in: when the design changes, copy the new version into a new folder and
carry your filled-in files across; `CHANGES.md` says what changed, by ID.

## 2. Give the target stack

The stack is given: Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL. Give or change it with
`reframe design --stack "<front end>; <back end>; <data>"` (today: `python -m reframe.design.specs --stack ...`, then write the package again).
Reframe adds the stack's code and column types to the data contracts, with no model step. It never chooses a stack for you.

## 3. Fill in the placeholders

- **Target architecture:** versions, build, testing, hosting, security, integration and non-functional needs. Put them in `target-architecture.md`
  in the design context folder and write the package again with `--context <folder>`, or fill them where they are.
- **House conventions:** coding standards, naming, error handling and logging, style reference, review rules, definition of done.
- **Skills** (`.claude/skills/`): the build and test commands, frameworks and libraries each skill uses.
- **Roles** (`.claude/agents/`): the *On this stack* section of each role.

`personas.md` and `decisions.md` in the context folder are added to the product description the same way.

## 4. Settle what is still open

- **Draft capabilities:** 152 of 152 are draft because their function is not signed off. Sign off
  each function on the reconciliation page, read the review download with `reframe reconcile --context <folder>`, and write the design again.
  - Account Data Extraction and Reporting: 4 draft
  - Account Profile and Payment Administration: 28 draft
  - Account Statement Generation and Delivery: 6 draft
  - Card Authorization and Pending Authorization Management: 21 draft
  - Credit Card Record Management: 13 draft
  - Daily Transaction Processing and Interest Posting: 9 draft
  - Daily Transaction Reporting and Backup: 4 draft
  - Master Data Loading and Branch Migration: 12 draft
  - Online Transaction Entry and Inquiry: 9 draft
  - System Operations and Application Administration: 7 draft
  - Transaction Type Reference Data Maintenance: 17 draft
  - Unassigned-Programs: 10 draft
  - User Security Profile Management: 12 draft
- **SME questions:** 473 open. Answer them in `reconcile/questions.csv` and run `reframe reconcile --context <folder>`.
- **Decision table gaps:** 71 combinations no rule covers, listed in each design. Decide each with the owner.
- **Historical artifacts:** rules to keep or drop with the owner before anyone builds them: ADER-BR-009, CAPAM-BR-039, CAPAM-BR-057, CAPAM-BR-067, CAPAM-BR-164, CAPAM-BR-165, CCRM-BR-040, CCRM-BR-116, DTPIP-BR-032, DTPIP-BR-041, MDLBM-BR-060, OTEI-BR-093, SOAA-BR-008, SOAA-BR-018, TTRDM-BR-095, UP-BR-022, USPM-BR-109, USPM-BR-110.

## 5. Check what is left

`python -m reframe.design.package --check <your copy>` lists every `[FILL IN: ...]` still there and the draft capabilities. It is ready when no
placeholder is left and the capabilities you are building are final.

## 6. Prove it: build Sign in

In a scratch repository, with the Claude Code form and the stack filled in, ask Claude Code to build the slice behind the screen most journeys
start on (COSGN0A):
  - USPM-C01 Sign on and route by user type (16 acceptance criteria; draft: confirm it with the owner first, or sign off its function)

Use the `build-capability` and `write-acceptance-tests` skills. Record whether it builds and which acceptance criteria pass, by ID, then run
the slice's golden datasets through `golden/compare.py` (`golden/README.md` says how). A failure here is a gap in the package or the
placeholders: fix it before the full build.

## 7. Build

Final capabilities first; each task names its role and the requirement, rule and criterion IDs it implements. Keep every ID in code and tests.
A capability is done when its acceptance criteria pass and its golden dataset shows no business difference. Until legacy outputs are
captured, the golden datasets' expected outputs come from the rules: they assert equivalence, they do not prove it.
