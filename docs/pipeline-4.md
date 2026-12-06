# Reframe specification: the design (pipeline 4)

Status: agreed by the owner on 25 November 2026 (P4-01). The owner's decisions of that day are written in (section 9): the engineer gives the target stack; signed-off functions are final and the rest draft; Reframe's own design system, which a context file replaces; the name *the design*, run with `reframe design`. Stories are in [the plan](plan.md), pipeline 4.

## 1. Goal

After the reconciliation (pipeline 3) has given one reviewed set of recommended rules and requirements, Reframe designs the modernized application, not a lift and shift of the 3270 screens:

1. reads every legacy screen (BMS map) into its fields, positions, attributes and function keys, with no model, and draws each as a faithful 3270 copy;
2. reads how the screens and programs connect, from the source, each link citing its lines;
3. groups the screens into the journeys people do, each linked to its capabilities and requirements;
4. designs modern screens for each journey, with a mapping table that takes every legacy screen and field to what replaces it (kept, merged, dropped or new) and why;
5. draws an interactive, clickable prototype of the modern screens, each beside the legacy screens it replaces, that reviewers can mark;
6. writes the final specifications per capability: requirements, business rules with worked examples, screen specifications, data contracts, acceptance criteria and open questions, each citing its sources;
7. writes an AI-DLC package, in a form Kiro loads and a form Claude Code loads, for the forward build on the engineer's target stack;
8. keeps all of it up to date as people add context, redoing only what the context touches and saying what changed.

Model steps write structured results that cite requirements, rules, screens and source lines. Reframe checks every citation and draws every page, the prototype and the package itself, as in pipelines 2 and 3.

## 2. Scope

| In | Out |
|---|---|
| Online screens: every BMS map in the snapshot (21 on CardDemo, including the optional modules' 4) | Generating the application's code: the package is for the forward build. P4-08 builds one journey from it only to check it loads and is complete |
| Batch functions: specifications and data contracts, with jobs described as services or scheduled jobs; no screens or journeys | Deploying anything, and data migration |
| The reconciled requirements and rules, the SME list and its answers, the reviewers' marks and sign-offs | Deciding rules again: a change to rules goes through `reframe reconcile` first, and the design reads its results |
| Copybooks, as the shape of sample data and data contracts | Any AWS resource: the design, like the reconciliation, needs none |

## 3. Commands

| Command | What it does |
|---|---|
| `reframe design` | Guided: checks the reconciliation is done, asks for the target stack if the run has none, shows the estimate, and runs in the background. Stops above the batch limit |
| `reframe design --stack "<front end>; <back end>; <data>"` | Gives the target stack without asking, for example `"React with TypeScript; Java 21 with Spring Boot; PostgreSQL"` |
| `reframe design --foreground` | Runs the round in this terminal instead of a background worker |
| `reframe design --context <folder>` | Adds design context (section 5). The folder is remembered for later rounds |
| `reframe design --max-batches <n>` | Goes ahead with a larger estimate |
| `reframe design --open` | Opens the design page, with the prototype |
| `reframe design --package <folder> [--form kiro\|claude-code\|spec-kit\|all]` | Copies the latest package into a folder, cleaned as `reframe publish` cleans its copy (default: all three forms) |
| `reframe status`, `reframe resume`, `reframe review`, `reframe publish`, `reframe export` | As today, with the design added: its stage and round, resuming after Claude's usage limit, reading prototype review downloads, including the design page and prototype in a published copy, and S-13's backlog files taking the final specifications when they exist |

**The target stack** is the engineer's input. It is never guessed: the guided command asks, offering common stacks as numbered choices and *something else* typed in. `reframe design` without `--stack` still runs, writing the data contracts with neutral types; giving the stack later starts a round that adds its types, with no Claude step. It is recorded in the run with who gave it and when. A run has one target stack: `--stack` on `reframe run` or `reframe claude`, given for the plugin's brief ([pipeline 2](pipeline-2.md), stage C4b), records the same one, and the plugin's own recommendation is never recorded as it. A `target-architecture.md` in the context folder adds the detail (versions, services, integration, non-functional requirements); the stack line still comes from the engineer. Changing the stack starts a new round that redoes only what depends on it: the data contracts' types, the screen specifications' component notes, and the package (section 4, stage D9).

## 4. Stages

| Stage | What it does | Model |
|---|---|---|
| D0 Preflight | The reconciliation is DONE for this snapshot; the snapshot's SHA-256 matches; Claude is signed in; the context folder exists. The target stack is used when given; without it the data contracts have neutral types | No |
| D1 Screen inventory | Every BMS mapset, map and field read | No |
| D2 Screen flow | How screens and programs connect | Only for what the source leaves open |
| D3 Journeys | Screens grouped into tasks | Yes |
| D4 Modern screens and mapping | New screens per journey, and the mapping table | Yes |
| D5 Prototype | The clickable app | No |
| D6 Final specifications | Per capability | Yes |
| D7 Package | Kiro and Claude Code forms | No |
| D8 Design page | One page over all of it | No |
| D9 Rounds | Only what new context touches is redone | – |

### D1 Screen inventory (P4-02)

Reframe parses every `DFHMSD`, `DFHMDI` and `DFHMDF` macro, with continuation lines, into: mapset and map names, size, and each field's name, line, column, length, attributes (`ASKIP`, `PROT`, `UNPROT`, `NUM`, `BRT`, `NORM`, `DRK`, `IC`, `FSET`), colour, highlight, `INITIAL` text, `PICIN` and `PICOUT`, and whether it is a label (unnamed, with initial text) or a data field. The symbolic map copybook (`cpy-bms/`) is matched to each map. Function keys come from the programs that send the map: Reframe reads `EIBAID` and `DFHPFn`, `DFHENTER` and `DFHCLEAR` conditions and the paragraph each leads to, with their lines. A key whose handling the source does not show is listed as *unknown*, not guessed.

Each screen is drawn as a faithful 3270 copy: a 24 × 80 grid, the field colours and intensities, protected and input fields told apart, and a list of the function keys. Results: `design/screens.json` and `outputs/design/legacy/<map>.html`.

**Checked:** every map in the snapshot is read and matched to the program that sends it; every field lies inside the map; every named field appears in the symbolic map copybook. Fields that overlap in the source are reported by kind (data over data, an attribute byte on data, a shared attribute byte), not treated as errors: CardDemo's own maps have eight such notes. A key the screen shows but no program tests, or one a program tests but the screen does not show, is listed for review. The spike (P4-02) did this on all 21 CardDemo maps; what it found is in [spikes/p4-02-screens.md](spikes/p4-02-screens.md).

**A web front end on a mainframe (MP-09, 30 November 2026, #511).** Some mainframe codebases have browser pages beside their BMS maps, as IBM's Bank-of-Z has: HTML pages whose scripts call the programs through z/OS Connect. Reframe finds them (an HTML page with a body and a script or a form, outside documentation, site templates, tests and libraries) and reads them with the general reader of [any-legacy.md](any-legacy.md) section 5.4: each page's fields and actions by a checked Claude step citing its lines, and the links between pages by pattern, then a checked step. Each page's calls are followed with no model: the page's script calls the API client's method, the method builds a URL with its HTTP method, a z/OS Connect operation (`operations/<path>/<method>/operation.yaml`) names its asset, and the asset (`zosAssets/<name>/zosAsset.yaml`) names its program, or an IMS transaction code whose program IMS's own definitions give (`CREATE TRAN ... SET(PGM(...))`, or the stage 1 `APPLCTN` and `TRANSACT` macros). Every call cites each line on the way; a call no operation serves is listed, never guessed. The pages join the maps in `design/screens.json` and their links the CICS flow in `design/flow.json` (with the calls under `calls`), so the journeys, the modern screens and the prototype cover both. A page's programs are the ones its own calls reach (a shared header's lookup counts only for a page with no call of its own), so it joins the domain of those programs' rules, as a map does. Each page's legacy page lists its calls. On Bank-of-Z, with no model: 10 pages, 21 operations, every one reaching its program; every page that calls the mainframe reaches its programs, with no call left open; 7 links between pages by pattern and 21 built by a script helper, left to the checked step.

### D2 Screen flow (P4-03)

Read from the source, each link citing its lines:

- transaction to program, from the CSD (`DEFINE TRANSACTION`);
- program to map, from `EXEC CICS SEND MAP` and `RECEIVE MAP`;
- program to program, from `XCTL`, `LINK` and `RETURN TRANSID`;
- menu options to programs, from option tables such as `COMEN02Y` and `COADM02Y`;
- function keys to targets, from D1.

Where a target is held in a variable that the source sets in more than one place, a model step reads the code and names the targets, each with its lines, which Reframe checks exist. A target still unknown is shown as such. Result: `design/flow.json` and a map on the design page, screens as nodes, links labelled by key or option.

**Checked:** every cited line exists; every screen is reached from a transaction or a menu, or is listed as *not reached*, with what was looked for.

**Command:** `python -m reframe.design.flow [--run <run>]` writes `design/flow.json` and `outputs/design/flow.html`, the map and each screen's links.

**How targets are read.** A transfer's target is resolved from a literal, a `VALUE` constant, the `MOVE`s into its variable, or a table filled by `VALUE` clauses and redefined with `OCCURS`, such as a menu's options; in that case every program in the table is a target, with its option. A variable the program only ever sets to its own name before transferring stands for the screen the user came from, which the source records at run time; it is shown as such. A key leads to what its branch moves into a transfer's variable, or transfers to by a name the program never changes, reading nested `IF`s and `EVALUATE`s and `WHEN`s stacked on one another, and one paragraph down.

**On CardDemo** (25 November 2026), in about one second:
- 25 transactions, 65 transfers, 1 call and 36 key links, every cited line checked;
- nothing left open, so no model step ran;
- all 21 screens are reached by navigation;
- F3 leads somewhere on 20 screens (the menu, or the screen the user came from). On Login it ends the session.
- **The map** is drawn from the most-entered screen, the sign-on, which every program transfers to when it starts without a session. It shows Login, then the two menus, then the 15 function screens, then View Authorization Details. Transfers back to the sign-on, F3, F12 and returns to the caller are listed under each screen, not drawn.

The model step for targets the source leaves open is built when a codebase needs it.

### D3 Journeys (P4-04)

One model step per domain groups the screens into journeys: the tasks people do (for example *Sign in*, *Find and view an account*, *Update a card*). Each journey has a name, the role who does it (from `personas.md` if given, otherwise from the requirements' user stories), its steps in order (screen and action), and the capabilities and requirements it serves, by key.

**Checked:** every screen is in at least one journey, or is listed as unused with the reason; every step follows a link in D2 (or stays on its screen, or goes back the way it came); every capability and requirement key exists, and each requirement belongs to one of the journey's capabilities. A failed answer is asked once more with the reasons, as in pipeline 3; what still fails is kept and listed. A screen belongs to the domain of the business function holding most of its programs' recommended rules. Each step is given its domain's screens (inputs with their labels, outputs, keys), capabilities and requirements, and the whole screen flow, so a journey can start at the sign-on or a menu of another domain.

**Command:** `python -m reframe.design.journeys [--run <run>] [--context <folder>]` writes `design/journeys.json` and `outputs/design/journeys.html`.

**On CardDemo** (25 November 2026):
- **Steps:** 4, one per domain with screens. They ran on the Claude subscription in about 4 minutes, for $4.10 at API prices.
- **Journeys:** 20, covering all 21 screens. Every answer passed Reframe's checks the first time, and no screen was left unused.
- **Examples:** *Find and view an account* (sign-on, Main Menu option 1, View Account, then F3 back to the menu), *Add a transaction type* (Admin Menu, the type list, then F2 to the update screen), and *Report or clear fraud on an authorization*.
- **Coverage:** 86 of the 154 capabilities and 742 of the 1,136 requirements. The rest are mostly batch and background functions, which section 2 gives specifications but no journeys; P4-07 checks that none of them is a screen's.

### D4 Modern screens and mapping (P4-05)

One model step per domain (not per journey, so that a screen many journeys share, such as the sign-on or a menu, is designed once, and a list and its detail can become one screen) designs the modern screens for the domain's journeys as a structured tree of components from the design system's list (section 5): page, section, form, field, table, list, tabs, button, link, message, dialog. Each component says what it shows or does, the requirements and rules it serves (by key), its validation and messages taken from the rules, and its keyboard access.

The mapping table takes **every legacy screen and field** to what replaces it:

| Legacy | Becomes | How | Why |
|---|---|---|---|
| a screen | one or more modern screens | kept, merged, split, dropped | from the journey and requirements |
| a data field | a component | kept, merged, dropped | for example the date and time in the header become the app's own header |
| a label | a component's label, or dropped | kept, dropped | |
| a function key | a button, link or shortcut | kept, merged, dropped | PF3 *Exit* becomes *Back* |
| – | a new component | new | a need the 3270 screen could not meet, citing the requirement |

The steps follow the UI guardrails from the research behind part 2 of the reconciliation ([pipeline-3.md](pipeline-3.md), section 8.2): do not recreate poor 3270 usability; never hide a validation in the screen only, every validation keeps its rule; keep keyboard-heavy flows fast for the people who use them; meet WCAG 2.2 AA.

**On CardDemo** (25 November 2026), 4 steps and one links pass took about 25 minutes, $19.60 at API prices.
- **Screens:** 20 modern screens and one shared application shell. The main and admin menus became one Home screen; card view and update became one card detail.
- **Mapping:** all 683 legacy screens, fields and keys mapped: 234 kept, 347 merged, 52 split, 50 dropped.
- **Checks:** every validation rule is shown, and no check failed.
- **Links pass:** the domains ran in parallel, so the menu domain first guessed other domains' screen ids. Reframe now merges screens of one id that replace no legacy screen (the shell) into one shared screen. It then asks a domain that links to screens nobody designed once more, giving it every other domain's screens.

**Per screen** (added 25 November 2026, from the research's UI modernization template), each modern screen also records what the design step does not yet carry:
- the role who uses it;
- the data it depends on: the files, tables and copybooks its legacy programs read and write;
- the services it will call, by name;
- the legacy screen's pain points the design removes, such as typed option codes, paging keys or errors shown one at a time;
- test scenarios for user acceptance: one per journey step, written from the worked examples.

It already records its purpose, fields, validations, rules and the programs behind it. One more guardrail joins the four above: every screen is checked with the people who use it, in the prototype, before it is final.

**Checked:** no legacy field is left unmapped and none is mapped twice; every component is from the design system; every key cited exists; every rule of kind *validation* that a screen's program applies is shown by a component of that screen.

### D5 Prototype (P4-06)

Reframe draws one static HTML app, with no build step and nothing loaded from outside, in `outputs/design/prototype/`:

- a route per modern screen, and navigation that follows the journeys;
- sample data shaped by the copybooks: each field's type, length and format from its `PIC`, filled from a fixed seed so every round shows the same data, with values from the rules' worked examples where they exist;
- messages and validations written from the rules, in the code's own words where the rule quotes them;
- on each screen, *Show the legacy screen* opens the 3270 copies it replaces, with the mapping;
- marks, as on the review pages: *Agree*, *Needs change* or *Question* with a comment, on each screen and component, and sign-off by journey, downloaded as JSON or CSV in the `reframe-review/1` format with the tool *Reframe's design*. A *Needs change* or *Question* redoes the domain that designed the screen; a journey sign-off is listed in `changes-<round>.md` and changes nothing else.

**Command:** `python -m reframe.design.prototype [--run <run>]` writes `outputs/design/prototype/index.html`. It's one file: the screens' data is embedded and its script runs offline.
- **Routes:** each modern screen is a route. The shared screens (header, navigation) frame every screen, and a link to a shared screen goes to Home: the screen with the most links out.
- **Sign in:** the prototype starts at the screen that replaces the sign-on.
- **Actions:** a button runs its screen's checks first. An empty field whose check says it is required shows that check's message from the rule. Then the button opens its screen, or shows the success message the design quotes.
- **Lists:** a row in a list opens the screen the list's view link opens.

**On CardDemo** (25 November 2026), with no model and in under a second:
- 19 screens, framed by the shared shell, start at Sign in with Home as the hub;
- 20 journeys can be walked;
- all 21 legacy copies are embedded, for 433 KB in all.

A stub-DOM run of the page's script (`tests/design/render_prototype.js`) renders every route, runs each screen's main action and opens its legacy and review panels, with no script error. Every link leads to a screen that exists. The success messages are the rules' own, for example "User <id> has been added ...".

### D6 Final specifications (P4-07)

Reframe assembles each capability's specification with no model. One model step per function, in batches of up to 12 capabilities, writes only the parts that need words: a summary, an acceptance criterion for each requirement no worked example covers, and a design note for each technical rule.

| Part | From |
|---|---|
| Final requirements | The reconciled requirements, with the reviewers' marks applied and *Agree* kept word for word |
| Business rules | The recommended rules, with their kind, confidence, worked examples and evidence |
| Screen specifications | D4's screens and mapping for the journeys that serve the capability |
| Data contracts | The copybooks the capability's programs use, as records with typed fields (a `PIC S9(7)V99 COMP-3` becomes a signed decimal with 7 integer and 2 fraction digits), on the target stack's types |
| Acceptance criteria | Given/When/Then written from the worked examples, each citing its rule; the same criteria S-13 exports |
| Open questions | The SME list's open entries for the capability's rules |

Each specification also carries (added 25 November 2026, from the research's business-rule template):
- **Decision tables:** the capability's decision tables from the reconciliation (P3-23), each row citing its rule, and the combinations no rule covers listed as gaps for an SME.
- **Classes:** each rule and requirement classed as a *business rule*, *formatting*, *error handling*, *side effect* or *historical artifact*, taken from the rule's kind (P3-21): business, validation and compliance rules are business rules; display is formatting; error handling stays; side effect stays; leftover is a historical artifact; technical steps go to the design notes. The forward build keeps business rules exactly, may restyle formatting, and asks before carrying a historical artifact.

A capability in a signed-off function is **final**; every other one is **draft**, marked so in the specification, the page and the package. **Checked:** every requirement, rule, screen and copybook cited exists; every requirement of the capability is in its specification.

**Command:** `python -m reframe.design.specs [--run <run>] [--stack "<front end>; <back end>; <data>"]` writes `design/specs/` (one specification per capability), `design/contracts.json` and the design page, `outputs/design/index.html`.
- **Acceptance criteria:** one per worked example of the capability's rules, the Given from the example's inputs, the When from the rule's trigger (`WHEN x, THE y SHALL z` gives *x*) and the Then the example's own; each cites its rule and every requirement the rule is behind. The step writes one more for each requirement no example covers, citing that requirement's own rules.
- **Data contracts:** each copybook a capability's programs copy (`COPY`, `EXEC SQL INCLUDE`), read with no model into records of typed fields, with 88-level values, OCCURS and REDEFINES. A copybook is a *file record* where the program reads into, writes or rewrites it, or copies it in its FILE SECTION; otherwise *working storage*. The screen copybooks (`cpy-bms`) are left out.
- **The target stack:** `--stack` is recorded in `design/stack.json` with when it was given. Reframe adds the code and column types from a table it knows (Java, Kotlin, C#, Python, TypeScript, Go; PostgreSQL, MySQL, SQL Server, Oracle, Db2). Without a stack, or for one the table does not know, the neutral types stand and the page says so. Changing the stack redoes only the contracts, with no model step.
- **Runs as:** online where the rules' entry points are CICS transactions or the programs are behind screens, a scheduled job where they are JCL, else a service.

**On CardDemo** (26 November 2026), 16 steps and 2 retries took about 26 minutes of step time, $11.21 at API prices, with no stack given yet:
- **154 specifications**, 52 final (the two signed-off functions, Daily Transaction Processing and Reporting and Online Account and Transaction Management) and 102 draft; 89 online, 61 scheduled jobs, 1 both, 3 services.
- **1,136 requirements and 1,185 rules**, classed: 570 business rules, 172 error handling, 170 formatting, 12 side effects, 17 historical artifacts, 262 design notes.
- **1,505 acceptance criteria**: 1,291 from worked examples and 214 written for the 191 requirements no example covers. 262 design notes, one per technical rule.
- **40 data contracts**, 113 decision tables with 82 gaps, 485 open SME questions.
- **Checks:** every citation exists, every requirement has a criterion and every technical rule a note; nothing failed. The page is 3.1 MB.

**After the forward-engineering review (28 November 2026, #393).** Three changes, all with no model:
- **Legacy interaction.** A rule only about the old screen's mechanics (a key the screen refuses, cursor placement, a paging or exit key, session plumbing such as `COMMAREA` or a first entry) is classed *legacy interaction*, read from its words. Its worked examples give no criterion, since they test the key. A requirement purely about a refused key or the cursor gets none, and its specification says why; any other legacy-interaction requirement (paging, an exit key, re-entry or session handling, which can hide behaviour the business needs) gets a criterion the model writes against what the modern screen does instead (P4-18). Each specification lists it under *Legacy interaction to replace*, and the first screen task carries it. A business rule that only mentions a key or a typed Y or N keeps its criteria, each with a note naming what the modern screen replaces. A technical rule stays a design note. On CardDemo's published specifications the patterns pick about 140 of 1,185 rules; restating the business intent of the rest in channel-neutral words is for a later round with the model.
- **One event per worked example.** An example's criterion no longer restates the rule's condition, which a counter-example does not meet: its WHEN is the event ("the sign-on processes these inputs"), and the GIVEN holds the case. A trigger written as two WHENs reads as one ("x and y"). An event written by the model for each example is for a later round.
- **Screens.** A journey's screen with nothing of the capability is named as context, without an empty component table. The model step still reads every screen of the journeys, so a saved answer still fits and a round redoes nothing for this.

**Where a worked example sits (P4-16, 30 November 2026, #536).** An example's criterion used to sit under every requirement its rule is behind. On CardDemo's ASGD-C01 one rule (keep the work copy on a normal end, discard it on an abend) is behind two requirements, and its only example, the abend, sat under both. Which requirement an example tests is in its words ("abend" against "ends abnormally"), so the model step says it: each example whose rule is behind more than one requirement is listed as a shared example, and the answer places it under the requirements whose case it shows. Reframe checks that each is placed once, under its own requirements, and that every requirement left without a criterion gets one written. An answer saved before this has no placement and keeps the old way; only a batch with shared examples is redone. The other half of the defect, a WHEN that contradicted its GIVEN, was already fixed by the event above; the published CardDemo package predates it.

**Business needs, not the legacy mechanics (P4-15, 30 November 2026, #535).** The assessment's requirements describe the legacy system as it works today, read from the code; they stay that way, as the evidence of what must be kept. The specifications are for the reimagined application, so the same model step now also writes:
- **Business needs:** each capability's requirements restated as what the business must get, in plain words with no data sets, record layouts, byte positions or mainframe mechanics, keeping the values the rules give. Each need names the requirements it restates, and Reframe adds their rules. Reframe checks that every requirement is named by a need and that each need names only the capability's own requirements. On CardDemo the sort before statements (AWS Transform's REQ-F-001, byte 263 and all) serves one need: each card's statement lists only that card's transactions, in transaction order.
- **Folding:** a capability whose requirements only move or prepare data for another listed in the same batch (a sort, a copy, a file load, an extract) names it. It is then built as part of that one: both say so, in the package and on the design page, and its IDs, criteria and tasks stay, so the trace to the code holds. Reframe checks that the target is another capability of the batch and does not itself fold; a fold it cannot place is dropped.
- **Shown first:** each specification lists its business needs before its requirements, and each requirement shows its need first and its legacy wording after it, as built today. Spec Kit's functional requirements do the same; the design page shows the need in bold over the legacy wording. CHANGES.md reports needs added, removed or changed, and a capability newly built as part of another.

The step's method is now `specs-2`, so the next design round writes the needs for every batch: on CardDemo about the cost of the first round's specifications (16 steps, $11.21 at API prices on 26 November). One live round on CardDemo, on the owner's yes, records the real time and cost. An answer saved before this has no needs, and its specifications keep the old layout.

**Fixes from the review (P4-17, 30 November 2026, #543).** A folded capability keeps its tasks and their IDs, each titled "Within <the capability it serves>" and saying to build it there, not as a step of its own. Which folds are kept no longer depends on the order of the specifications: first a fold into nothing known is dropped, then every fold into a capability that folds itself. On a mainframe, `reframe design --plan` names the web pages the round will read (MP-09). Following a page's calls: a `fetch` takes its method from its options; a script from the site's root (`/js/app.js`), a side-effect import or a dynamic one is followed; a script only one page loads is that page's own, and only one that more than one page loads counts as shared; an operation at a bare parameter path (`/{id}`) matches no other URL. Db2 tables (MP-10): a `/* ... */` comment, over any number of lines, is not read as DDL, while in JCL a line starting `/*` still ends the in-stream data; a program uses a table where its SQL names it as a table (after FROM, JOIN, INTO, UPDATE or DELETE FROM), not where a column or host variable has its name.

**Db2 tables (MP-10, 30 November 2026, #512).** On a mainframe, a Db2 table is a data contract beside the copybooks: each `CREATE TABLE` in an SQL DDL file, or in-stream in a JCL member, a procedure, a control card or a JCL template (`.j2`, known by its content), is read with no model as for any stack, with its columns, their SQL types and whether they may be empty. Its key is the primary key or, as Db2 keeps keys, a unique index (`CREATE UNIQUE INDEX ... ON table(...)`). A program uses the table when it copies a host-variable copybook that declares it (`EXEC SQL DECLARE ... TABLE`) or names it in its SQL, so the table is among the capability's stored records. The specification names the copybooks that declare it and says where a declaration differs from the table (a column's type, or a column only one has): on Bank-of-Z, `ACCDB2` declares the balances as `DECIMAL(10, 2)` where the table has `DECIMAL(12, 2)`. A table defined in two files is cited where the DDL file is, naming the other; a table with a copybook's name is `<name>-TABLE`. On Bank-of-Z, 4 tables from two JCL templates; on CardDemo, 3 from its DDL and control cards.

### D7 Package (P4-08)

Written by Reframe from D6, in `outputs/design/package/v<round>/`, in three forms:

- **Kiro:** `.kiro/specs/<capability>/requirements.md` (EARS requirements and acceptance criteria), `design.md` (screens, components, data contracts, the flow) and `tasks.md` (build tasks, each citing requirement and rule IDs); `.kiro/steering/product.md`, `tech.md` (from the target stack and `target-architecture.md`) and `structure.md`.
- **Claude Code:** `CLAUDE.md` (the product, the stack, the conventions and how to use the specs), `specs/<capability>.md`, `tasks.md`, and the prototype in `ui-reference/` as the UI to build to.
- **Spec Kit** (added 25 November 2026):
  - **The constitution:** `.specify/memory/constitution.md`, with the non-negotiables. The legacy source is read-only; data is synthetic only, with no personal data; every item keeps its requirement and rule IDs; the target stack; final versus draft; and the order of replacement (P4-12).
  - **Per capability:** `specs/<capability>/spec.md`, `plan.md` and `tasks.md`.
  - **Role files:** `.claude/agents/<role>.md` for business rules, UI modernization, data, API, test generation (the golden datasets, P4-11) and compliance, each with its template and guardrails.

  Each task names the role that does it.

Every requirement, rule, acceptance criterion and task keeps its ID, so the forward build stays traceable to the legacy source. Draft capabilities are marked draft. `CHANGES.md` says what changed since the last version. **Proved by the engineer** (the owner's decision of 26 November 2026, section 9): once they have given the stack and filled in the placeholders, they build *Sign in* from the Claude Code form in a scratch repository and record which acceptance criteria pass; START-HERE.md step 6.

**Command:** `python -m reframe.design.package [--run <run>] [--context <folder>] [--out <folder> [--form kiro|claude-code|spec-kit|all]]` writes `outputs/design/package/v<n>/` with the three forms, `CHANGES.md` and `manifest.json`, with no model.
- **IDs:** each function gets a short code from its name (Online Account and Transaction Management is `OATM`). Requirements are `OATM-REQ-F-123`, rules `OATM-BR-004`, capabilities `OATM-C16`, criteria `OATM-C16-AC-03` and tasks `OATM-C16-T2`. The codes and rule numbers are kept in `design/package-ids.json`, so an ID never changes between versions; a new rule gets the next number. Every form has `traceability.md`, which takes each ID back to the run's keys and the source lines, and `data-contracts.md`.
- **Tasks**, per capability, each for a role and citing what it implements: model the data (*data*), the business rules (*business rules*), the errors and messages (*business rules*), the services or scheduled job with the design notes (*API*), one per screen to the prototype (*UI modernization*), a test per acceptance criterion (*test generation*), and a review where the capability touches money, card data, personal data, security or audit (*compliance*). Every requirement is in an implementing task.
- **Versions:** a new version only when a file changes. `CHANGES.md` names, by ID, the capabilities added, removed or now final, and the requirements, rules and criteria added, removed or changed, and a changed stack.
- **Context:** `target-architecture.md` joins the stack in `tech.md` and `CLAUDE.md`; `personas.md` and `decisions.md` join `product.md`.
- **`--out`:** copies the latest version into an empty folder, cleaned as `reframe publish` cleans its copy; if anything is left, or the folder is not empty, nothing is written, so a filled-in copy is never overwritten.
- **What the engineer fills in** (`handover.py`): what only their team can give is left as `[FILL IN: <what>]` where it belongs. That covers the target stack and its detail (versions, build, testing, hosting, security, integration, non-functional needs), the house conventions (coding standards, naming, error handling and logging, style reference, review, definition of done), Spec Kit's technical context in the constitution, an *On this stack* section in each role file, and four Claude Code skill templates in `.claude/skills/`: `build-capability`, `write-acceptance-tests`, `model-data-contract` and `build-screen`, whose stack-specific steps are placeholders. A given stack and a context folder's `target-architecture.md` fill their parts.
- **START-HERE.md**, in the package and in each form, takes the engineer to a package ready for forward engineering: copy it; give the stack; fill in the placeholders; settle what is still open (the draft capabilities by function, the open SME questions, the decision table gaps and the historical artifacts, by ID); check what is left; prove it by building *Sign in* (the capabilities whose rules come from the sign-on screen's programs); then build final capabilities first.
- **`--check <copy>`** lists the placeholders left in a copy, by file, and its draft capabilities; it is ready when none is left.
- **Checked by Reframe:** every requirement, rule, criterion and task ID of every specification is in each form's own files (not only in `traceability.md`); every task cites a requirement; every requirement is in an implementing task; every draft is marked.

**On CardDemo** (26 November 2026), in 2 seconds: 1,113 files, 13 MB with the prototype. The 154 capabilities (52 final) have 820 tasks: 222 business rules, 118 data, 114 API, 99 UI modernization, 154 test generation and 113 compliance. No check failed. A cleaned copy left nothing behind. A copy has 85 placeholders in 18 files and 102 draft capabilities left; the *Sign in* slice is USPM-C01 *Sign on to CardDemo*, 19 criteria, still draft.

**After the forward-engineering review (28 November 2026, #394).**
- **Every capability gets its service or job task:** built from the design notes, else from its requirements. A capability that runs online and as a scheduled job names the job's legacy programs.
- **Stored records:** a file record, an SQL table and an ORM entity are all data the capability keeps. They are rendered with their columns in each specification, and the data task names them (L1-06, #478).
- **The copy for the team** (`reframe design --package`) is cleaned of the account, ARNs, S3 locations, the AWS profile, the run's resources, local paths and API keys, but keeps the application's own e-mail addresses and IDs, such as a sample address in a rule or a golden case's input. Anything published is still cleaned of both.
- **Role guardrails:** the UI role builds the modern equivalent of legacy interaction, never the key. The test role treats a criterion's legacy note as the behaviour to replace, and never treats an unchecked golden case as a pass.

### D8 Design page (P4-07, P4-10)

`outputs/design/index.html`, in the review layout: overview first (screens, journeys, mapping counts, final and draft capabilities); then the flow map, each journey with its screens side by side (legacy and modern), the mapping table with filters, and each capability's specification. The reconciliation page links to it, and `reframe publish` includes it with the prototype.

### D9 Rounds with more context (P4-09)

Each part is kept with a hash of what it was made from, as in pipeline 3. A new round redoes only the parts whose inputs changed:

| What changed | What is redone |
|---|---|
| The reconciliation (a new round of pipeline 3) | The journeys, screens, specifications and package parts of the functions whose requirements or rules changed |
| The target stack or `target-architecture.md` | Data contract types, screen specifications' component notes, the package |
| The design system | The modern screens' components and the prototype |
| `style-reference/` | The modern screens, the prototype and the package's conventions |
| `personas.md` | The journeys' roles, and what follows from them |
| Prototype marks | The marked screens and components; *Agree* keeps them |
| `decisions.md` | Whatever the decisions name |
| A sign-off | That function's capabilities become final |

Each round writes `design/changes-<round>.md`: what changed, why, and what was kept, and the package's `CHANGES.md` from it.

**Command:** `python -m reframe.design.pipeline [--run <run>] [--context <folder>] [--stack "<front end>; <back end>; <data>"] [--plan]` runs a round: the inventory and the flow, the journeys, the modern screens, the prototype, the final specifications, the design page and the package, in order. The context folder is remembered for later rounds.
- **Why a part is redone:** each model stage keeps, beside each part's hash, a hash of each piece of its input. A round names the pieces that changed, for example "prototype marks on its screens changed" or "personas.md changed".
- **Routing:** `personas.md` goes to every domain's journeys. Each decision in `decisions.md` (one per heading) goes only to the journeys, screens and specifications whose legacy or modern screens, functions, capabilities, requirements or rules it names, by name or package ID. A decision that names nothing is listed in the round's changes and goes to the package's product description only. *Needs change* and *Question* marks from the prototype's downloads go to the domain that designed the screen; *Agree* changes nothing. A function signed off in a reconciliation review download is final from that round, with no model step. `style-reference/` goes to every domain's screens and fills the package's style reference. `design-system/tokens.json` sets the prototype's colours and font.
- **`--plan`** says what a round would redo, and why, with no model step and nothing written. It cannot yet see what a redone part changes downstream.
- **The package:** a new version only when a file changes, its `CHANGES.md` carrying the round's own account.

**On CardDemo** (26 November 2026): `--plan` with nothing new redoes nothing: 4 journey domains, 4 screen domains and 16 specification batches kept. The tests cover a round with a persona, a *Needs change* mark, an *Agree* and a sign-off: only the marked domain's screens and the journeys are redone, the signed-off capability becomes final with no step, and the package's CHANGES.md says so.

**On a second test codebase** (run 8e5a08, 26 November 2026, kept locally), the first design round from `reframe design` took about 25 minutes and $11.40 at API prices. It read 6 legacy maps and made 6 journeys; the claim screen is listed unused, because no link reaches it. There are 9 modern screens, with all 90 legacy items mapped, and 57 specifications (all draft, since nothing is signed off) with 537 acceptance criteria and 196 design notes. The package is in three forms. The round also found two faults, now fixed:
- **Batches of one function shared an input file.** Their names were cut to 60 characters, so two batches running at once read each other's input, and one batch failed its checks. Each batch's file name now carries a hash of its full name.
- **No data contracts.** That codebase keeps its copybooks beside the programs as `.cpy` files, so copybooks are now found by extension wherever they are; the screen copybooks are left out.

A part that failed its checks is now done again in the next round, which says so. Round 2 redid only the failed batch, in 2 minutes, and left 0 problems and 2 data contracts.

### D10 Golden datasets and equivalence tests (P4-11)

Per capability, Reframe writes a golden dataset from the worked examples and decision tables: cases the new system must answer as the legacy one does. Each case has:
- a dataset ID and its capability;
- the legacy source it comes from, and the rule it covers;
- the input and the expected output;
- whether it is an edge case;
- the service or screen it is run against;
- the comparison method and tolerance.

Comparisons are exact for money, dates, status codes, IDs and counts, and a difference in formatting (padding, case, an edited amount's layout) is reported apart from a difference in business behaviour. The datasets go into the package as test fixtures with the test-generation role's tasks. Until P4-13 captures real legacy outputs, the expected outputs come from the rules and say so: equivalence is then asserted from the rules, not proven against the running legacy system.

**Written** with the package, with no model: every round and `python -m reframe.design.package` write `golden/<capability>.json` into each form, with `golden/README.md` and `golden/compare.py` (built 26 November 2026).
- **Cases:** one for each worked example of a capability's rules, and one for each row of its decision tables, with IDs `<capability>-GD-<n>`. A design note's examples are left out: a technical step is built from its note, not checked as behaviour. A table's gaps go into the dataset as `uncovered`, for the owner, not as cases.
- **Expected output:** the outcome in words, and the messages and codes it quotes (`literals`), which the new system must show word for word.
- **Kinds:** each input field is money, a date, a status, an ID, a count or text, from the words of its name, else the shape of its value.
- **Edge cases:** a validation or error-handling rule's examples, and any case whose outcome is a rejection, an error, a failure, an abend or a record not found.
- **What it is run against:** online, the modern screens whose components cite the rule (else every screen of the capability); a scheduled job, the rule's legacy program, which the job replaces; otherwise the capability's service.
- **The comparison:** `golden/compare.py <dataset> <answers>`, using the Python standard library only. Answers are given by case ID. Money is read from any layout (sign, padding, separators, currency), dates from the common layouts, IDs and counts as numbers. The same value written differently is *formatting*, a different value is *business*, and no answer is *missing*. A dataset is equivalent when no case is business or missing; the exit code says so.
- **In the package:** each capability's test-generation task names its dataset and every case ID. `traceability.md` lists each case with its task. The check requires every form to hold the dataset its task runs. The manifest keeps a hash per case, so `CHANGES.md` names cases added, removed or changed; the first version with datasets says so once.

**On CardDemo** (run fa1f61, from its 154 specifications, with no model, 26 November 2026): 1,595 cases for 139 capabilities, 633 of them for final capabilities. 1,000 come from worked examples and 595 from decision-table rows; 746 are edge cases, and 900 quote a message or code. 82 combinations are left uncovered for the owner. The cases run against 1,186 screens, 292 jobs and 117 services. The package grew to 1,536 files, and no check failed. The other 15 capabilities have only design notes, so they have no cases.

**After the forward-engineering review (28 November 2026, #421).**
- **Expected values.** An outcome that states a value ("the declined total is 110.00", "(OUT-ACCT-CURR-CYC-DEBIT) is 2525.00", "the account total resets to 0") gives the case that value, with its kind, compared by value. This is read with no model: on CardDemo's published criteria it finds values in about 70 of 1,654, and on JPetStore 4 of its 123 cases have values and 51 have messages. Structured expected values written by the reconciliation's decision step, for every worked example, need a live round and are the next step.
- **Unchecked is never a pass.** A case with nothing to compare is *unchecked*. `compare.py` reports how many cases were verified, and exits 2 when nothing differs but some cases were unchecked, until `--allow-unchecked` says the team's own tests assert them.
- **Legacy interaction has no cases**, like a design note.

### D11 Risk and replacement order (P4-12)

Each capability already has a risk (P3-24) and touches a list of things (money, card data, personal data, security, audit, record updates, reporting only). Reframe orders the capabilities for replacement: low risk and read-only first (reporting, inquiry screens), then updates, and money, security and adjudication last. Within that order, a capability that shares data stores or screens with another follows it. The order is shown on the design page and written into the package's constitution and tasks, each with its reason.

### D12 Spike: real legacy outputs (P4-13, low priority)

Whether real outputs can be captured from the legacy programs without a mainframe: the batch programs compiled and run under GnuCOBOL on the golden datasets' inputs, with the files they read built from the copybooks. CICS screens are out of reach this way. The spike records which CardDemo batch programs compile and run, what they need (files, sort, utilities), and whether their outputs can replace the rules' expected outputs in D10.

**Result** (28 November 2026, [spikes/p4-13-gnucobol.md](spikes/p4-13-gnucobol.md)):
- 10 of the 12 batch programs compile and 8 run. The statements program reads z/OS control blocks, and the export and import programs do not compile as written.
- The posting and interest rules agree with the real outputs, at the program's precision (it truncates to the cent).
- One recommended rule is wrong: the last account's interest is never posted.

So real outputs can replace the rules' expected outputs for batch programs that run, and a difference sends the rule back to the reconciliation.

## 5. Design context

Read from the context folder, by name:

| File | What it gives |
|---|---|
| `target-architecture.md` | Detail of the target: versions, services, integration, non-functional requirements |
| `design-system/tokens.json` and `design-system/components.md` | Replace Reframe's own colours and font, and its component list. `tokens.json` is read for the prototype's colours and font only: the keys `bg`, `fg`, `muted`, `line`, `card`, `accent`, `accent-fg`, `warn`, `ok` and `soft` (at the top level or under `colors`), and `font`; other keys, spacing included, are left out. Without them, Reframe's own plain, accessible set is used. `components.md` has one component per line, `- name: what it is`; Markdown around a name (`**Primary button**`) is dropped. With a house list, the modern-screens step also gives each component its kind, which of Reframe's own components it is (a primary button is a `button`, a data grid a `table`), and the prototype and the modern-screens page draw it by that kind under the house's name. A design made before kinds were recorded is drawn from the words in its components' names (P4-14) |
| `style-reference/` | The house's own examples to follow: screenshots or pages of existing applications, and code samples. The modern screens follow their look and patterns where the design system does not say, and the package's steering and constitution carry the code conventions |
| `personas.md` | Who uses the system and what they need |
| `decisions.md` | Decisions to follow, one per heading |
| Prototype review downloads | Marks on the prototype's screens and components (they redo the screen's domain) and journey sign-offs (listed only) |
| Reconciliation-page downloads | Their sign-offs only: a function signed off there is final. Their marks on rules and requirements are for a `reframe reconcile` round, not the design |

Pipeline 3's context (documents, its review downloads, the answered SME list) stays with `reframe reconcile`. The design reads the reconciliation's results, not its context.

## 6. Estimate

Before any model step, Reframe shows the steps by stage (journeys per domain, screens per journey, specifications per capability), minutes and cost at API prices, and stops above the batch limit, as the reconciliation does. On CardDemo the model steps are about 7 for journeys, 15 to 25 for screens, 153 for specifications (batched by function) and a few for the flow. The spike and the first live run set the figures.

## 7. Run folder and code

| Path | What it holds |
|---|---|
| `design/` | Working results: `screens.json`, `flow.json`, `journeys.json`, `modern.json` (the modern screens and the mapping), `specs.json` (the specification steps and their log), `specs/` (one specification per capability), `contracts.json`, `stack.json` (the target stack, with who gave it and when), `changes-<round>.md` |
| `outputs/design/` | `index.html`, `legacy/`, `prototype/`, `package/v<round>/` |

Code in `src/reframe/design/`: `inventory.py` (BMS), `flow.py`, `journeys.py`, `screens.py`, `prototype.py` with its template, `specs.py`, `contracts.py` (the data contracts), `package.py` and `pipeline.py`; each stage's page beside it, the design page in `designpage.py`.

## 8. Acceptance (P4-10)

On CardDemo run fa1f61, from the CLI only, with no AWS resources:

- all 21 maps are read and drawn, and every flow link cites lines that exist;
- every screen is in a journey or listed unused with its reason; every legacy field is mapped once;
- the prototype covers every modern screen, and every journey can be clicked from start to end;
- every capability has a specification whose citations Reframe checked; signed-off functions are final and the rest draft;
- the package carries the placeholders and START-HERE.md, and `--check` lists what is left (the *Sign in* build is the engineer's proof, after they give the stack);
- a second round, adding a design system, one persona and a prototype download with a *Needs change*, redoes only what those touch and writes what changed;
- the README and `docs/cli.md` describe pipeline 4 from the tested commands.

### Results (P4-10, 26 November 2026)

All on CardDemo run fa1f61, from the CLI (`reframe design --plan`, `reframe design`, `--package`, `--check`), with no AWS resources.

**Round 1** ran over the design built story by story, with no context. It had no Claude step and redid nothing: 4 journey parts, 4 screen parts and 16 specification parts were all kept, and the package stayed v1.

**Round 2** added an example context in the run's `inputs/design/`:
- a persona, the card services agent;
- a design system, `components.md` and `tokens.json`;
- a prototype download with one *Needs change*: on the account screen, search by card number as well as account number.

`--plan` said beforehand what the round would redo, and the round matched it:

| Stage | Redone | Kept | Why |
|---|---|---|---|
| Journeys | 4 domains | 0 | the persona goes to every domain's journeys |
| Modern screens | 4 domains | 0 | the design system goes to every domain's screens |
| Specifications | 10 parts | 6 | the 10 parts whose screens changed; the 6 kept are the batch-only functions, with no screen |

What came out:
- The account screen's search is now *Account or card number*.
- The journeys' role is the card services agent.
- The prototype uses the design system's colours and font.
- There are 22 modern screens with all 683 legacy fields mapped, and 154 specifications. Every stage has 0 problems.
- The package is v2 with its `CHANGES.md`. `--package` copies it as 1,113 files, and `--check` lists 85 placeholders to fill in and 102 draft capabilities to confirm.
- The round cost $61.61 at API prices on the subscription: journeys $7.89, screens $36.01, specifications $17.71.

**Found and fixed: rounds could not say why.** `changes-2.md` gave every reason as "an input changed (the earlier round did not record which)". CardDemo's parts were made before P4-09 recorded what each was made from, and round 1 kept them without recording it. A kept part with no record now gets one, so the next round names the reason, for example `personas.md`.

## 9. The owner's decisions (25 November 2026)

| Decision | Choice |
|---|---|
| The target stack, and where it comes from | **The engineer gives it**, in the guided command or with `--stack`; Reframe never defaults one. `target-architecture.md` adds detail. |
| Which functions go final | Signed-off functions are final; every other function is included and marked draft |
| The default design system | Reframe's own plain, accessible set, drawn with no outside files; `design-system/` in the context folder replaces it. *Proposed addition for the owner's agreement (25 November 2026, from the research):* a `style-reference/` folder of house screens and code samples, which the screens and the package follow where the design system is silent |
| The name | *The design*, run with `reframe design` |
| The target stack and the forward build (26 November 2026) | **The engineer's input.** Reframe leaves templates (skills, roles, steering, technical context) with placeholders, and instructions (START-HERE.md) for making the package ready for forward engineering; the *Sign in* build check is the engineer's step, not Reframe's |

## 10. Stories

| Story | Sections |
|---|---|
| P4-01 Specification and the owner's decisions | this document |
| P4-02 Spike: the screen inventory | 4 D1 |
| P4-03 How the screens connect | 4 D2 |
| P4-04 User journeys | 4 D3 |
| P4-05 Modern screens and their mapping | 4 D4, 5 |
| P4-06 The clickable prototype | 4 D5 |
| P4-07 Final specifications | 4 D6, D8 |
| P4-08 The AI-DLC package | 4 D7 |
| P4-09 Rounds with more context | 4 D9 |
| P4-10 Live acceptance and README | 8 |
| P4-11 Golden datasets and equivalence tests | 4 D10 |
| P4-12 Risk and replacement order | 4 D11 |
| P4-13 Spike: real legacy outputs under GnuCOBOL | 4 D12 |
