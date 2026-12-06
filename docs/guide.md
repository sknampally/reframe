# The Reframe guide

Everything about running Reframe, step by step. Start with [How to run Reframe](how-to-run.md) for one page from install to handover; every command and option is in [cli.md](cli.md).

- [The home screen](#the-home-screen)
- [Run an assessment: the guided way](#run-an-assessment-the-guided-way)
- [Bringing source from a mainframe](#bringing-source-from-a-mainframe)
- [What Reframe reads for each stack](#what-reframe-reads-for-each-stack)
- [Claude only, with no AWS](#claude-only-with-no-aws)
- [If a run stops](#if-a-run-stops)
- [Results](#results)
- [Reviewing the results with the business](#reviewing-the-results-with-the-business)
- [Removing the AWS resources](#removing-the-aws-resources)
- [The Claude assessment and the comparison](#the-claude-assessment-and-the-comparison)
- [The reconciliation](#the-reconciliation)
- [The design](#the-design)
- [Sharing the reports](#sharing-the-reports)
- [Code layout](#code-layout)

## The home screen

```bash
reframe
```

`reframe` on its own shows your runs (status, stage, Claude's status, the reconciliation's status, when each started, and whether its AWS resources are still in place), the suggested next step, and a numbered menu:

![The reframe home screen: the runs table, the suggested next step and the numbered menu](images/cli-home.svg)

An action on a run asks which run, with the latest as the default. After each action the home screen comes back; 0 or Ctrl+D leaves it, and Ctrl+C cancels an action. `reframe --help`, and `--help` after any command, shows the commands or options as a table with examples.

### All the commands

| Command | What it does |
|---|---|
| `reframe` | The home screen above |
| `reframe run` | Start an assessment: guided with no options, or straight away with `--source` |
| `reframe setup` | Check and set up the prerequisites and the AWS sign-in, without starting a run |
| `reframe status` | The run's stage, the job's plan steps, any waiting question and the next step |
| `reframe events [--follow]` | The run's event log |
| `reframe answer` | Show AWS's waiting question, or answer it |
| `reframe resume` | Continue a run that stopped, whichever part stopped; nothing with a receipt is repeated |
| `reframe report [--open]` | Build AWS Transform's business review again |
| `reframe claude` | The Claude assessment: the same snapshot, assessed with Claude |
| `reframe reconcile [--context <folder>] [--open]` | The reconciliation: one recommended set from both assessments, decided against the source code |
| `reframe review --context <folder>` | Each reviewer's coverage, sign-offs and disagreements in a folder of review downloads |
| `reframe export --to xlsx [--out <file or folder>] [--open]` | The reconciled results as one Excel workbook, with the reviewers' marks |
| `reframe design [--context <folder>] [--stack "<stack>"] [--plan] [--open]` | The design: screens, journeys, the prototype, final specifications and the AI-DLC package; a round redoes only what new context touches |
| `reframe design --package <folder> \| --check <copy>` | Copy the package, cleaned, into an empty folder; list the placeholders left in a copy |
| `reframe compare [--open]` | Build the comparison page again |
| `reframe publish --to <folder or aws>` | A copy of the reports, cleaned of your account's identifiers |
| `reframe reports [open \| download <project> \| teardown]` | The reports published to your AWS account: list, open or save one by project, or remove the bucket |
| `reframe teardown` | List the run's AWS resources, ask for your consent, then remove them |

Every option and example, with the full `reframe --help` screen, is in [docs/cli.md](cli.md).

## Run an assessment: the guided way

```bash
reframe run
```

Reframe guides you through five steps and checks each answer before going on:

1. **Prerequisites.** A table of what a run needs and what this computer has: Git, the AWS CLI v2, uv, Terraform 1.10 or later and the AWS Transform MCP server (Claude Code is listed as optional, for the Claude assessment). For anything missing it shows the install command for your operating system and offers to run it; nothing is installed without your yes. Reframe installs Terraform itself: the pinned HashiCorp release, checked against HashiCorp's SHA-256 sums, kept in `~/.reframe/tools` and used from there, so your PATH, your shell files and any older Terraform stay as they are.
2. **AWS sign-in.** Choose one of your AWS CLI profiles and the region. If the profile is not signed in, Reframe offers to run `aws sso login` for you; you sign in in your browser, and Reframe never sees your credentials. With no profiles, it offers `aws configure sso`.
3. **Source.** A GitHub or Git URL (checked with Git, and optionally a branch, tag or commit), a local folder, a local ZIP file, or an S3 location: `s3://<bucket>/<key>.zip`, or `s3://<bucket>/<prefix>/` for a folder of files. An S3 source is read with your AWS profile, so it must be able to read that bucket (it may be in another account); Reframe never writes to it. A Claude-only run from S3 needs `--profile` too, and still makes no AWS resources.
4. **Choices.** Autonomous or interactive (see below), the project name (a short label such as `carddemo`: it names the run's folder, `.reframe/<project>/<run>/` in your workspace, and starts the name of every AWS resource the run creates, `reframe-<project>-<run>`), a new Neptune graph or an existing cluster, and whether to assess the same snapshot with Claude as well (the Claude assessment; see below), with how Claude signs in and the agent limit for rule extraction.
5. **Summary.** What will be created, then one yes to start. The run continues in the background.

Your profile, region and tool paths are saved in `~/.reframe/config.json` as the next run's defaults. To check the prerequisites and sign in without starting a run:

```bash
reframe setup
```

### Follow the run

```bash
reframe status
```

```bash
reframe events --follow
```

`reframe status` shows the stage, the AWS Transform job's plan steps, any question waiting for you and what to do next. Every command acts on your latest run; add `--run <run id>` for another one. The run ID is printed when the run starts: six hexadecimal characters, such as `fa69d0`, which also name the run's folder, `.reframe/<project>/<run id>/`, and end the name of every AWS resource the run creates. `ls .reframe/*/` lists your runs.

Right after `reframe resume`, `reframe status` can still show the job's last state from before the stop, until the worker's next read of the job a few seconds later.

Open the report when the run is done:

```bash
reframe report --open
```

### Run without questions

When the prerequisites are set up (for example after `reframe setup`, or on a build machine), give the source and Reframe asks nothing. It runs both assessments, as the guided run does by default; add `--tools aws` for AWS Transform alone, or `--tools claude` for Claude alone. The profile and region default to the ones you saved:

```bash
reframe run --source https://github.com/aws-samples/aws-mainframe-modernization-carddemo
```

```bash
reframe run --source ~/code/my-mainframe-app --profile my-profile --mode interactive
```

```bash
reframe run --source ~/Downloads/my-mainframe-app.zip --project my-app
```

Add `--ref <branch, tag or commit>` for a Git source, `--region` for another region, `--graph new|existing|<cluster name>` for the Neptune choice, and `--terraform /path/to/terraform` (or `REFRAME_TERRAFORM`) for a Terraform of your own.

### Autonomous or interactive

Autonomous is the default: Reframe answers AWS on your behalf and writes each answer and its reason to the run's `decisions.json`. It chooses "Assess and reimagine", gives the uploaded source's location, and selects every business domain plus the unassigned programs, so the whole source is assessed.

AWS Transform's chat is an AI agent and words its questions differently from run to run. Reframe answers the shapes it has recorded with no model. A question it has not seen goes to a checked Claude step (P1-29), which may only confirm and proceed, ask for the status, resend the run's own selection, or pick one of AWS's own listed options that keeps the whole source. When AWS asks which of several readings or parts to include, it can answer "all of them", which Reframe writes from AWS's own list, so it can only include, never narrow. If any part of AWS's question speaks of cancelling, stopping or leaving something out, only the status reply goes; anything else waits for you. When the step is not sure but its reply passes every check, `reframe answer` offers it as option 1 ("Send Claude's suggestion: ..."), so `reframe answer 1` sends it. Reframe checks that reply before sending it, records it in `decisions.json`, and `reframe status` shows the last one. Anything that would cancel, reselect or leave part of the source out, or that the step is not sure of, still waits for you, with the step's reason.

To make the choices yourself, add `--mode interactive`:

```bash
reframe run --source ~/code/my-mainframe-app --profile my-profile --mode interactive
```

When AWS asks something, `reframe status` says so. See the question and its numbered options:

```bash
reframe answer
```

Answer with the option numbers (several for the catalog, such as `reframe answer 2 3`), or in your own words:

```bash
reframe answer 1
```

```bash
reframe answer --text "Reimagine business domain \"Payments\""
```

The worker sends your answer within a minute. In autonomous mode, a question that neither a recorded shape nor the checked Claude step answers also waits for `reframe answer`. `reframe status` shows it as "Fallback did not answer", with the step's reason. When AWS's message only reports progress and asks nothing, the step leaves it, and the job goes on.

### AWS Transform's plan: assess and reimagine

`--aws-plan` names the plan AWS Transform runs. The default, `assess-and-reimagine`, is AWS's "Assess and reimagine": it assesses the source, then writes AWS's requirements and business rules for every business function. It is recorded in the run, and autonomous mode chooses it when AWS asks. `reframe status` lists AWS's own plan steps as the job goes. On CardDemo (2 December 2026) AWS ran nine: Kickoff, Analyze code, Analyze data, Discover business functions (twice), Discover data paths, Extract business logic, Generate requirements and Reimagine. AWS adds steps to its plan as the job goes, so the list grows while it runs.

`--aws-plan assess`, an assessment alone that stops before AWS's requirements and rules, is not available yet, and is refused before anything is made. AWS's opening menu lists "Assess and reimagine", "Reimagine" and a custom plan built from its capabilities, but no assessment alone that Reframe has recorded. A spike records what AWS offers first (P1-30).

### Neptune: a new graph or an existing cluster

By default each run creates its own Neptune Serverless graph in a private network with no internet access. It bills until you run `reframe teardown`.

To use another run's AWS resources instead of making new ones, pass `--reuse <run>`. The run reuses that run's AWS Transform workspace and connector, its source bucket, Neptune graph and network, so it does not wait for a new graph or use another VPC. It makes only its own AWS Transform job; its source goes into the shared bucket under a key of its own, and AWS writes its job's results under the job's own prefix. (AWS Transform allows one reimagine connector per workspace, and a connector names one bucket, so the bucket is shared too.) Claude's graph goes into a named graph of its own in the shared Neptune graph. Its teardown deletes only its job, Claude's named graph and graph loader, its own objects in that bucket and its own Terraform state bucket. The other run cannot be torn down while a run still reuses its resources; tear that run down first.

```bash
reframe run --source https://github.com/aws-samples/aws-mainframe-modernization-carddemo --reuse 0bd843
```

```bash
reframe teardown --run fa69d0   # the run that reuses, first
```

```bash
reframe teardown --run 0bd843   # then the run that made the shared resources
```

The other run must have made its graph, bucket and connector, must not be torn down or reuse a third run itself, and must be in the same account and region, with its graph available and its workspace there; Reframe checks all of this before anything is made, and that its connector is active before the job. A reusing run makes no AWS Transform workspace of its own: its job is in the other run's workspace, named `reframe-<project>-<run>` after that run. Reframe reaches AWS Transform with your AWS profile's credentials, so look for the workspace in that account and region, signed in as the same role.

To use a Neptune cluster you already have, pass `--graph existing` to choose from a list, or `--graph <cluster name>`. With no `--graph`, interactive mode lists the clusters in the region and asks. Reframe uses an existing cluster as it is and never changes or deletes it. It offers one only if it meets every need: available with an instance, Serverless, engine 1.4.5.1 or later, IAM authentication, encryption, subnets in two availability zones with an S3 gateway endpoint, a security group pair, and a bulk-loader role that can read the run's source bucket. For each cluster it rejects, it says why.

## Bringing source from a mainframe

A Git repository of the application, like CardDemo's, is the easiest source. Code taken from a mainframe usually comes as AWS Transform documents its source package, in [the AWS Transform user guide's page on mainframe source artifacts](https://docs.aws.amazon.com/transform/latest/userguide/transform-app-mainframe-source-artifacts.html). Reframe reads that package as it is: give `--source` the folder or the ZIP file.

**The package.**
- Put one folder per artifact type, for example `cobol/`, `jcl/`, `copybooks/`, `db2/`, `ims/`, `cics/` and `ca7/`. The names are AWS's examples; Reframe does not need them.
- Use AWS Transform's extensions, in any case: `.cbl` (or `.cob`, `.cobol`), `.cpy`, `.bms`, `.jcl`, `.prc`, `.pl1`, `.asm`, `.csd`, `.dbd`, `.psb`, `.sql` and the others on AWS's page. A member downloaded with no extension, or as `.txt`, is classed by its content, as AWS Transform classes it.
- Keep every file in one encoding. Files transferred in text mode arrive in ASCII or UTF-8. AWS Transform asks for one encoding across the files, or its documentation can have empty sections.

**The system extracts** come from the running system, not the source library. AWS's page gives the job for each. Each is optional, and Reframe reports which are there:
- the catalog listing, from IDCAMS `LISTCAT`;
- the CICS definitions, from `DFHCSDUP` `EXTRACT`, as a `.csd` file. The design's flow reads its `DEFINE TRANSACTION` statements, and also IBM's CICS resource-builder YAML (`resourceDefinitions`), where a codebase keeps its definitions that way;
- the IMS definitions, as IMS Stage 1 from `DFSURDD0`, `.ims`;
- the CA-7 job reports, from `LJOB`, `.ca7`.

**SMF data** goes in its own folder in S3, not with the source. AWS Transform uses it for its activity analysis, which Reframe does not run, so leave it out of what you give `--source`.

**The package check.** After the snapshot, and before anything is uploaded, Reframe writes `package-check.json` in the run folder. It changes nothing in the source. `reframe status` shows it, and the reviews show it at the foot of the overview. It lists:
- the files whose extension AWS Transform's table does not name, and those among them that look like mainframe source all the same, for example JCL kept as a template;
- the files whose content is not what their extension says, with what AWS Transform will take them as. IMS DBD and PSB macros kept as `.asm` are taken as Assembler;
- the files that are not text, and the encodings of the source files;
- which system extracts are present.

Where the check finds something, fix the package and start a new run, or go ahead knowing what AWS Transform will leave out.

## What Reframe reads for each stack

After the snapshot, Reframe works out what the codebase is, with no model, and records it in `stack-profile.json` in the run folder:
- its languages, by file and by line;
- its family: the one that carries more than half the lines;
- what it has, with the files that show it: screens, routes, jobs and data.

`reframe status` shows it, and so do the reviews. `reframe run --legacy <family>` overrides the family. For a local source, the guided run shows the profile before it starts, and asks only when no family carries most of the code.

### Mainframe

As in the rest of this guide:
- Both assessments, AWS Transform's and Claude's, reconciled.
- The exact readers, with no model: BMS maps for the screens, CICS transfers and definitions for the flow (a CSD extract or IBM's resource-builder YAML), and copybooks for the data contracts.
- The prompts speak of COBOL, PERFORM, CALL and copybooks.

### Java, .NET, web scripts and the rest

AWS Transform writes requirements only for mainframe code. So these runs are Claude only (`reframe run --tools claude`): Reframe refuses `--tools both` or `aws` before it creates anything, and the guided run does not offer AWS Transform.

- **Programs** are source files, named by their path, so two `OrderService.java` files in different folders stay apart.
- **The reconciliation** speaks of the stack's languages, and of following a call, an include, an import or an inherited method. Every cited line is still checked against the snapshot.
- **Screens:** the general reader reads the views, pages and forms the profile found. A Claude step lists each screen's fields and actions; Reframe checks every line it cites, asks again once with the reasons, and otherwise keeps the screen with no fields.
- **Flow:** links are read from patterns with no model: an href, a form's action, a redirect, Spring and JAX-RS route annotations, Stripes' `@UrlBinding`, the ASP.NET MVC conventions, and a script page's own path. A checked Claude step settles the rest; what fails twice stays open, on the flow page.
- **Data contracts:** `CREATE TABLE` in SQL DDL, read with no model. Entity classes (JPA, Entity Framework) by a checked Claude step.
- **Runs as:** online when the rules are in code behind a screen; a scheduled job when a job definition (cron, Quartz, Spring Batch, `@Scheduled`, Windows tasks) runs them; a service when only routes reach them; a library otherwise.
- **Legacy screens** are shown as their fields and actions, citing the view's lines. The old page is not drawn.

### A codebase with no screens

A batch system, a service or a library gets its final specifications, golden datasets, package and backlog. The journeys, modern screens and prototype are left out, and the design page says why.

## Claude only, with no AWS

No AWS account, or no AWS Transform? Run Reframe with Claude only ([release 1.0](release-1.md), section 2). It needs Git, [Claude Code](https://docs.anthropic.com/en/docs/claude-code) signed in, and the code-modernization plugin, which Reframe fetches itself. Claude signs in with your Claude subscription (the default), an Anthropic API key (`--auth api-key`, with `ANTHROPIC_API_KEY` set), or Amazon Bedrock (`--auth bedrock --profile <profile> --region <region>`, the profile used for Bedrock only, or `AWS_BEARER_TOKEN_BEDROCK`).

```bash
reframe setup --tools claude
```

```bash
reframe run --tools claude --source https://github.com/aws-samples/aws-mainframe-modernization-carddemo
```

The guided `reframe run` asks the same thing first: *AWS Transform and Claude, or Claude only?* A Claude-only run:

- takes the snapshot into the run folder and creates nothing outside your computer, so there is nothing to tear down;
- runs the Claude assessment (the plugin's steps, then Reframe's requirements) and builds Claude's business review; Claude's graph stays a file, `outputs/claude/graph.nq`, since there is no Neptune;
- reconciles by checking **every** Claude rule against the source code (kept, rejected or sent to an SME), in Claude's own domains and functions, because there is no second tool to agree with; on CardDemo that is about 35 batches, $15 to $40 at API prices;
- then designs and publishes exactly as a run with both tools does.

`reframe compare` says there is nothing to compare, and `reframe teardown` that there is nothing to remove.

## If a run stops

`reframe status` names what happened and the next step. The usual cases:

| Status | What to do |
|---|---|
| `WAITING_SIGNIN` | Your AWS sign-in expired, or AWS Transform's connection could not be set up ("NOT_CONFIGURED: Not connected to AWS Transform"). Run `aws sso login --profile my-profile` if the sign-in has expired, then `reframe resume`; it checks the sign-in first. |
| `WAITING_HUMAN` | AWS is waiting for an answer: run `reframe answer`, then answer it. |
| `UNCERTAIN` | A change was sent but its result is unknown. `reframe resume` checks AWS's state before doing anything again. |
| `FAILED` or `REFUSED` | Read the message and `worker.log` in the run folder, fix what it says, then `reframe resume`. |

`reframe resume` continues from where the run stopped. Nothing with a receipt is done again. While the run waits, AWS Transform's job goes on in AWS, so a resumed run may find it already done and go straight to its results.

Claude's usage limit is not on this list: the run waits for it to reset and continues by itself (see [The Claude assessment](#the-claude-assessment-and-the-comparison)).

## Results

**Run Reframe from your workspace folder.** Everything for a run is there, in `.reframe/<project>/<run id>/`, one folder per project and one per run. Reframe's own tools and settings stay in `~/.reframe`. Keep `.reframe/` out of Git: run folders hold your account's identifiers. Share `reframe publish`'s cleaned copy instead.

| Path | What it holds |
|---|---|
| `inputs/reconcile/` | What you add for the reconciliation: documents, review downloads, a copy of the SME list with its answers. Read unless `--context` was given: a folder given once with `--context` is kept for every later round, so to come back here pass `--context .reframe/<project>/<run>/inputs/reconcile`. |
| `inputs/design/` | What you add for the design: `personas.md`, `decisions.md`, `target-architecture.md`, `design-system/`, `style-reference/`, the prototype's review downloads, and the reconciliation page's downloads for their sign-offs. |
| `outputs/` | Everything Reframe makes for people to read: the reports below, `reconcile/`, and `design/` (the design page, the prototype, the package). |
| `outputs/report/index.html` | The business review report. Rebuild it with `reframe report`. |
| `outputs/requirements/` | AWS's requirements per business function, with `traceability.yaml` linking rules to requirements. |
| `outputs/aws/` | AWS's assessment results. |
| `outputs/catalog/` | The business function catalog (`delivery.zip`, unpacked). |
| `decisions.json` | Every answer Reframe gave on your behalf, and why. |
| `events.jsonl` | The run's event log. |
| `changes/` | The record of every change Reframe made in AWS: what it meant to do, and AWS's receipt. |
| `worker.log` | The background worker's output. |

## Reviewing the results with the business

`reframe report --open` opens the business review report. It is one HTML file with everything inside it, so you can send it to business users and functional subject-matter experts as it is; they need only a browser.

- **It starts at the top:** what was assessed and the business domains. From a domain they go to its business functions, from a function to its capabilities (AWS's user stories), and from a capability to each requirement in plain words, with the business rules behind it and AWS's open questions for the business. A breadcrumb leads back up, and the search box finds any requirement, rule or question.
- **They mark what they read:** Agree, Needs change or Question on each requirement, business rule and open question, with a comment. Progress shows on every domain, function and capability. Marks stay in their browser. For the reconciliation, the marks that act are those on **business rules**: a mark on one of AWS's or Claude's requirements or open questions is kept in the download, for the team to read, but changes nothing. Open questions are answered in the reconciliation's SME list.
- **They send their review back:** under **Your review** they enter their name and download their marks as a CSV file (for a spreadsheet) or a JSON file. Each row names the domain, function, capability, item, mark and comment, and the file names the run and the source's SHA-256, so a review always matches the code that was assessed.
- **Technical detail** (all requirements and rules in tables, the data model, the assessment, AWS's own pages and Reframe's answers) is in its own section, for engineers.

## Removing the AWS resources

```bash
reframe teardown
```

With no `--run`, teardown acts on your latest run; `reframe teardown --run <run id>` names another. It tears down one run at a time, and refuses while a worker is still running that run (Claude's comparison, for example): wait until `reframe status` shows both assessments done. The reconciliation and the design need no AWS resources, so you can tear down before them.

Teardown runs in your terminal and asks before it deletes anything:

1. It lists every AWS resource the run created, taken only from the run's own records: the AWS Transform job, workspace and connector from their creation receipts, and everything in the run's Terraform state. Nothing is found by name.
2. You type `yes` to delete them all. Anything else keeps them. Your consent, with the list and its hash, is saved in `teardown/consents.json`.
3. It deletes in order: the job, the workspace, the connector, any network interface AWS Transform left in the run's own network, the project resources, then the state bucket. With a new Neptune graph this takes about 15 minutes.
4. It checks every resource tagged with the run and reports anything still in AWS.

Two things you may see at the end:

- The AWS Transform connector may be left over. Some roles are not allowed to call DeleteConnector, and AWS often removes the connector itself a little later. Its IAM role is deleted, so it can reach nothing.
- AWS's tag index can list deleted resources for a while. Reframe checks each one in its own service and reports only what still exists.
- A run from before 3 December 2026 whose first apply stopped part way (for example at the region's VPC limit) may hold resources it has no record of making. Teardown deletes everything it recorded and names the rest as left; it never deletes those by name. It then keeps the run's Terraform state bucket, which holds the state of what was left, so the run can be torn down again once they are recorded; a later teardown plans the destroy again. Delete them in the AWS console, or ask for them to be added to the run's record from its own Terraform state.

If the list changes between your `yes` and the deletion, Reframe stops and asks again. An existing Neptune cluster you chose is never in the list.

A run made with `--reuse` lists only what it made itself: its AWS Transform job, Claude's graph loader, its own objects in the shared bucket (its source, Claude's graph file and its job's results) and its own Terraform state bucket. Claude's named graph is dropped from the shared Neptune graph too. The other run's workspace, connector, bucket, Neptune graph and network are not on the list; a note under the list says so. Tear down the run that reuses first; the run that made the shared resources refuses until then.

## The Claude assessment and the comparison

The guided `reframe run` offers the Claude assessment, with yes as the default. It runs alongside the AWS Transform assessment in a worker of its own: it starts as soon as the run's AWS resources exist (about ten minutes in), while AWS Transform is still working, and its comparison waits for AWS Transform's results. To add it to a run you already have, or to start it later (for example once your Claude usage limit resets):

```bash
reframe claude
```

| Stage | What happens |
|---|---|
| C0. Preflight | Checks Claude Code and its sign-in, Python 3, and the code-modernization plugin. Reframe fetches the plugin itself, at one pinned commit of Anthropic's plugin repository, and loads it only for its own runs. Nothing is installed into your Claude Code settings. |
| C1. Workspace | The run's snapshot is unpacked read-only in the run folder, after its SHA-256 is checked against the one AWS Transform assessed. Nothing of AWS Transform's results is in it. |
| C2-C4. The plugin's steps | `preflight`, `assess`, `map` and `extract-rules`, each run headless with `claude -p`. Before rule extraction Reframe shows the plugin's estimate (on CardDemo, 38 to 41 shards: up to about 615 agents and 9 million tokens, about an hour; a run uses about 430 to 480 agents) and goes ahead only within your agent limit. With `--brief`, the plugin's `brief` follows: its phased plan for your `--stack`, or for the stack it recommends; it builds nothing. |
| C5. Retrieval | The plugin's files are kept as written and read into the report: the assessment, the map, the rule cards and the open questions. The snapshot is checked again, to prove nothing changed. |
| C6. Requirements | Claude's plugin writes rule cards, not requirements. Reframe asks Claude, one domain at a time, to write requirements in AWS Transform's shape from those rule cards. Each one must cite a rule card or a source line that exists, and each is labelled **generated by Reframe from Claude's results**. |
| C7. Graph | Claude's map and rules go into the run's Neptune cluster as their own named graph, beside AWS Transform's, through a small loader function in the run's private network. |
| C8. Reports | Claude's business review, in the same layout as AWS Transform's, and the comparison page. |

Options:

- `--auth subscription` (the default) signs Claude in with your Claude subscription. `--auth api-key` uses the Anthropic API key in `ANTHROPIC_API_KEY`, billed at API prices; `ANTHROPIC_BASE_URL` is passed on too, for a company's gateway. `--auth bedrock` uses Amazon Bedrock with the run's AWS profile, or a Bedrock API key in `AWS_BEARER_TOKEN_BEDROCK`. Reframe passes a key to Claude Code and never writes it ([docs/pipeline-2.md](pipeline-2.md), section 4.1).
- `--max-agents` sets the agent limit for rule extraction (default 600). It is a ceiling, not a target: Reframe stops and asks only if the estimate is higher. For CardDemo use 650 or more, so the run does not stop to ask.
- `--graph-load yes` loads Claude's graph into an existing Neptune cluster. A graph the run created is loaded by default.
- If Claude's usage limit is reached, the run waits for it to reset: `reframe status` says so, with the time Reframe tries again by itself (every 30 minutes, for up to 6 hours). If the computer was asleep at that time, it tries again within a minute of waking. It then continues where it stopped, and runs extraction again for any modules the plugin did not finish. The reconciliation and the design wait the same way. If the limit has not reset after 6 hours (a weekly limit, say), the run stops, and `reframe resume` continues it when it has.

```bash
reframe compare --open
```

This opens the comparison page. It starts with the numbers side by side, then goes down:

- **Domains:** each AWS domain with the Claude domains that hold the same programs.
- **Programs:** each program, and which tool covered it.
- **Rules by program:** the two tools' rules about the same program, side by side.
- **AI-paired rules:** pairs proposed by Claude, labelled as AI output, each with a reason and a confidence. You mark each pair Right or Wrong.
- **Only one tool:** what only one tool found.

Both results are model output, and the page says so.

`reframe teardown` also removes the Claude assessment's graph loader function. It waits until AWS has released the function's network interfaces, about 20 minutes, before it deletes the network.

## The reconciliation

When both assessments are done, `reframe reconcile` turns the two assessments into one recommended set, deciding against the source code whatever the two tools do not describe the same way ([docs/pipeline-3.md](pipeline-3.md)). It needs no AWS resources, so it works after `reframe teardown`, and it runs on your Claude sign-in, as the Claude assessment does.

```bash
reframe reconcile --context ~/carddemo-context   # gathers everything, shows the estimate, and stops above the batch limit
reframe reconcile --max-batches 113              # go ahead with the estimate it showed
reframe status                                   # progress, the decisions, the SME list and the requirements
reframe reconcile --open                         # the reconciliation page
```

**Your context folder** is optional and holds three kinds of file, read by kind:

- **Documents:** Markdown, text, PDF or Word, for example a glossary or a process description. They are given to every decision.
- **Review downloads:** the JSON or CSV files you download from any review page (*Your review*), from as many reviewers as you like. A *Needs change* or *Question* mark on a business rule sends it to an agent with your comment. On the reconciliation page, the same marks on a recommended requirement or capability have its function's requirements written again; on AWS's and Claude's reviews, marks on requirements and open questions change nothing. An *Agree* on a recommended rule keeps it as it is in later rounds. Sign-offs of whole functions are read too. A download of another snapshot, a CSV without its `key` column, or a file of another kind is ignored: `reframe review --context <folder>` lists what will be read and what is ignored.
- **Answered questions:** a copy of the SME list with its `answer` column filled in, as CSV or JSON. Answer a copy in the context folder, never `reconcile/questions.csv` itself: each round writes that file again.

**What it does:**

1. Rules both tools describe the same way are agreed without an agent deciding them. A step reads their code to say whether it runs, what kind of rule each is, and to give worked examples.
2. Every other rule is decided by a headless Claude step that reads the source code: overlapping and conflicting rules merged into the rules the code supports, rules only one tool found kept or rejected, rules about code that never runs rejected, and what the code cannot settle turned into a question. Reframe checks every answer: each cited line exists in the snapshot, the lines showing how the code is reached exist, and every input rule is covered. A failed answer is asked once more, then becomes a question.
3. Each recommended rule gets a **confidence Reframe sets** from what it checked (high only when an agent decided it with both tools' rules and the code is shown to run), a **kind** (business, validation, compliance, error handling, display, technical, side effect or leftover) and one to three **worked examples** whose quoted values Reframe finds in the cited code. A possible defect is noted once per decision, called unintended or deliberate, with the lines that show it.
4. Both tools' open questions and its own are merged into **one SME list**, `reconcile/questions.csv` in the run folder, with the possible defects found in the code.
5. **Recommended requirements** are written from the recommended rules, in AWS Transform's domains and business functions, with **decision tables** where rules share conditions (gaps listed for an SME) and a **risk level** per capability that Reframe sets from what it touches: money, security or audit make it high, card or personal data or record updates medium.
6. The **reconciliation page** opens with **Review first**: code that never runs, conflicts, rewritten rules, open questions, unintended defects, rules only one tool found and the other medium-confidence rules, high-risk capabilities first. Each recommended rule shows how it was decided, both tools' originals side by side, the cited source lines and how the code is reached. On all three reviews, every requirement names its programs and the source lines behind it, and every rule its program and cited lines, without opening anything; the reconciliation shows each rule's quoted lines too. Each program and citation opens that file's own page, in full, at those lines: Reframe writes a page for every source file of the snapshot, with an outline, its copybooks linked, the rules that cite it marked on their lines and listed beside the code, and for a COBOL program how much of its PROCEDURE DIVISION any rule explains, and what the file connects to: what starts a program, what it calls and what comes to it, its screens, files with their datasets, Db2 tables and copybooks, each citing its line, with a graph. When the run has AWS Transform's results, its own analysis is there too: its dependencies beside Reframe's (each link marked by who found it), lines of code, complexity, how much of the program its rules cover, and its catalog's business functions ([the code behind the review](code-pages.md)). **Source code** in each review's bar lists them all. In a published copy without the source, a citation is plain text, with the quoted lines as the evidence; nothing links to a code host. The other three pages link to it, and `reframe publish` includes it as `reconciled/`.

**Running it again.** Copy `reconcile/questions.csv` from the run folder into your context folder, fill in the copy's `answer` column, and run `reframe reconcile` again. Only the rules an answer or a review mark bears on are decided again; the rest keep their decisions, and the page shows which round decided each rule. Two things reach every rule, so everything is decided again: a new or changed document (Reframe tells a document has changed by its name and size), and an answer whose `rules` column is empty.

**Several reviewers.** Each reviewer marks a review page and downloads their marks (JSON or CSV), and can sign off whole functions. Put every download in the context folder and check them first:

```bash
reframe review --context ~/carddemo-context      # each reviewer's coverage and sign-offs, and where reviewers disagree
reframe reconcile --context ~/carddemo-context   # the next round combines them: Needs change and Question over Agree
```

`reframe status` shows which functions are signed off, by whom and when. Only a sign-off made on the **reconciliation page** makes a function final for `reframe design`; a sign-off on AWS's or Claude's review is shown but does not.

**In a spreadsheet.** `reframe export --to xlsx` writes the reconciliation as one Excel workbook: a sheet each for domains, business functions, capabilities, requirements (with the business rules, programs and source lines behind each), business rules (with decision, confidence, evidence and worked examples), decision tables with their gaps, open questions and the SME list. With a context folder (`--context`, or the one given to `reframe reconcile --context`; the run's `inputs/reconcile/` is not read here) it adds each reviewer's mark and comment, and the sign-offs. Every cell is text, cleaned as `reframe publish` cleans its copy. Reframe does not read the workbook back: answers still go in the SME list CSV and marks in the review downloads.

```bash
reframe export --to xlsx --context ~/carddemo-context --open
```

On a second test codebase (run 8e5a08, 25 November 2026) it wrote 417 requirements, 446 business rules, 224 decision table rows and 190 SME questions in under two seconds.

**On CardDemo** (run fa1f61, 24 November 2026), the estimate was 113 batches, 29 to 87 minutes and $56 to $130 at API prices. The run used about $67 at API prices. It decided 431 units with evidence that all exists in the snapshot and covered all 1,111 input rules. It wrote 1,204 recommended rules, 1,153 requirements and an SME list of 313 questions (from 349) with 187 possible defects. Run again with one more answered question, it decided 5 units again in 2 batches and kept 426. On the Claude subscription a full run can reach the five-hour usage limit; it waits for the limit to reset and continues where it stopped.

**Part 2 on CardDemo** (25 November 2026). Round 3 decided all 431 units again in about 52 minutes and $32 at API prices: 1,185 recommended rules with Reframe's confidence (718 high, 463 medium, 4 low), a kind and worked examples, 1,131 requirements with 114 decision tables, and 182 possible defects shown once each. An audit of a new sample found no rule wrong by both judges and 56 of 65 correct; the judges disputed 6, which were never settled, so between 86% and 95% are correct. Every rule with an error was rated medium. Two reviewers' files, one JSON and one CSV with a disagreement and two sign-offs, went through `reframe review`, and round 4 decided 1 unit again and wrote one function's requirements again. The figures are in [docs/pipeline-3.md](pipeline-3.md), section 8.12.

## The design

When the reconciliation is done, `reframe design` designs the modernized application from it ([docs/pipeline-4.md](pipeline-4.md)). It needs no AWS resources and runs on your Claude sign-in.

```bash
reframe design --plan        # what a round would redo, and why, with no Claude step
reframe design --open        # run a round, then open the design page
```

On a run with no design yet, the plan says the round runs every stage in full.

A round runs every stage in order and keeps what has not changed:

| Stage | What it makes | Claude |
|---|---|---|
| Screen inventory and flow | Every BMS map read into its fields and keys, drawn as a 3270 copy; how the screens and programs connect, each link citing its lines | No |
| Journeys | The tasks people do, from where they start to where they finish, each with its capabilities and requirements | One step per domain |
| Modern screens | Screens from Reframe's design system (or yours), and a mapping that takes every legacy screen, field and key to what replaces it, with the reason | One step per domain |
| Prototype | One offline page: a route per screen, sample data, the rules' own messages, each screen beside the legacy screens it replaces, and marks reviewers can download | No |
| Final specifications | Per capability: requirements, business rules (classed), acceptance criteria, screens, data contracts from the copybooks, decision tables with gaps, open questions; final where the function is signed off | One step per function, for summaries, criteria and design notes |
| The package | Kiro, Claude Code and Spec Kit forms, every ID traced back to the legacy source, with `[FILL IN: ...]` placeholders for what your team gives and a `START-HERE.md` | No |
| A backlog | `reframe export --to jira` or `--to azure-devops`: each tool's CSV import file, a story per capability with its requirements and acceptance criteria, keeping the package's IDs ([sharing §8](sharing.md)) | No |
| Golden datasets | In each form's `golden/`: per capability, the cases the new system must answer as the legacy one does, and `compare.py`, which sets formatting differences apart from business ones. The expected outputs come from the rules | No |

**Adding context.** Put it in the run's `inputs/design/`, or pass `--context <folder>` once, and run `reframe design` again:
- `personas.md` reaches the journeys;
- a decision in `decisions.md` reaches only the parts it names;
- a prototype download's *Needs change* reaches the domain that designed the screen;
- a sign-off from the reconciliation page makes its function final, with no Claude step;
- marks on the reconciliation page's rules and requirements are not read by the design: put that download in the reconciliation's context and run `reframe reconcile` first, then `reframe design`;
- `design-system/components.md` (one component per line, `- name: what it is`) and `design-system/tokens.json` (colours and the font only) style the screens and the prototype.

Each round writes `design/changes-<round>.md`: what was redone and why, and what was kept. The package gets a new version, with its `CHANGES.md`.

**The target stack** is yours to give; Reframe never chooses one. `reframe design --stack "React with TypeScript; Java 21 with Spring Boot; PostgreSQL"` adds the stack's code and column types to the data contracts, with no Claude step.

**Handing over.** `reframe design --package ~/handover/<project>` copies the package, cleaned, into an empty folder. `START-HERE.md` there says what to fill in and how to prove it by building *Sign in*; `reframe design --check ~/handover/<project>` lists what is left.

**On CardDemo** (run fa1f61, 25 and 26 November 2026), the design cost about $35 at API prices:
- 21 legacy screens, 20 journeys, and 20 modern screens with all 683 legacy items mapped;
- a 19-screen prototype;
- 154 specifications (52 final) with 1,505 acceptance criteria;
- a package of 1,113 files with 820 tasks.

## Sharing the reports

```bash
reframe publish --to reports/my-system
```

This copies a run's reports into a folder that anyone can open in a browser, without Reframe or access to your AWS account:

- AWS Transform's review, Claude's review, the comparison and the reconciliation, with their links working inside the copy;
- the design: the design page, the legacy screens, the flow, the journeys, the modern screens, the clickable prototype and the latest AI-DLC package, under `design/`;
- the plugin's own report and interactive map;
- an index page naming the source, its commit and SHA-256, and when each assessment ran;
- with `--with-source`, every source file's page with the rules marked on it, under `code/`. They copy the whole source, so they are left out unless you ask: publish them only for code you may share.

Before anything is written, Reframe removes the AWS account ID, ARNs, S3 locations, the run's resource names, AWS IDs, your profile name, e-mail addresses and local paths. It then checks the whole copy and refuses to write if any are left.

**On a Mac, publish outside Desktop, Documents and Downloads.** macOS keeps those folders private: a browser that has not been given access to one opens `index.html` but not the pages it links to. Reframe warns when you publish there. Use a folder such as `~/reframe-reports/<project>`, or give the browser access in System Settings > Privacy & Security > Files and Folders.

**In your AWS account, for people who can sign in to it:**

```bash
reframe publish --to aws
```

This is optional: nothing goes to the bucket unless you run it. It uploads the run to a private bucket in your account: encrypted, versioned, with no public access, refusing any request not over TLS. Reframe creates the bucket the first time, with its own Terraform state in `~/.reframe/reports-store`, and keeps one per account and region for every project. Only someone whose AWS sign-in may read the bucket can open what is in it; there is no public address.

```text
reframe-reports-xxxxxxxx/
  <project>/<run>/
    source/       <sha>.zip, the snapshot both tools read, and source.json (its checksum, files and origin)
    results/
      aws/        what AWS Transform wrote, as Reframe retrieved it
      claude/     what Claude's code-modernization plugin wrote
    reports/      the cleaned copy: every report, the design and the AI-DLC package, and report.zip
```

`source/` and `results/` are the run's own files, not cleaned. Anyone who can read the bucket can read the source code and the raw results, so give read access only to people who may see the code. The bucket is apart from every run, so `reframe teardown` leaves it and what is in it; publish after teardown as well as before.

```bash
reframe reports
```

```bash
reframe reports open carddemo
```

```bash
reframe reports download carddemo --to ~/reframe-reports/carddemo
```

`reframe reports` lists what is published. `reframe reports open <project>` downloads the project's latest report with your AWS sign-in and opens it in your browser; `--run <run>` picks an older one. `reframe reports download` saves it in a folder instead, to keep or send on. These work on any computer whose AWS sign-in can read the bucket: Reframe finds the bucket by its tags, so the person who published only needs to tell you the project's name.

**Without Reframe:** every published report also has one file, `<project>/<run>/reports/report.zip`. Sign in to the AWS console, open the `reframe-reports-…` bucket in S3, download that file, unzip it and open `index.html`.

`reframe reports teardown` removes the bucket and everything in it, after you consent to the list. Only the computer that published can do this.

**On GitHub Pages, for anyone with the address:**

```bash
reframe publish --to pages --repo my-org/reframe-reports
```

This is optional too. It puts the cleaned copy on the repository's `gh-pages` branch under `<project>/<run>/`, with a front page listing every published run, using your own `git` and `gh` sign-in, and turns Pages on if it is off. **A Pages site is public**, on a public repository and on most private ones, so Reframe first names the repository and the address, says so, and pushes only after you type `yes`.

**Try it without running anything:** [CardDemo](https://sknampally.github.io/reframe/carddemo/) is a published copy of a full run on AWS's open-source mainframe sample: both assessments, the reconciliation, the design with its prototype, and the AI-DLC package. It is also in this repository under `reports/`: clone it and open `reports/carddemo/index.html` in a browser.

## Code layout

| Folder | What it does |
|---|---|
| `src/reframe/core/` | The CLI, the run folder and its change records, preflight, the stage pipeline and teardown |
| `src/reframe/source/` | Taking the source snapshot, the table of source kinds, the package check, and uploading the snapshot to S3 |
| `src/reframe/infrastructure/` | The Terraform roots and modules, the Neptune cluster checks and the network clean-up |
| `src/reframe/transform/` | AWS Transform: the MCP client, the workspace and connector, the job driver, answering questions, retrieval |
| `src/reframe/claude/` | The Claude assessment: the pinned plugin, running Claude Code headless, the workspace, the plugin's steps, retrieval, the generated requirements and the graph load |
| `src/reframe/reconcile/` | The reconciliation: the inputs and context folder, the agreed rules, units and batches, the decisions against the source, the SME list and the recommended requirements |
| `src/reframe/design/` | The design: the screen inventory and flow, journeys, modern screens, the prototype, the final specifications and data contracts, the package and its hand-over, and design rounds |
| `src/reframe/report/` | The business review reports, the comparison page, the reconciliation page and `reframe publish` |
| `tests/` | Offline tests for each folder above; they run on every pull request |

Run the tests from a checkout:

```bash
python -m unittest discover -s tests -t .
```
