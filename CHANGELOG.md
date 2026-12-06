# Changelog

What changed in each release. Releases are tagged on `main`; the stories behind each are in [docs/plan.md](docs/plan.md).

## Unreleased

- The macOS tests run in their own workflow (`CI (macOS)`), after each merge into `develop` or `main`, so pull requests no longer list them as skipped. Branch protection never required them.

## 1.2.0 (6 December 2026)

Proven end to end on CardDemo: run 974f62 went from `reframe run` through both assessments, the reconciliation and the design to a published copy with no code change; it stopped only once, for an expired sign-in, and `reframe resume` carried on. AWS Transform's chat is now answered by the job's structure rather than by its wordings, Claude's usage limit is waited out by itself, and every source file has a page with the rules marked on it. The example site is republished from that run.

**The run, unattended**
- AWS Transform's chat is answered by the job's phase and the effect of each reply, with a checked Claude step for any wording it has not seen; a replay of recorded conversations and a reworded check keep it that way (P1-29, P1-35).
- Claude's usage limit is waited out by the assessment, the reconciliation and the design, every 30 minutes for up to 6 hours, by the clock (P2-19).
- Claude's and AWS's sign-ins are checked before anything is created (P2-17, P2-18); a new graph checks the region's VPC room first (P1-27).
- `reframe run --reuse <run>` reuses another run's AWS resources, and teardown deletes only what a run recorded making, in the right order (P1-31, P1-32).
- A source can be read from S3 (P1-34).

**The reviews and the source**
- Every source file has a page: the rules marked on the lines they cite, what it connects to, and AWS Transform's own analysis beside Reframe's (RV-01 to RV-03). `reframe publish --with-source` includes them.
- The plugin's brief, with `--brief` and `--stack` (P2-16).

**The design**
- Each requirement is stated as the business need it serves, with the legacy wording as built today, and every requirement has an acceptance criterion or the reason it has none (P4-15, P4-16, P4-18).
- A mainframe's web front end and its Db2 tables are in the design (MP-09, MP-10).

**Opening what a run made**
- `reframe design --view` opens the design with no round, and `reframe publish --open` writes and opens the copy with every part linked; both are on the menu.

**Every change**

- The menu opens what a run made without starting anything: *Open the design* (`reframe design --view`) opens the latest design page with no Claude step, and *Publish and open the full report* (`reframe publish --open`) writes the cleaned copy to `~/reframe-reports/<project>` (or `--to`) and opens its index, where the bar on every page links the reviews, the design and the prototype. Before, the menu's design entry started a new paid round. Once a design is done, the home screen suggests both (release review, 6 December 2026).
- A Claude-only run from an S3 source reads it with the AWS profile given (or the one saved by `reframe setup`), whatever signs Claude in; before, it was refused with "give --profile" even when one was given, and the guided run now asks for the AWS sign-in when its source is in S3.
- A design round waiting for Claude's usage limit to reset shows as running, with the time of its next try, not as failed.

- The docs on giving Reframe context after each stage now match what it reads: a `--context` folder is kept for later rounds; answer a copy of the SME list, never `reconcile/questions.csv`; on AWS's and Claude's reviews only marks on rules act; only sign-offs on the reconciled review make a function final for the design; the design reads only the reconciled review's sign-offs; `reframe review --context <folder>` shows what will be read and ignored; `tokens.json`'s real keys; and `reframe design` runs without a stack.
- A reworded check for AWS Transform's chat (`python -m tests.transform.reword`): Claude rewords every message Reframe acts on, as AWS's assistant might word it on another run, and the replay reads the new words with the fallback for real; each round is kept as an offline test. Four rounds found 9 gaps, all fixed by structure: Claude now reads any message a known wording cannot answer; the first message naming "Assess and reimagine" gets the setup reply whatever its wording or closing; a yes is judged without the "or no to cancel" beside it; a risk word right after a negation is no risk; a choice offered in a sentence, bold labels included, counts as AWS's options; an unsure notice is noted; and a status question is sent only to a message that asks something. The fourth round changed no decision (P1-35).
- AWS Transform's chat is answered by the job's structure (P1-35, steps 2 to 6): the selection says what "unassigned programs" means, so AWS no longer asks; the review form is submitted two quiet polls after the selection instead of five; the job's phase (setup, selection, requirements), read from its plan, limits the replies Reframe may send, so a "continue to Build?" is never answered yes by the run; an AWS option is sent only when Claude says it keeps everything; one stall rule asks AWS for its status once and then you, in place of the 30-minute notice timer; and a message Claude could not read because of its usage limit is asked about again every 5 minutes instead of waiting for you for good.
- A replay of recorded AWS Transform conversations (`python -m tests.transform.replay`) drives today's code through each run's chat, message by message, beside what the run did then, and fails the tests if any recorded message would need a person. Three CardDemo runs of 5 December 2026 are its first fixtures: 5 stops then, none now where Claude's reading was recorded (P1-35, step 1).
- The fallback for AWS Transform's chat judges the reply it would send, not every word of AWS's message: an option is checked with the message around AWS's list, but not with the other items of that list, so "Proceed" is sent though a sibling item offers to "Exclude unassigned programs", while an option that narrows or reselects, or follows a drop, still waits. The risk words now also cover "leave out", "omit", "restart" and choosing a different or new selection. The fallback can read a message as a notice that asks nothing: nothing is sent and you are not asked, unless AWS still says it waits 30 minutes later with nothing new said; `reframe status` shows it as "Last AWS message Reframe read as a notice" (P1-29).
- Claude's requirements are written to `outputs/claude/requirements.json` only once every domain is done; the domains done so far are kept in `claude-requirements-progress.json`, which only the step reads when it resumes. Before, a run whose AWS side finished while Claude waited for its usage limit built its code pages from half-written requirements, failed (`KeyError: 'id'`), and left the AWS review without its Source code pages. A half result kept by an earlier version is not read as a result, and is carried on from when the step resumes.
- AWS Transform's notices that end "Let me know if you need anything else", "Let me know if you have any questions" or "You'll receive updates" are no longer shown as a question waiting for you, and no longer draw a chat round; a message with a question mark anywhere is still read as a question (P1-29).
- The fallback for AWS Transform's questions sends an option AWS listed even when AWS ended the item with a question mark or ", or" ("2. Resume execution of the next phase?"); before, the option it chose was held back as "not one AWS listed" and the run waited for a person (P1-29).
- A citation written as several ranges (`a.cbl:136-138,140-143`) is shown once when another range already covers it, instead of as a second, unlinked line.
- The README, CLI reference, how it works and why Reframe describe the code pages, the S3 source and the fallback's suggestions, with new screenshots of the reconciled review and a program's page.
- A run can read its source from S3: `--source s3://<bucket>/<key>.zip` for a ZIP object, or `s3://<bucket>/<prefix>/` for a folder of files, with the run's AWS sign-in; Reframe never writes to that bucket. The guided run offers it (P1-34).
- The reviews and code pages no longer link to GitHub or GitLab; citations open the run's own code pages, or stay plain text (P1-34).
- Claude's suggested reply to an AWS question stays on offer in `reframe answer` on every poll; it was shown on the first poll and dropped on the next (P1-29).
- The 10-hour limit on an AWS Transform job counts only AWS's working time: time while a question waits for you, and hours when no worker is running, no longer count, so a run that waited overnight can be resumed (P1-33).
- The fallback for AWS Transform's questions can answer "all of them" when AWS asks which of several readings or parts to include (the reply is built from AWS's own list, so it never narrows), and a reply it was not sure of is offered in `reframe answer` as option 1 for one-step acceptance. The "unassigned programs" question is recognised in AWS's newer wording too (P1-29, P1-28).
- Code page fixes from the release review: a damaged AWS results file no longer stops the reviews being written; pages and reviews link only to files that have a page; two programs of one name no longer share links; source text can no longer break a page or replace its title; a published copy's code pages use only the reviews it has and keep the source's own words; an OPEN over several lines opens every file; and the links are indexed once, for large codebases (RV-01 to RV-03).
- Fixes to the web front end's calls and the Db2 tables from the release review: an API method defined twice, or a call nothing defines, is listed as open rather than guessed; concise arrow methods and function declarations are read; a method chosen at run time stays open. A Db2 foreign key that names itself is no longer read as a column, each SQL block is read on its own, and a control card is read as SQL, not JCL (MP-09, MP-10).
- Every requirement in a design now ends with an acceptance criterion or the recorded reason it has none. Only requirements purely about the old screen's unsupported keys or cursor are exempt; paging, exit keys and re-entry get criteria written against the modern screen. On the 2 December CardDemo design this clears all 99 "no acceptance criterion" problems (P4-18).
- Teardown keeps a run's Terraform state bucket while project resources are left (it holds their state), and plans a destroy that left resources again on the next teardown (P1-32).
- `reframe teardown` says plainly when the AWS sign-in has expired, with the `aws sso login` command to run, instead of stopping with a Python traceback.
- The fallback for AWS Transform's unrecognised questions is stricter: it reads the whole question for anything that would cancel, stop or leave source out (then only "continue and tell me the status" is sent), accepts only an option that is a whole item of AWS's list, and no longer asks AWS to cancel and restart, which stays with the run's own once-only recovery (P1-29).
- `--reuse` fixes from the release review: a run being torn down is not reused; a reusing run that stopped before making anything no longer blocks the other run's teardown; and a reusing run's teardown waits for its graph loader's network interfaces in the other run's network, so the other run's network can then be deleted (P1-31).
- Teardown no longer leaves a run's resources behind when its first Terraform apply stopped part way: what a plan will create is recorded before it is applied, and a destroy whose state holds resources the run has no record of destroys the recorded ones and names the rest instead of refusing everything. A run recorded before `--reuse` renamed two Terraform modules is torn down as before (P1-32).
- AWS Transform's own analysis is on each source file's page: its dependency graph beside Reframe's readers, each link marked as found by both, AWS Transform only or Reframe only (with its line numbers, which count from 0, made to count from 1); its lines of code and complexity; how much of a program its rules cover, with the lines they do not; and the business functions and data paths its catalog gives. The index lists what the code names that the snapshot lacks. Read from the run's own files, with no model and no AWS call (RV-03).
- Each source file's page shows what it connects to, read from the source with no model: the transactions, jobs and web pages that start a program, the programs it transfers to or calls and those that come to it, its screens, its CICS files and batch DDs with their datasets, its Db2 tables and copybooks, each citing its line, with a graph one step out each way. A job, copybook, mapset, table or CSD shows who uses it (RV-02).
- Every source file of the snapshot has a page in the report, in full: an outline, each copybook linked, the rules that cite it marked on their lines and listed beside the code with a link back to the review, and for a COBOL program how much of its PROCEDURE DIVISION the rules explain, with the rest tinted on request. Every program and citation in the reviews opens it at its lines. `reframe publish --with-source` includes them (RV-01).
- `reframe design --plan` works on a run with no design yet: it says a round runs every stage in full, where before it refused and asked for the screen inventory and flow, which only a round makes. A stage whose input a stopped round has not made yet is planned the same way.
- The reviews show where each requirement and rule comes from without opening anything: a requirement names its programs and the source lines behind it, a rule its program and cited lines, and the reconciliation shows each rule's quoted code on the rule itself. When the run read a Git URL on GitHub or GitLab, programs and citations link to the file at the run's commit, with the lines marked (#568).
- `reframe run --reuse <run>` reuses another run's AWS Transform workspace and connector, source bucket, Neptune graph and network, and makes only its own AWS Transform job, with its source under a key of its own in the shared bucket; its teardown deletes only its job and its own objects, and the other run is not torn down while it is in use (P1-31, #561, #563). Tested live on CardDemo on 2 December 2026: AWS Transform took a second job on the shared connector and kept its results apart, and the reusing run's teardown removed only its own resources, in 2 minutes.
- A Terraform plan that changes only outputs is applied, so a run whose project makes no resources (a `--reuse` run) still gets its outputs, such as the bucket, instead of stopping with `KeyError: 'bucket'` (P1-31, #564).
- The guide, how it works and the README say what changed: `--reuse` with its teardown order, AWS Transform's plan steps and `--aws-plan`, run IDs, the checked fallback's "did not answer", a resumed run whose AWS job finished meanwhile, and Claude's usage limit waited out by itself.
- The wait for Claude's usage limit to reset follows the clock, not the time the computer is awake: a laptop that slept through the time of the next try now tries again within a minute of waking. On a CardDemo reconciliation one wait of 30 minutes had taken 2 hours 21 minutes with the lid closed (P2-19).
- A run that reaches Claude's usage limit waits for it to reset and continues by itself, instead of stopping for `reframe resume`: the Claude assessment, the reconciliation and the design try again every 30 minutes for up to 6 hours, and `reframe status` shows when (P2-19, #559).
- CI runs the macOS tests after each merge into `develop` or `main`, not on every pull request: GitHub often had no macOS runner for a pull request, which left it cancelled or queued. Linux still runs every version on every pull request.
- In autonomous mode, an AWS Transform question Reframe has not seen goes to a checked Claude step that picks one reply from a small allowed set; Reframe checks it, records it and shows it in `reframe status`, and anything that would cancel or drop part of the source still waits for you (P1-29, #553).
- `reframe run --aws-plan` names AWS Transform's plan; `assess-and-reimagine` is the default and recorded in the run, and `assess` is refused with why until a spike records what AWS offers for an assessment alone (P1-30, #554).
- A run that would make a new graph checks first that the region has room for one more VPC, and stops before anything is made if not; an AWS limit that refuses part of Terraform's apply is said plainly, with what to do (P1-27, #549).
- Autonomous mode answers AWS's question of what "unassigned programs" means: both readings, so the whole source is assessed. A read of the job's chat that AWS Transform's server refuses at its start as "not configured" is tried again for a minute, and the stop, if it comes, names the connection rather than the sign-in. AWS's refusal of the same selection as already in progress is recognised when worded as a question too (P1-28, #551).
- `reframe run --source` and `reframe resume` check the AWS profile's sign-in before they start anything and, in a terminal, offer `aws sso login`, as the guided run does (P2-18, #547).
- Claude's sign-in is checked before `reframe run --source`, `reframe resume` or `reframe claude` creates anything, and a login that runs out within 3 hours does not pass: in a terminal Reframe offers `claude auth login`, otherwise it stops and says what to run (P2-17, #545).
- Fixes from the review of 30 November: a web page's calls keep their method, follow scripts from the site's root and side-effect imports, and tell a page's own script from a shared one; a commented-out `CREATE TABLE` is not a table, and a column is not a table; the design plan names the web pages; a folded capability's tasks are built inside the one it serves; `--stack` is kept on a run without Claude (P4-17, #543).
- The specifications state each requirement as the business need it serves, with the legacy wording after it as built today, and a capability that only moves data for another is built as part of it. Reframe checks every citation (P4-15, #535).
- A worked example whose rule is behind several requirements sits only under the ones its case tests: the specification step says which, and Reframe checks it (P4-16, #536).
- A mainframe's web front end is in the design: its pages are read beside the BMS maps, each page's calls are followed through the API client and z/OS Connect (and IMS's own definitions) to the programs they reach, citing every line, and the journeys and modern screens cover the pages (MP-09, #511).
- Db2 tables are data contracts on a mainframe: read from SQL DDL and from JCL (members, procedures, control cards and `.j2` templates) with their SQL types and keys, a unique index taken as the key where there is no primary key, matched to the host-variable copybooks that declare them, with any difference named (MP-10, #512).
- `--brief` on `reframe run` and `reframe claude` runs the plugin's `modernize-brief` after rule extraction, for the run's `--stack` or the plugin's recommendation (recorded as a decision); the brief is kept as written, shown in and linked from Claude's review, and published. It builds nothing (P2-16, #529).
- CI runs the offline tests on macOS with Python 3.12 only, and on Linux with 3.10 to 3.13: GitHub often gave the four macOS jobs no runner and cancelled them.
- A published copy has AWS Transform's own catalog and coverage report (`aws/transform/`), linked from its review and the index, and a bar on every page that says where it is and links to every other part. The CardDemo example has the bar now; AWS's own pages join it when it is next published, since the run it came from is gone.
- The repository moved from the CodeStrata organization to `sknampally/reframe`, and the example site to <https://sknampally.github.io/reframe/>. Old GitHub links and git remotes redirect; the old site address does not.
- A worker whose process the user may not signal (another user's, or one outside a sandbox) is seen as running, so `reframe status` and the one-round-at-a-time checks no longer miss it (#516).
- A house design system works in the prototype: component names are read without Markdown, the modern-screens step records which of Reframe's own components each one is, and the prototype and the modern-screens page draw them by that kind, so buttons, links, tables and the navigation work. The prototype's home is the screen signing in opens (P4-14, #519).
- The home screen: a number typed at "Press Enter for the menu" after a command runs that entry, instead of only showing the menu again, and "Which run?" has 0 to go back to the menu.

## 1.1.0 (29 November 2026)

Any legacy codebase Claude's code-modernization plugin reads, not only mainframes: Java, .NET and PHP join mainframe COBOL, CICS and JCL. Outside the mainframe a run is Claude only, since AWS Transform writes requirements and business rules only for mainframe code.

**The stack profile**
- `stack-profile.json` names a codebase's languages, family, screens, routes, jobs and data, with the files that show them; vendored libraries and build wrappers are left out. `--legacy` overrides it; `reframe status` and the reports show it.
- AWS Transform is offered only for a mainframe codebase, and refused before anything is made otherwise.

**The reconciliation and the design, in the stack's words**
- The prompts, source files and evidence checks follow the profile: programs are a web application's files, not COBOL members.
- The general reader: each view's fields and actions by a checked Claude step; the routes and links between screens by pattern with no model (Spring and JAX-RS annotations, Stripes, MVC conventions, Razor helpers, the Web Forms route table, redirects, forms), and a checked step for the rest. Included parts (JSP includes, Razor partials and layouts, master pages, user controls, PHP includes) are folded into the pages that include them.
- A codebase without screens (batch jobs, services, libraries) gets its specifications, golden datasets, package and backlog, with the screens left out and the page saying why.
- Data contracts from SQL DDL with no model, and from entity classes by a checked step, with their keys; a file that holds SQL (a mapper, a query file) names the tables it uses. The target stack's types apply, SQL integers by their width.
- "Runs as": online, a scheduled job, a service or a library, from the screens, routes and job definitions.
- The order of replacement (P4-12): read-only capabilities first, then updates, then money, security and audit, shared data and screens kept together, with the reason for each, on the design page and in the package.

**The AI-DLC package**
- The Claude Code form has the role files the tasks name, in `.claude/agents/`.
- The proof slice is named by the journey it starts; a value with a space at either end is quoted in the criteria; a message with a value in it (`'<quantity> in stock.'`) matches any value in its place in `golden/compare.py`.

**After the forward-engineering review (28 November 2026)**
- Specifications: rules only about the old screen's mechanics are *legacy interaction*, with no acceptance criterion; an example's criterion states its event, not the rule's condition; a journey's screen with nothing of the capability is named as context, not given an empty table (#393).
- The package: every capability has its service or job task; SQL tables and ORM entities are stored records, rendered with their columns; the copy for the team keeps the application's own e-mail addresses and IDs (#394, #478).
- Golden datasets: values an outcome states are compared by value; an unchecked case is never a pass, and `compare.py` exits 2 until the team asserts it (#421).

**Mainframe source packages**
- One table of source kinds, from AWS Transform's list: upper-case extensions, `.cobol`, `.pl1`, and members with no extension or `.txt` classed by their content.
- CICS transactions from DFHCSDUP's DEFINE statements (with `$`, `#` and `@` in names) and from IBM's CICS resource-builder YAML.
- A package check after the snapshot, before any upload: files AWS Transform's table does not name, content and extension that disagree, files that are not text or not in one encoding, and which system extracts are present.
- The guide says how to bring source from a mainframe.

**Claude's usage limit (from the Bank-of-Z run, MP-05)**
- Rule extraction is done only when the plugin's result has no phase whose agents were refused (the P0 panel's judges, the data-object catalog); `reframe resume` resumes the workflow so only those agents run again.
- The resume prompt says the limit has reset, so Claude finishes the step instead of offering to later.
- A step stopped by the limit shows the tokens it used, not zero: tokens come from the whole session, agents included.

**The design in the background (MP-07)**
- `reframe design` runs its round in a background worker, as pipeline 4's specification says and as the assessment and the reconciliation do; `--foreground` keeps it in the terminal. `reframe status` shows the round's stage, and a round that stops part-way is finished by `reframe resume` or the next `reframe design`.

**Teardown in the background (MP-08)**
- `reframe teardown` asks for consent in the terminal, then deletes in a background worker; `--foreground` keeps it in the terminal. The worker acts only on a consent the terminal recorded for it and has not used, and the resources must still be exactly the ones consented to. `reframe status` shows the last step, or why it stopped.

**Code quality**
- `reframe.core.commands` is one module per command group, and every module is type-checked.

**Proven on**
- Live, Claude only: JPetStore 6 (Java) and eShopModernizing (.NET Framework), from `reframe run` to `reframe export`, run locally; nothing from them is committed. Results in [docs/any-legacy.md](docs/any-legacy.md), section 7.
- Live, with both tools: IBM's Bank-of-Z (mainframe), from `reframe run` through the reconciliation, teardown and a first design round, run locally; nothing from it is committed. What happened at each step is in [docs/how-it-works.md](docs/how-it-works.md).

## 1.0.0 (27 November 2026)

The first release for anyone to try: with Claude only, or with Claude and AWS Transform. Tested end to end on mainframe code; open source under the MIT License, at github.com/CodeStrata/reframe.

**Published examples**
- Only CardDemo's example reports are published, with CardDemo's licence and notice beside them; other codebases Reframe is tested on are run locally, and nothing from them is committed.

**Code quality**
- Reframe is classed as Beta.
- CI lints with ruff, type-checks with mypy and fails below 80% line coverage, with the checkers pinned in the `dev` extra.
- The drivers of both assessments and the command handlers are tested stage by stage.

**Signing in**
- `--auth api-key` signs Claude in with an Anthropic API key (`ANTHROPIC_API_KEY`, and `ANTHROPIC_BASE_URL` for a gateway), on every command that runs Claude and in the guided run. The key is passed to Claude Code and never written.
- Amazon Bedrock on a Claude-only run: `--auth bedrock --profile <profile>` uses the profile for Bedrock only, with no AWS resources; a Bedrock API key needs no profile.
- The reconciliation and the design check a Bedrock sign-in against the run's profile; before, `--auth bedrock` always failed their preflight.
- Estimates say who is billed, and `reframe publish` replaces an API key it finds.

**Exports**
- `reframe export --to jira` and `--to azure-devops` write the design's backlog as each tool's CSV import file: epics, features (Azure DevOps) and a story per capability, with its requirements, rules, open questions and acceptance criteria, all with the AI-DLC package's IDs.

**Evidence**
- `python -m reframe.reconcile.expert` gives the accuracy audit's sample to a mainframe expert, blind, as one page and a CSV to fill in, and reads their verdicts back: their accuracy figures, their agreement with each judge and with the audit, and the rules they call wrong.
- The larger-codebase spike (SC-01) compares the public candidates, their sizes and licences, with cost estimates for the owner's choice.

**The design (pipeline 4)**
- Golden datasets (P4-11): per capability, the cases the new system must answer as the legacy one does, from the worked examples and the decision-table rows, in `golden/` in every form of the package. `golden/compare.py` compares a new system's answers and reports formatting apart from business differences. Until legacy outputs are captured, the expected outputs come from the rules.


**The design (pipeline 4), `reframe design`**
- The screen inventory and how screens connect: every BMS map drawn as a 3270 copy, each link citing its source lines.
- User journeys, and modern screens with every legacy screen, field and key mapped to what replaces it.
- A clickable prototype beside the legacy screens, with marks reviewers can download.
- A final specification for every capability, with acceptance criteria, data contracts from the copybooks, decision tables and open questions. It is final where the function is signed off and draft otherwise.
- The AI-DLC package in Kiro, Claude Code and Spec Kit forms, with traced IDs, `[FILL IN: ...]` placeholders and `START-HERE.md`. `--package` copies it and `--check` lists what is left.
- Rounds with more context (personas, decisions, a design system, a style reference, prototype reviews, sign-offs). A round redoes only what the context touches, and says why in `changes-<round>.md`. `--plan` says it beforehand.

**Claude only**
- `reframe run --tools claude` and `reframe setup --tools claude`: a run with no AWS account, no AWS resources and nothing to tear down.
- The reconciliation checks every Claude rule against the source code, in Claude's own domains and functions. The design and publishing work unchanged.

**Sharing**
- Every run lives in `<workspace>/.reframe/<project>/<run>/`, with `inputs/` for added context and `outputs/` for what Reframe makes.
- `reframe publish --to aws` uploads the run's `source/`, `results/` and cleaned `reports/` to the standing private bucket. Publishing is optional.
- `reframe publish --to pages` publishes the cleaned copy to a GitHub Pages site, after a typed yes to a warning that the site is public.
- The CardDemo example reports are on this repository's Pages site.

**The repository**
- A shorter README, the full guide in `docs/guide.md`, CONTRIBUTING, this changelog and issue templates.
- CI on Linux and macOS with Python 3.10 to 3.13, plus a check that the built package installs and runs.

## 0.4.0 (24 November 2026)

**The reconciliation (pipeline 3), `reframe reconcile`**
- Rules both tools describe the same way are agreed. Claude decides every other rule against the source code, and Reframe checks the evidence.
- One SME list, recommended requirements in AWS Transform's frame, and the reconciliation page.
- Part 2 added Reframe's own confidence, rule kinds, worked examples, possible defects, decision tables, risk per capability, *Review first*, and the review loop with several reviewers and sign-offs.
- `reframe review`, and `reframe export --to xlsx`.

**The Claude assessment (pipeline 2), `reframe claude`**
- Claude's code-modernization plugin runs on the same snapshot, alongside AWS Transform, with requirements generated by Reframe and the graph loaded into Neptune.
- A comparison page for the two tools.

**Sharing**
- `reframe publish`: a copy cleaned of the account's identifiers.
- A private reports bucket in the AWS account, opened by project with `reframe reports`.

## 0.3.0 (17 November 2026)

- The AWS Transform assessment (pipeline 1) end to end from one command: the snapshot, Terraform for the AWS resources, the job, the reimagine connector, retrieval and the business review report.
- `reframe teardown` deletes only what the run's own records say it created, after consent.
