# Why Reframe instead of AWS Transform or Claude's plugin alone

AWS Transform and Anthropic's `code-modernization` plugin for Claude Code are strong discovery engines, and **Reframe drives both of them** rather than replacing their strengths. Running either tool on its own, however, leaves critical gaps between *"an AI read the codebase"* and *"engineering, architecture, security, and business owners are ready to sign off and rebuild."*

Reframe is the **verification, reconciliation, review, and handover control plane** built around them — proven end to end on AWS CardDemo, IBM Bank-of-Z, JPetStore 6, and .NET eShopModernizing.

---

## Side-by-side comparison

| Capability | AWS Transform alone | Claude `code-modernization` plugin alone | **Reframe** |
|---|---|---|---|
| **Stacks supported** | Requirements & rules for **mainframe only** (`COBOL`, `PL/I`, `JCL`, `CICS`, `BMS`) | Any language (Java, .NET, PHP, mainframe, etc.) | **Any stack** via `stack-profile.json`: reconciles **both tools** on mainframe (`--tools both`), drives **Claude** cleanly on Java/.NET/PHP (`--tools claude`) |
| **Pre-upload package & snapshot safety** | Assesses whatever files match its extension table; mismatches can be silently skipped | Operates in a normal workspace without snapshot SHA verification | Locks an immutable **SHA-256 snapshot** (rejects plugin runs if source files change) and runs **pre-upload package checks** (caught `.pli`, JCL inside `.j2` templates, and IMS in `.asm` on Bank-of-Z) |
| **Coverage across boundaries** | Mainframe-only; missed Bank-of-Z's browser front end and API pages | Covers web + mainframe; on CardDemo missed **220 rules** AWS Transform found | Combines both on mainframe (**220 AWS-only + 50 Claude-only rules on CardDemo**; **862 combined rules on Bank-of-Z where only 33 matched verbatim**) |
| **Usage-limit / long-run recovery** | Runs in AWS; held resources stay billed until manually cleaned | Hits 5-hour Claude usage limits cleanly *or* skips phases (on Bank-of-Z, 79/529 agents were refused, leaving 37 P0 rules unjudged and data objects empty) | Background workers + **`reframe resume`**: treats skipped plugin phases as incomplete, passes reset context, resumes *only* refused agents, and tallies full session tokens |
| **Source-line & reachability verification** | Cites program/line metadata; can emit rules for dead code (`TYPRUN=SCAN`, unreachable branches) | Can hallucinate or mis-cite lines; self-rates confidence high even on shaky rules | **Deterministic checker**: verifies every `file:line`, every quoted example string, and program **entry reachability** against the snapshot; failed citations retry once then become `needs_sme` |
| **Confidence & reviewer triage** | Flat lists; no cross-tool conflict resolution | Model-reported confidence (100% of CardDemo audit sample rated "high" by the model) | **Fact-based confidence** (`high` / `medium` / `low` from cross-tool agreement + reachability), 8 rule kinds, unit-level defect deduplication, and ***Review first*** triage |
| **Business / SME review workflow** | Static portal/document exports | Markdown files in a workspace | Self-contained **HTML review workbooks** (*Agree*, *Needs change*, *Question*), deduplicated **SME CSV**, function sign-offs, and **incremental re-runs** redoing only touched units |
| **Design, screens & modern mapping** | High-level mainframe requirements/transformation plans | Free-form plan artifacts | Deterministic readers (BMS 3270 maps, CICS flows, SQL DDL, Spring/MVC/Razor routes), field-by-field mapping tables, **clickable side-by-side prototype**, and risk-ordered waves |
| **Build handover & equivalence tests** | Outputs tied to AWS Transform artifacts | Plugin plans only | Traced specs + **AI-DLC packages** (Kiro, Claude Code, Spec Kit) with `--check` placeholder gates, **per-capability `golden/` equivalence datasets (`compare.py`)**, and Jira / Azure DevOps / Excel exports |
| **Cost control & cleanup** | Manual AWS/Neptune setup and manual cleanup | Interactive prompt sizing only | Pre-run **shard/batch estimates & hard caps** (`--agent-limit`, `--max-batches`), `reframe publish` scrubbing account IDs/ARNs/emails/paths, and ID-tracked **`reframe teardown`** |

---

## Five reasons teams run Reframe instead of using either tool raw

### 1. Two independent tools disagree — and neither one alone is complete
Live runs prove that relying on a single tool leaves blind spots:
- **On AWS CardDemo:** Reframe found **87 identical pairs**, **541 overlapping and 6 conflicting pairs** (linking 547 AWS rules to 160 broader Claude rules), **220 rules only AWS Transform found**, and **50 rules only Claude found** ([pipeline-3.md](pipeline-3.md)).
- **On IBM Bank-of-Z:** AWS Transform produced 679 requirements across 5 domains; Claude produced 299 rules across 9 domains plus 20 screens, 54 entry points, and the **10-page browser front end + API layer** AWS Transform never saw. Out of 862 combined rules, **only 33 matched directly** — Reframe reconciled the remaining 403 decision units against the source code, merged 99, rewrote 6, rejected 11 unsupported rules, surfaced 180 possible defects, and deduplicated 250 open questions down to 211 ([bank-of-z.md](bank-of-z.md)).

### 2. Every claim is verified against real source code — never taken on trust
In the CardDemo accuracy audit (judged independently and settled by a human), **100% (`26/26`) of rules reconciled against the source with both tools in front of the agent were accurate**, whereas **all 5 errors in the 56-rule audit sample** came from rules kept from a single tool or auto-agreed without checking dead-code paths (`TYPRUN=SCAN` batch cards and unreachable menu branches) ([pipeline-3.md §8.1](pipeline-3.md#81-the-accuracy-audit-p3-11)).

Reframe refuses to take a model's word for it:
- **Citation checks:** Every `file:line` range and every quoted message/code in worked examples must exist in the read-only snapshot.
- **Reachability checks:** High-confidence rules require a verified execution entry path (transaction, menu item, `CALL`/`XCTL`, or active job step).
- **The code in full, in the report:** every program and citation opens the file's own page, with the rules marked on their lines, the lines no rule explains, and what the program connects to, read from the source with no model and merged with AWS Transform's own dependency analysis, each link marked by who found it ([the code behind the review](code-pages.md)).
- **Confidence you can act on:** Rather than trusting model self-confidence, Reframe computes `high` / `medium` / `low` from cross-tool convergence and verified reachability so SMEs inspect risky/dead-code items first.

### 3. Discovery connects directly into reviewable decisions and incremental rounds
Raw AI output dumps hundreds of pages on business analysts. Reframe turns those outputs into an actionable **SME review loop**:
- Reviewers open static HTML pages (no server required) and mark *Agree*, *Needs change*, or *Question*.
- Unresolved questions, defects, and decision-table gaps collapse into **one deduplicated SME spreadsheet** (`CSV`).
- When reviewers upload marks, answered SME rows, or extra architecture documents (`PDF`, `Word`, `Markdown`), **hashing tracks exact unit dependencies** so `reframe reconcile` and `reframe design` redo **only** what human feedback touched.

### 4. You get a real modern design and equivalence proof — not a blind rewrite
Reframe prevents both "3270 screen lift-and-shift" and hallucinated target architectures:
- **Exact syntax readers first:** BMS maps, CICS `XCTL`/`LINK`/CSD, copybooks, SQL DDL, and web MVC/Spring/Razor routes are parsed deterministically wherever syntax settles them.
- **Complete traceability & mapping:** Every legacy screen, field, and key is explicitly mapped (*kept*, *merged*, *split*, *dropped*, or *new*) beside a clickable prototype, replaced in **risk-ordered waves** (read-only first → updates → money, security & audit).
- **Golden equivalence tests (`golden/`):** Every capability ships concrete test cases and `compare.py`, refusing to count unchecked cases as passes (`exit 2`) until the rebuilt system proves parity.
- **Handover-ready:** Outputs Jira, Azure DevOps, Excel, and structured AI-DLC packages (Kiro, Claude Code, Spec Kit) with `--check` gates before build teams start coding.

### 5. Operational and security safety on real enterprise engagements
- **Zero new vendor trust or data egress:** Reframe has **no hosted SaaS, no external APIs, and no telemetry**. It runs locally as a `~19.7k`-line MIT Python CLI with **only 3 runtime dependencies (`mcp`, `PyYAML`, `rich`)**, calling only your existing trusted enterprise tools (`aws`, `claude` via subscription/API/Amazon Bedrock, `terraform`, `gh`) with your own credentials (storing no keys).
- **Non-mainframe clarity up front:** `stack-profile.json` detects Java, .NET, PHP, or mixed repos before provisioning any AWS resources and stops AWS Transform from running where it cannot write requirements ([any-legacy.md](any-legacy.md)).
- **Resilient background execution:** Long runs survive 5-hour Claude usage limits via `reframe resume` and never silently drop skipped verification phases.
- **Clean AWS lifecycle & sanitized sharing:** Every Terraform-provisioned resource is tracked by ID for explicit consent-gated **`reframe teardown`**, and **`reframe publish`** strips AWS account IDs, ARNs, bucket names, email addresses, and local filesystem paths before sharing.

---

## Security audit FAQ: "Why add Reframe if AWS and Claude are already trusted?"

Enterprise teams rightly audit any tool that touches client code. Reframe keeps that audit surface small by design:

1. **You are auditing a small local orchestrator, not an AI platform:** Reframe is `102` Python source files (~`19.7k` lines), strictly type-checked (`mypy`), linted (`ruff`), and covered (`>=80%`) with deterministic offline tests. An AppSec engineer can review the entire network and credential surface in about an hour.
2. **All code analysis still executes solely inside AWS and Claude/Bedrock:** Reframe never sends source code to any external server or third-party endpoint. The only HTTP client call inside `src/reframe/` is the private VPC graph-loader Lambda calling your own Amazon Neptune cluster via AWS SigV4. Everything else invokes your existing `aws`, `claude` (supporting `--auth bedrock` to keep 100% of inference inside your AWS account), and `terraform` binaries.
3. **Read-only workspaces + explicit secret scrubbing:** Claude runs in a SHA-256-verified, read-only workspace (plugin usage counts disabled; results rejected if any source file is modified), and `reframe publish` blocks sharing if any account ID, ARN, email, API key, or local path remains.
4. **Without Reframe, teams still write custom glue — just un-audited:** Running AWS Transform and Claude separately still forces teams to write ad-hoc scripts to reconcile conflicts, verify cited lines, export SME spreadsheets, map screens, and track Terraform cleanup. Auditing Reframe once replaces brittle engagement-by-engagement scripts.

---

## When to use which tool directly instead
- Use **AWS Transform alone** if you strictly want AWS's automated mainframe code-refactor pipeline and are already comfortable managing its portal outputs without cross-verification, SME HTML workbooks, or AI-DLC handover packages.
- Use **Claude's `code-modernization` plugin alone** for quick ad-hoc exploration on a single developer's laptop where audited citations, multi-reviewer sign-offs, target screen prototypes, and equivalence datasets are not needed.
- Use **Reframe** when accuracy must be **defensible to architects, security, compliance, and business SMEs** before a team commits budget and months of engineering to rebuilding.
