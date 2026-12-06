# Reframe: how it works

Reframe turns a legacy codebase into reviewed requirements, business rules and a design to build from. It is open source (MIT), runs on your machine as one command line, `reframe`, and leaves the legacy source as it found it. Version 1.1 takes any codebase Claude's code-modernization plugin reads: mainframe COBOL, CICS and JCL as before, and now Java, .NET and PHP.

This page explains each step: what starts it, what happens, how, and what you get. Each step ends with what happened in a real run on IBM's public [Bank-of-Z](https://github.com/IBM/Bank-of-Z) sample (COBOL, CICS, IMS and DB2 with a web front end: 194 files, about 44,000 lines), run with both tools. The commands and options are in [cli.md](cli.md), and the short version is [how-to-run.md](how-to-run.md).

## The idea

Two machines reading the same code disagree, and both can be wrong. Reframe does not pick one: it checks each business rule against the code itself, with evidence it can verify, and shows a person only what needs a person. Everything it says cites `file:line`, and Reframe checks that the line exists and says what is claimed before it keeps the claim. What it cannot settle it says, as a question or an open item, never a guess.

## The steps at a glance

![How a Reframe run works](images/reframe.svg)

| Step | Who starts it | What you get | Bank-of-Z: time | Bank-of-Z: Claude, at API prices |
|---|---|---|---|---|
| 1. Start the run | you: `reframe run` | checks, a snapshot of the source, the AWS resources | 10 minutes | none |
| 2. AWS Transform's assessment (pipeline 1) | the run, in the background | AWS Transform's business functions, rules and requirements, and its business review page | 44 minutes | none (AWS bills its own service) |
| 3. Claude's assessment (pipeline 2) | the run, alongside step 2 | Claude's inventory, map, rules and requirements, its graph, and its business review page | 2 hours 23 minutes of work, stopped once by Claude's usage limit | about $77 |
| 4. The comparison | the run, when both are done | one page that puts the two tools' rules side by side | 10 minutes | included in step 3 |
| 5. Review | people, on the pages | marks (*Agree*, *Needs change*, *Question*) downloaded as files | as long as reviewers take | none |
| 6. The reconciliation (pipeline 3) | you: `reframe reconcile` | recommended rules and requirements checked against the code, possible defects, one SME list, sign-offs | 50 minutes | about $70 |
| 7. Remove the AWS resources | you: `reframe teardown`, then `yes` | the run's AWS resources deleted by their IDs | 35 minutes | none |
| 8. The design (pipeline 4) | you: `reframe design` | legacy screens and flow, journeys, modern screens, a prototype, specifications, the AI-DLC package | 23 minutes | about $17 |
| 9. Hand over and share | you: `reframe design --package`, `export`, `publish` | the package in your folder, a backlog import file, a cleaned copy of the reports | seconds | none |

"At API prices" is what the Claude work would cost on an Anthropic API key. On a Claude subscription, the default, it counts against your usage limits instead of being billed.

### What starts on its own, and what you start

`reframe run` starts the two assessments and takes them as far as the comparison (steps 1 to 4). Then it stops, on purpose. The next steps are yours to start:

- **The reconciliation** is a paid step: Reframe first shows its estimate, and stops if it is above your batch limit. It is also built to take people's input: reviewers' marks, SME answers and documents go in, and each later round redoes only what they change. Whether you reconcile at once or after the first reviews is your choice.
- **The design** builds on the reconciliation's results, and on what only your team can give: personas, decisions, a design system, the target stack. It runs when you have given what you want it to use.
- **Teardown** deletes things in your AWS account, so it acts only on the list you consented to with a typed `yes`.

Every long step runs in the background, so the terminal is free. `reframe status` says where each step is and what to do next, and `reframe events --follow` shows each stage as it starts.

## Step by step

### 1. Start the run: `reframe run`

**What happens.** The guided run asks three things: *AWS Transform and Claude, or Claude only?*, where the source is (a folder, a ZIP file, an S3 location or a GitHub URL; an S3 source is read with your AWS profile, and the bucket may be in another account), and a project name. With both tools it also asks for your AWS profile. Then, in the terminal:

1. **Preflight.** Reframe checks your AWS sign-in, Terraform, the source, and that AWS Transform answers. Anything missing is said at once, before anything is made.
2. **The Neptune choice.** AWS Transform writes its knowledge graph to Amazon Neptune. Reframe lists the Neptune clusters already in your account and region, and you choose one, or a new graph for this run. With `--reuse <run>`, the run uses another run's AWS Transform workspace and connector, source bucket, Neptune graph and network instead, and makes only its own job.

Then a background worker takes over:

3. **The snapshot.** Reframe copies the source once and records its SHA-256. Both tools read this same snapshot, so they cannot disagree because they read different code. The original source is never changed.
4. **The stack profile.** Reframe reads the snapshot's languages and names the codebase's family. AWS Transform writes requirements only for mainframe code, so on another stack Reframe stops here, before anything is made in AWS, and says to run Claude only.
5. **The AWS resources.** Terraform creates what the job needs, all tagged with the run: an encrypted bucket for the source, the IAM roles AWS Transform's sandbox and connector use (the sandbox's can read only that bucket), and, with a new graph, the Neptune cluster with its VPC, subnets, security groups, S3 endpoint and graph loader. Reframe records the ID of everything it makes, so teardown can delete it by ID later.

**In the Bank-of-Z run:** preflight and the Neptune choice took 13 seconds; Terraform made 33 resources in 9 minutes, most of it the new Neptune cluster.

### 2. AWS Transform's assessment (pipeline 1)

**What happens.** Reframe uploads the snapshot to the run's bucket, sets up an AWS Transform workspace and connector, and starts an *assess and reimagine* job.

**How.** AWS Transform asks questions as the job goes: which plan, which business functions to cover, where the source is. In autonomous mode (the default) Reframe answers them by fixed rules: the plan *Assess and reimagine*, every business domain, English, and the uploaded snapshot's location. It answers the question shapes recorded from live runs with no model, and records each answer. A question it has not seen goes to a checked Claude step that may pick only one of a few safe replies (including "all of them", which Reframe writes from AWS's own list), which Reframe checks and records; anything that would cancel or leave part of the source out waits for you, and a safe reply the step was not sure of waits as option 1 of `reframe answer`, so `reframe answer 1` sends it. The job's 10-hour limit counts only AWS's working time, never time a question waits for you. In interactive mode each question waits for you (`reframe answer`). `reframe status` lists AWS's own plan steps as the job goes (Kickoff, Analyze code, Analyze data, Discover business functions, Discover data paths, Extract business logic, Generate requirements and Reimagine on CardDemo). When the job is done, Reframe downloads its results and builds AWS Transform's business review page.

**What you get.** AWS Transform's business functions grouped in domains, each with its business rules, requirements and open questions, on one review page: `reframe report --open`.

**In the Bank-of-Z run:** the job ran for 34 minutes, and pipeline 1 was done 44 minutes after the start. AWS Transform found 12 business functions in 5 domains (one of them for programs it placed in no domain) and wrote 679 requirements.

**In the CardDemo run with `--reuse` (2 December 2026):** the run reused the workspace, connector, bucket, Neptune graph and network of a CardDemo run from the day before, so Terraform made nothing for the project and the job started about 80 seconds after the run. AWS Transform accepted a second job on the shared connector and kept its results apart: 12 business functions, 1,400 requirements and 877 business rules, against 15 functions and 868 rules for the earlier job on the same code. Its teardown took 2 minutes and left the other run's resources as they were.

### 3. Claude's assessment (pipeline 2)

**What happens.** As soon as the run's AWS resources exist, a second worker starts Claude Code with Anthropic's code-modernization plugin, alongside AWS Transform. (On a Claude-only run, this is the whole assessment, and no AWS resources are made.)

**How.** Reframe drives the plugin in steps. Each step is one headless Claude Code session in a workspace that holds a copy of the snapshot, and each step's result is checked and recorded before the next starts:

1. **Preflight.** Claude's sign-in is checked, and the plugin's own questions about the system are answered.
2. **Assess.** An inventory of the code, and a risk assessment.
3. **Map.** The dependency map: programs, transactions, screens, jobs, data stores and how they connect.
4. **The estimate.** Reframe sizes rule extraction: how many shards (parts of the code), how many agents, tokens and minutes. If the upper estimate is above your agent limit (600 by default), it asks you first.
5. **Rule extraction.** The plugin's agents read every shard and write business rules as Given/When/Then cards, each citing the code. Reframe checks that every shard and every phase came back. A shard that is missing is run again; a phase that did not finish is finished in the same session.
6. **The source is unchanged.** Reframe checks the workspace's files against the snapshot's SHA-256. If any file changed during the plugin's steps, its results are not used.
7. **Requirements.** Reframe writes Claude's requirements from Claude's rules, one checked Claude step per domain, each requirement citing the rules it rests on.
8. **The graph.** Claude's map and rules go into the same Neptune cluster as AWS Transform's, in Claude's own named graph, so the two never mix.
9. **The report.** Claude's business review page: `reframe report --open` on a Claude-only run.

**When Claude's usage limit is reached** (a subscription allows so much use in five hours), the step stops cleanly and the run says so. When the limit resets, `reframe resume` carries on: finished steps are skipped, and the step that stopped picks up its own session, so nothing is done twice.

**In the Bank-of-Z run:** preflight took 3 minutes, assess 15 and map 15. Rule extraction was sized at 51 shards, 510 to 765 agents. It ran for 63 minutes, until Claude's five-hour usage limit stopped it. After the reset, `reframe resume` took it up again. Every shard was done, but 79 of the plugin's 529 agents had been refused at the limit, so 37 of the highest-priority rules missed the plugin's two-judge check, and its data-object catalog was empty. The Reframe that ran accepted that; it now finishes both before it goes on (MP-06). Then requirements took 14 minutes and the graph 21. Claude found 299 rules in 9 domains, and 20 screens, 54 entry points, 9 batch jobs and 24 data stores. Claude's map also read the web front end and its API pages, not only the mainframe code.

### 4. The comparison

**What happens.** When both assessments are done, Claude's worker pairs the two tools' rules and builds the comparison page.

**How.** Rules that say the same thing in the two tools are paired by a checked Claude step, in a few batches. The page shows, function by function, what both tools found, what only one found, and where they differ. AWS Transform's review page gains links to Claude's and to the comparison.

**What you get.** `reframe compare --open`. Here the run's background work ends; `reframe status` says the next step is the reconciliation.

**In the Bank-of-Z run:** the pairing took 10 minutes and found 429 pairs. The whole run, both assessments and the comparison, was done 6 hours after the start, about 3½ of them stopped at the usage limit.

### 5. Review

**What happens.** People read the review pages and mark what they see. This can happen before the reconciliation, after it, or both.

**How.** The review pages are single HTML files that open in a browser and need no server. Every program and citation on them opens that file's own page under **Source code**: the file in full, the rules that cite it marked on their lines, how much of a program the rules explain, and what it connects to, from Reframe's readers and AWS Transform's own analysis ([the code behind the review](code-pages.md)). Reviewers mark each requirement, rule or open question *Agree*, *Needs change* or *Question*, with a comment, and download their marks. The downloads go in `inputs/reconcile/` of the run's folder. How the marks are kept and read back is under [Reviews](#reviews-where-a-reviewers-marks-live-and-how-they-come-back) below.

**In the Bank-of-Z run:** the first reconciliation round ran without reviews, to see what Reframe settles on its own.

### 6. The reconciliation (pipeline 3): `reframe reconcile`

**What happens.** Every rule the two assessments do not agree on is decided against the source code. (On a Claude-only run, every Claude rule is.)

**How.**

1. **Inputs.** Reframe gathers both tools' rules, the comparison's pairs, both tools' open questions, and whatever is in `inputs/reconcile/`: review downloads, SME answers, documents.
2. **Agreed rules.** Pairs where both tools say the same thing are agreed, with no model step.
3. **The estimate.** The rest are grouped into units (a pair or group of rules about the same behaviour, or one tool's rule on its own) and batches. Reframe shows the time and cost, and stops if the batches are above your limit (120 by default): `reframe reconcile --max-batches <n>` goes ahead.
4. **Decisions against the code.** Four batches at a time, Claude reads the cited code in the snapshot and decides each unit: *merged* (made into the rules the code supports), one tool right, *rewritten* (both partly wrong), *kept* (a one-sided rule the code supports), *rejected* (the code does not support it) or *needs SME* (the code cannot settle it). Where the code does not do what a rule says, it records a possible defect. Every decision must cite real lines; Reframe checks them, and an answer that fails is asked again with the reasons, then kept open as a question.
5. **The SME list.** Both tools' open questions and the reconciliation's own become one list, with duplicates merged, as a CSV to answer.
6. **The recommended requirements.** One checked step per business function writes the requirements from the recommended rules only, each citing the rules it rests on.
7. **The reconciliation page:** `reframe reconcile --open`. Reviewers can sign off each business function there.

**Later rounds.** Put answered SME questions, more review downloads and sign-offs in `inputs/reconcile/`, and run `reframe reconcile` again. Only the units they bear on are decided again; the rest are kept.

**In the Bank-of-Z run:** 862 rules went in from the two tools, and 33 were agreed by both. The estimate was 87 batches, 22 to 66 minutes and $44 to $100; it ran in 50 minutes for about $70. Of the 403 units, Claude kept 284, merged 99, rewrote 6 and rejected 11, and left 3 for an SME. It flagged 180 possible defects, and wrote 780 recommended requirements citing 940 of the 941 recommended rules. The SME list has 211 questions, from 250 before duplicates were merged.

### 7. Remove the AWS resources: `reframe teardown`

**What happens.** Everything the run made in AWS is deleted. The reconciliation and the design need no AWS resources, so you can tear down as soon as both assessments are done.

**How.** Reframe builds the list from its own records only (its receipts and Terraform's state, never names or guesses) and shows it all at once: the AWS Transform job, workspace and connector, and every Terraform resource. An existing Neptune cluster you chose is never on the list. It deletes only after you type `yes`, and only if the resources are still exactly the ones you consented to. The deleting runs in the background, so the terminal is free; `reframe status` shows its last step. Then it deletes in order: the AWS Transform job, workspace and connector; the graph loader, then a wait while AWS releases the loader's network interfaces; any network interface AWS Transform left in the run's VPC; and the rest of Terraform's resources. At the end it checks AWS again and says if anything is left. A Claude-only run made nothing in AWS, so it has nothing to remove. A run made with `--reuse` removes only its own job, Claude's named graph and loader, its own objects in the shared bucket and its state bucket; the run it reused cannot be torn down before it.

**In the Bank-of-Z run:** teardown ran alongside the reconciliation and took 35 minutes, 32 minutes of it waiting for AWS to release the graph loader's network interfaces. Everything was deleted except the AWS Transform connector: AWS refused that one call for the account, so the connector is left, with its IAM role deleted so it can reach nothing.

### 8. The design (pipeline 4): `reframe design`

**What happens.** From the reconciled results, Reframe designs the modern application, in rounds.

**How.** A round runs these stages in order. The stages marked *no model* read the code or the earlier stages' results by rule, with no Claude step:

1. **Legacy screens and flow** *(no model wherever a pattern settles it)*. Screens and how they connect, read from the code: BMS maps and CICS transfers on a mainframe; views, routes, links, forms, redirects, includes and layouts on Java, .NET and PHP. A checked Claude step reads the rest. A codebase without screens (batch jobs, services, libraries) gets its specifications without them.
2. **Journeys.** One Claude step per domain writes the users' journeys through the system.
3. **Modern screens.** One Claude step per domain designs the modern screens, with every legacy screen, field and action mapped to what replaces it (kept, merged, split or dropped), and why.
4. **The prototype** *(no model)*. A clickable prototype of the modern screens, beside the legacy ones.
5. **Specifications.** One for each capability: requirements, rules, acceptance criteria, decision tables with their gaps, data contracts (from copybooks, SQL DDL or entity classes), and how it runs: online, a scheduled job, a service or a library. A capability is *final* when its business function is signed off on the reconciliation page, *draft* until then.
6. **Golden datasets** *(no model)*. The cases the new system must answer as the legacy one does, with `compare.py`, which tells a business difference from a formatting one.
7. **An order of replacement** *(no model)*. Read-only capabilities first, then updates, then money, security and audit, with the reason for each.
8. **The design page and the package** *(no model)*. The AI-DLC package, in Kiro, Claude Code and Spec Kit forms. Every ID is traced back to the legacy source. `[FILL IN: ...]` marks what only your team can decide (versions, hosting, house conventions), and `START-HERE.md` takes an engineer from copy to build.

**Later rounds.** Put personas, decisions, a design system, a style reference or the prototype's review downloads in `inputs/design/`, sign off functions on the reconciliation page, or give a target stack (`reframe design --stack "<front end>; <back end>; <data>"`). Then run `reframe design` again. Only the parts they touch are redone, and `design/changes-<round>.md` says what changed and why. `reframe design --plan` says what a round would redo, with no Claude step. Reframe never chooses a stack for you.

**In the Bank-of-Z run:** the first round took 23 minutes for about $17, with no context folder:

- 10 legacy screens (BMS maps) with 370 fields, connected by 43 links, 35 transactions and 16 returns;
- 13 journeys in 3 domains;
- 11 modern screens, mapping 238 legacy fields and actions (82 kept, 97 merged, 12 split, 47 dropped);
- 115 capabilities: 24 online, 46 scheduled jobs and 45 services, all *draft* since no function was signed off yet;
- 1,110 acceptance criteria, 28 data contracts, 83 decision tables with 77 gaps, and about 1,200 golden cases;
- an order of replacement in 3 waves.

The design reads the mainframe's BMS screens. Bank-of-Z's web front end and API pages are not yet read by the design, although Claude's assessment read them in step 3. Every failure in the run, and what was fixed, is in [bank-of-z.md](bank-of-z.md).

### 9. Hand over and share

- **The package.** `reframe design --package <folder>` copies the package, cleaned, into an empty folder. Fill in what only your team can give, then `reframe design --check <folder>` says what is left.
- **The backlog.** `reframe export --to jira` or `--to azure-devops` writes the design's capabilities and tasks as an import file, with acceptance criteria. `reframe export --to xlsx` writes the reconciled results as one Excel workbook.
- **The reports.** `reframe publish` makes a cleaned copy of every report, the design and the package, with account details and keys removed. You can send it, put it with the whole run in a private Reframe bucket in your AWS account, or publish it on GitHub Pages after a typed yes.

## When a step stops

A step can stop part-way: Claude's usage limit, an expired AWS sign-in, an estimate above your limit, or a question that waits for you. It stops cleanly and says why, and `reframe status` shows what to do:

| Why it stopped | What to do |
|---|---|
| Claude's usage limit | nothing: the run tries again every 30 minutes for up to 6 hours, and continues; after that, `reframe resume` |
| The AWS sign-in expired, or AWS Transform's connection could not be set up | `aws sso login` if the sign-in expired, then `reframe resume` (or `reframe teardown` again, for teardown). AWS's job goes on meanwhile |
| The estimate is above the limit | read the estimate, then go ahead with a higher limit (`--max-agents`, `--max-batches`) |
| A question waits for you | `reframe answer` |

Every step is safe to run again: what has a receipt is skipped, so a resumed run never repeats finished work or pays for it twice.

## Traceability: from a line of legacy code to a test

Every item carries an ID, and every ID leads back to the code:

| Item | ID | Leads back to |
|---|---|---|
| Business function | `CB` (a short code per function) | its domain and the reconciled function |
| Business rule | `CB-BR-004` | the files and lines it was checked against (`ItemMapper.xml:47-74`), and the reconciliation's decision |
| Requirement | `CB-REQ-F-003` | the rules it rests on |
| Capability | `CB-C03` | its requirements, rules, screens and data contracts |
| Acceptance criterion | `CB-C03-AC-02` | its requirement and rule |
| Task | `CB-C03-T2` | the requirement, rule and criterion IDs it implements, and its role |
| Golden case | `CB-C03-GD-05` | its rule, the worked example or table row, and the legacy lines |
| Modern screen | `S-CART` | the legacy screens it replaces, field by field |

- `traceability.md` in every form of the package lists each ID with its run key (the reconciliation's own key), its rules, criteria and tasks, and each rule's evidence lines.
- The IDs are kept from one design round to the next (`design/package-ids.json`), so a new round never renumbers what a team is already building.
- The package's conventions ask the build to name each requirement and rule ID where it is implemented, and each criterion's ID in its test. A test result or a golden-case difference therefore leads back, through the IDs, to the legacy line it came from.
- `CHANGES.md` says, by ID, what a new version of the package changed.

## Reviews: where a reviewer's marks live, and how they come back

The review pages are single HTML files that need no server: the business reviews, the reconciliation page, the comparison and the clickable prototype.

1. **Marking.** On each requirement, rule, open question or screen, a reviewer marks *Agree*, *Needs change* or *Question*, with a comment. On the reconciliation page they can also sign off a whole business function.
2. **Kept in the browser.** Marks are saved as the reviewer goes, in that browser's own storage. They are kept apart for each project, run and source snapshot, so two pages never mix. Close the file and open it again in the same browser, and the marks are still there. Another browser or computer starts empty, and so does a browser whose site data was cleared. The browser is a convenience, not the record.
3. **The record is the download.** *Your review* downloads the marks as JSON (format `reframe-review/1`: reviewer, run, source, and every mark with its key, status, comment and time) or as CSV. The SME list downloads as a CSV for answers.
4. **Back into Reframe.** Put the downloads, answered questions and any documents in the run's `inputs/reconcile/` (or a folder given with `--context`):
   - `reframe review --context <folder>` shows each reviewer's coverage and sign-offs, and where two reviewers disagree. It runs nothing.
   - `reframe reconcile` reads them all. *Needs change* and *Question* outrank *Agree*, and every comment keeps its reviewer's name. A rule someone agreed is kept, with who agreed. A signed-off function's capabilities become *final* in the next design. Only what the input touches is redone.
   - `reframe design` does the same with the prototype's marks in `inputs/design/`, and with personas, decisions and a design system.
5. **What the next page shows.** The regenerated page shows the last round's decisions from the run's own files, not from the browser: who agreed, what was signed off, and what is still open.

Downloads made from a published copy name items by cleaned keys; Reframe reads them back with the run's own keys.

## How a run goes, in commands

```
reframe run                                   # steps 1 to 4, guided; or: reframe run --tools claude --source <folder>
reframe run --source <url> --reuse <run>      # the same, in another run's AWS resources
reframe status                                # where it is and what to do next
reframe resume                                # after an expired sign-in, or a usage limit that lasted over 6 hours
reframe report --open                         # the business reviews (and reframe compare --open)
reframe reconcile                             # step 6; reframe reconcile --open for the result
reframe teardown                              # step 7, with both tools
reframe design --stack "React; Java 21 with Spring Boot; PostgreSQL"   # step 8
reframe design --package ~/handover/<project> # step 9
reframe export --to jira
```

Runs live in `.reframe/<project>/<run>/` of the folder you run from. Claude signs in with your subscription, an Anthropic API key, or Amazon Bedrock.

## What it is careful about

- An estimate before every paid step, and a stop at a limit you set.
- The source is read-only; both tools read one snapshot, checked by its SHA-256.
- No secrets are written; a published copy is cleaned and checked first.
- AWS resources are made only for a mainframe run with both tools, and removed by their recorded IDs, never by name, after a typed yes.
- Nothing is guessed: what is not settled is shown as a question, a draft or an open item.

## How far it is proven

- **Mainframe:** end to end on AWS CardDemo with both tools, with an audited accuracy of 91% of sampled rules, and a public example of its output. End to end through the design on IBM's Bank-of-Z with both tools, as above. Both assessments of CardDemo again on 2 December 2026, in a run that reused another run's AWS resources (`--reuse`).
- **Java, .NET and PHP:** offline on test fixtures; Java and .NET live, Claude only, on JPetStore 6 and eShopModernizing (the 1.1 acceptance runs).
