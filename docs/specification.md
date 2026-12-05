# Reframe specification: the AWS Transform assessment (pipeline 1)

Status: draft for the owner's agreement. Stories are built from it; the owner tests the finished pipeline from the CLI and merges it in one PR.

## 1. Goal

From mainframe source code and an AWS sign-in, the Reframe CLI:

1. takes the source as a local folder, a local ZIP file, an S3 location or a GitHub repository, and copies it to the run's S3 bucket;
2. creates every AWS resource the assessment needs with Terraform, using a new Neptune graph or one already in the account, as the person chooses;
3. creates the AWS Transform workspace, connector and job, and starts the job;
4. answers every question AWS asks, so the job runs to the end with no visit to the AWS console or web app;
5. downloads the assessment and the generated requirements, and builds an HTML report to review them;
6. when the person asks, lists every AWS resource the run created, records their consent, and removes them.

The only things a person provides are the AWS sign-in (`aws sso login`), renewed when Reframe asks for it, and the teardown consent.

This flow was proven by hand on CardDemo on 21 November 2026 (spike 1). Section 10 lists what that run taught us. Nothing in Reframe depends on CardDemo: any mainframe codebase AWS Transform accepts is an input.

## 2. Scope

In scope:

- one source per run: a local folder, a local ZIP file, an S3 location (a ZIP object or a prefix, read with the run's AWS sign-in), or a GitHub repository at a branch, tag or commit;
- the AWS Transform mainframe plan "assess and reimagine", run over the full source: every business domain AWS finds, and the programs it leaves unassigned;
- a new Neptune graph per run, or an existing cluster in the account;
- two modes, autonomous and interactive (section 5);
- local runs on the owner's Mac, in `us-east-1` by default.

Out of scope for pipeline 1: anything that uses the downloaded requirements (checking them, building a design or a package). Those are later pipelines.

## 3. Commands

| Command | What it does |
|---|---|
| `reframe` | The home screen, in a terminal: the runs with their status, the suggested next step, and a numbered menu of the commands below (section 3, The home screen and help). |
| `reframe run` | The guided run: checks and sets up the prerequisites, the AWS sign-in and the source, asks for each choice, then starts stages 0 to 8 (below). |
| `reframe run --source <folder \| file.zip \| github-url> [--profile <aws-profile>] [--ref <branch-tag-or-commit>] [--mode autonomous\|interactive] [--graph new\|existing\|<cluster-name>]` | Runs stages 0 to 8 in a background worker and returns, with no questions: the prerequisites are assumed to be set up. The profile defaults to the one saved by the guided setup. |
| `reframe setup` | The guided setup alone: prerequisites and the AWS sign-in, without starting a run. |
| `reframe status` | The current stage, the job's plan steps, any question waiting, and the next step. |
| `reframe events [--follow]` | The run's event log. |
| `reframe answer [<choice>...] [--text <answer>]` | Shows AWS's waiting question with its options, or sends the answer. |
| `reframe resume` | Continues a run that stopped (for example after the AWS sign-in expired). Never repeats a change that has a receipt. |
| `reframe report [--open]` | Builds the HTML report again from the run's downloads, and opens it in the browser. |
| `reframe teardown` | Lists every AWS resource the run created, asks for consent, records it, then removes them (section 4, stage 9). |

Region defaults to `us-east-1` (`--region` to change it). `--run <id>` picks a run other than the latest.

### The guided run

`reframe run` with no `--source` guides the person through everything a run needs, in a terminal. It looks like Reframe's first console (v1): a REFRAME header panel naming the steps, coloured status lines, simple tables and numbered choices.

1. **Prerequisites.** One table of what a run needs, what was found and whether it is ready: Git, the AWS CLI v2, uv, Terraform 1.10 or later, and the AWS Transform MCP server at the pinned version. Claude Code is listed as optional, for pipeline 2. For each missing piece Reframe shows the install command for the operating system it runs on (macOS or Linux; on Windows it points to WSL2) and offers to run it in the terminal, then checks again. Nothing is installed without a yes.
   - Terraform is installed by Reframe itself when the person agrees: the pinned official HashiCorp release for the operating system and processor, checked against HashiCorp's published SHA-256 sums, in `~/.reframe/tools`. Reframe records its path and uses it, so no shell file or PATH is changed, and an older Terraform elsewhere on the PATH does not matter.
   - The MCP server is fetched once with `uvx`, so a run can start it offline.
2. **AWS sign-in.** The profiles from `aws configure list-profiles` are listed to choose from, then the region (default `us-east-1`). Reframe checks the profile is signed in. If it is not, it offers to run `aws sso login --profile <profile>`, where the person signs in in their browser; with no profiles, it offers `aws configure sso`. Reframe never reads or asks for credentials.
3. **Source.** A GitHub or Git URL, a local folder, a local ZIP file or an S3 location, checked as it is entered; for Git, the branch, tag or commit.
4. **Choices.** The mode (autonomous by default), the project name (from the source's name), and the Neptune choice of section 4, stage 2.
5. **Summary and start.** What will be created and that the Neptune graph is billed until `reframe teardown`, then one yes to start.

The chosen profile, region and tool paths are saved in `~/.reframe/config.json` as the next run's defaults. `reframe status` uses the same styling. Without a terminal, `reframe run` needs `--source`.

### The home screen and help

`reframe` on its own, in a terminal, opens the home screen in the look of the first console (v1):

1. The REFRAME header panel.
2. The runs, most recent first: run ID, project, status (coloured), stage, start time, and whether its AWS resources are still in place. With no runs, a welcome panel says to choose 1.
3. The suggested next step for the latest run, in the words `reframe status` uses.
4. A numbered menu in a panel: start a guided run, run status, answer a waiting question, resume, open the report, event log, teardown, setup, help, exit. An action on a run asks which run, with the latest as the default. After each action the home screen is shown again; 0, Ctrl+C or Ctrl+D leaves it.

`reframe --help` and each command's `--help` use the same look: the header (for `reframe --help`), a table of commands or options with what each does, and common examples. Without a terminal, `reframe` prints the help as plain text and exits with code 2, as before; no question is asked.

## 4. Stages

Each stage writes what it did to the run folder. Every AWS change records an intent before the call and a receipt after it, so a stopped run resumes without creating anything twice. An intent without a receipt is UNCERTAIN: Reframe settles it by reading AWS's state before going on.

### Stage 0: preflight

Checks, before any change, and reports every problem together with its fix:

- the AWS sign-in works for the profile (`sts get-caller-identity`); if it has expired, Reframe stops and prints `aws sso login --profile <profile>`;
- AWS Transform is set up for the account in the region;
- Git, the AWS CLI, uv, Terraform 1.10 or later, and the pinned AWS Transform MCP server are installed;
- the source exists: the folder or ZIP file can be read, or the GitHub repository and ref can be reached.

### Stage 1: source snapshot

| Source | Snapshot |
|---|---|
| A local folder that is a Git checkout | `git archive` of the commit (`--ref`, default `HEAD`): only committed files |
| A local folder that is not a Git checkout | A ZIP of every file under it, in name order with fixed timestamps, so the same files give the same bytes; `.git`, `.DS_Store` and similar are left out |
| A local ZIP file | The file itself, after checking it opens, has no unsafe paths (absolute, `..`, links) and is not larger than 2 GB unpacked |
| A GitHub URL | Cloned into the run folder at `--ref` (default branch when not given), then `git archive` of that commit |
| `s3://<bucket>/<key>.zip` | The object, read with the run's AWS sign-in (the bucket may be in another account), then checked like any ZIP; nothing is written to that bucket |
| `s3://<bucket>/<prefix>/` | Every object under the prefix, read with the run's AWS sign-in, then zipped as a plain folder is |

Reframe records the source, the commit when there is one, the number of files, and the archive's SHA-256.

### Stage 2: AWS resources (Terraform)

**The Neptune graph.** Reframe lists the Neptune clusters in the account and region (name, engine version, status) and the person chooses one or a new graph:

- interactive mode asks, with the list;
- autonomous mode creates a new graph unless `--graph <cluster-name>` names one; `--graph existing` asks even in autonomous mode.
- `--reuse <run>` (P1-31) reuses that run's AWS Transform workspace and reimagine connector, its source bucket, Neptune graph and the graph's network and roles, and makes only the run's own AWS Transform job (and Claude's graph loader, when Claude's graph is loaded). AWS Transform allows one reimagine connector per workspace and a connector names one bucket, so the bucket is shared: the run's source goes under a key of its own, `reframe/runs/<run>/source/`, and AWS writes its job's results under `transform-output/<job>/`. Nothing of the other run's changes. Reframe checks the other run's records, the account and region, that its graph is available and that its workspace is there, before anything is made, and that its connector is active before the job. Teardown never lists what was reused, only the run's job, loader and its own objects in the shared bucket, and a run is not torn down while another run reuses its resources.

Reframe uses an existing cluster exactly as it is: it never tags, changes or deletes it, and teardown leaves it alone. So a cluster is offered only when it already has everything the reimagine connector needs, and the list shows, for every other cluster, each thing it lacks:

- available, with at least one instance, Serverless, engine 1.4.5.1 or later, IAM authentication on and storage encrypted;
- subnets in two Availability Zones, each with an S3 gateway endpoint;
- a security group the cluster lets in on its port, which may also send to it;
- an associated bulk-loader role that can read the run's source bucket (checked with IAM's policy simulator before the bucket exists, because its name is fixed by the run).

If another reimagine connector already uses the cluster, both write into the same graph; the list says so.

**Terraform roots.** Both are named `reframe-<project>-<run>-…` and tagged `ManagedBy=reframe`, `ReframeProject` and `ReframeRun`:

| Root | Creates |
|---|---|
| bootstrap | the encrypted, versioned S3 bucket that holds the project root's state |
| project | the encrypted source bucket and the sandbox IAM role that can read only that bucket; with a new graph, the Neptune Serverless cluster, its VPC, subnets, security groups, S3 endpoint and loader role; the reimagine connector's IAM role |

Reframe saves each plan, checks that it only creates resources, then applies it.

A new graph needs a VPC of its own, and a region holds a limited number (P1-27). Before a new graph is chosen, and again just before the apply while its VPC is not yet made, Reframe counts the region's VPCs against the account's "VPCs per Region" quota (AWS's default of 5 when the quota cannot be read; the check is skipped when the VPCs cannot be listed). A region at its limit stops the run before anything more is made, saying what to do: wait for another run's teardown, delete an unused VPC, ask for a higher limit, or use an existing cluster. If an AWS limit still refuses part of an apply, the stop says so first, in plain words; what was made is kept and recorded, and `reframe resume` makes the rest.

### Stage 3: upload

Reframe uploads the snapshot to the source bucket once, with S3's SHA-256 checksum, and checks the stored object against the snapshot.

### Stage 4: AWS Transform setup

Reframe creates the workspace and the reimagine connector (type `mainframe_modernization|reimagine|1`, configured from Terraform's outputs), accepts the connector with the reimagine role and waits until it is ACTIVE. It records each ID from AWS's reply. No separate S3 connector is needed: the job reads the source from the location Reframe gives in AWS's source-location form, and writes its outputs through the reimagine connector to the source bucket.

### Stage 5: job

Reframe creates the mainframe job in the workspace and starts it.

### Stage 6: driving the job

Reframe polls the job every minute, with its open tasks and chat. It answers each question as follows.

| AWS asks | Autonomous mode | Interactive mode |
|---|---|---|
| Which plan to run | "Assess and reimagine", with the setup answers (English only, no collaborators) in the same reply | `reframe answer` |
| Where the source is (the source-location form) | The S3 location of the uploaded snapshot | The same, from the run's own record |
| Which business functions to reimagine (the catalog's chat message) | One structured chat reply naming every business domain in the catalog and the unassigned programs, saying what those are ("the programs not in any business function", and the "No domain" group's business functions when the catalog has one), so AWS has nothing to clarify (P1-35) | The catalog's options through `reframe answer` |
| "Do you want to proceed?" after the selection | "Yes, proceed." | `reframe answer` |
| The readiness menu after the selection: numbered choices (proceed with everything selected, switch the selection, drop the unassigned programs) ending "Please reply with your choice." | The one choice that proceeds, sent as AWS numbers it; when no single choice starts with "Proceed", it waits for `reframe answer` | `reframe answer` |
| A name that is both a business domain and a business function: AWS lists "domain <name>" and "function <name>" and asks which was meant | The domain, in the words AWS asks for ("domain", or "domain <name>"), since the selection names business domains only | `reframe answer` |
| What "unassigned programs" means: AWS lists "programs not in any business function" and "business functions in the No domain / Unclassified group" and asks which was intended (P1-28) | Both, so the whole source is assessed: the owner's decision of 1 December 2026 | Each reading, or both, through `reframe answer` |
| Any other blocking question with options | AWS's default option when AWS marks one, recorded as Reframe's decision | `reframe answer` |
| A chat question no recorded shape covers (P1-29) | A checked Claude step chooses one reply from an allowed set (confirm and proceed, ask for the status, the run's own selection, one of AWS's own listed options that keeps the whole source, or all of AWS's listed items, composed by Reframe from AWS's list); Reframe checks it, records it as a decision and shows it in `reframe status`. When any part of the question speaks of cancelling, stopping, dropping or narrowing something, only the status reply is sent; an option must be a whole item AWS listed. Cancelling, reselecting, dropping part of the source, or a reply the step is unsure of, waits for `reframe answer`, with the step's reason. Asking AWS to cancel and start again stays with the driver's own recovery, sent once. A reply the step was not sure of but that passes every check is offered to the person as option 1 of `reframe answer` | `reframe answer` |
| A blocking question with no default | Waits for `reframe answer` | `reframe answer` |
| Non-blocking forms (for example "Add collaborators") | Left open | Left open |

Reading the job's chat goes through a helper that starts AWS Transform's server for each call. When the server fails at its start ("Not configured. Call configure first." or "Not connected to AWS Transform"), which passes within a minute, a read is tried again after 5, 15 and 30 seconds, as `load_instructions` is (P1-28). A change is never sent again on this. If it still fails, the run stops saying that AWS Transform's connection could not be set up, and `reframe resume` checks the AWS sign-in first.

AWS's refusal of the same selection as already in progress, while its plan has no reimagine steps, is recognised whether it says it "cannot" start a new request or asks whether "this same reimagine request" was meant to check the status or cancel and restart (P1-28). Either way Reframe asks once what is running and to start again, and stops submitting the reopened review form.

Selection is answered the way the web app does it: `SendMessage` with the reply text and `interactionResults` naming the catalog message. The review form "Review business functions discovery results" is not submitted; its own hint sends the selection to chat. Only when the job has waited two quiet polls after the selection was confirmed does Reframe submit the form with AWS's own response template (AWS left it open in every run of 5 December 2026, then asked for the selection again, which Reframe resends). A poll is not quiet while a question that offers choices or asks for a reply is waiting: the form is never submitted over a question, because AWS then asks for the selection again. A message saying no action is needed is a notice, not a question.

**By the job's structure, not by AWS's wordings (P1-35, the owner's decision of 5 December 2026).** AWS's chat is an AI that words things differently on every run, so the rules above are a fast path, not the gate:

- The job's phase is read from its plan: *setup* before the catalog, *selection* from the catalog until AWS's reimagine steps are in the plan, then *requirements*. Each phase allows only some replies: setup: proceed, English, one of AWS's options, status; selection: the selection, all of AWS's items, proceed, an option, status; requirements: status only. A recorded shape or a Claude reading outside its phase is never sent (a "continue to Build?" once requirements run waits for the person), and Claude is told the phase and its replies.
- Every reply is one Reframe wrote, or one of AWS's own listed options. For an option, Claude also says what choosing it does, and it is sent only when Claude says it keeps everything and its words say nothing of dropping, cancelling or reselecting.
- A message Claude reads as asking nothing is noted. One rule covers a job that waits while nothing moves: quiet polls (AWS awaits input, nothing answered, nothing waiting for the person) lead to the catalog form after two polls once the selection is confirmed; otherwise after five, Reframe asks AWS for its status once, in reply to its latest message; five more and the message goes to the person.
- A message Claude could not read (its usage limit, its sign-in) is asked about again every five minutes; the person sees it meanwhile and may answer it.
- When a recorded shape cannot answer (a menu with no single choice that proceeds, a known closing with an unknown layout), Claude reads the message as it reads an unknown one.
- The words check ignores a risk word right after a negation ("this won't stop the workflow"), judges a yes without the alternative offered for a no ("or **no** to cancel"), and takes a choice offered in a sentence ("check which input is needed, or resume the next phase?") as AWS's listed options. A status question is sent only to a message that asks something; one that only offers a status check is a notice.
- The first question about what the job should do is answered with "Assess and reimagine" and every setup answer however it is worded, even before AWS says the job awaits input.
- Every recorded conversation is replayed through the driver as a test (`python -m tests.transform.replay`; CONTRIBUTING.md says how), and every message Reframe acts on is reworded by Claude as AWS might word it on another run and replayed with Claude reading the new words (`python -m tests.transform.reword`); both are kept as offline tests, so a gap is found before a live run.

The job is done when every step in its plan has SUCCEEDED and the plan includes "Generate requirements". (Before the selection, the plan holds only the assessment steps, so "every step succeeded" alone is not enough.) AWS keeps the job's own status at EXECUTING while a non-blocking form is open, so Reframe does not wait for COMPLETED. A step that fails stops the run with AWS's reason.

### Stage 7: retrieval

AWS writes its outputs to the source bucket under `transform-output/<job>/`, not as job artifacts. Reframe downloads:

| Output | Path in S3 | Contents |
|---|---|---|
| Requirements | `spec_gen/*.zip` | One requirements document per business function and one for the unassigned programs, each with traceability and discovery files; a data model; a coverage report |
| Assessment | `results/` | Classification, codebase issues, generic analyses, scheduler data, `analyze_code_results.zip`, `slicing_outputs.zip` |
| Business function catalog | `business-functions/delivery.zip` | AWS's browsable catalog |

It skips the graph-database files and AWS's internal state. It checks every archive for unsafe paths, unpacks the requirements, and writes a manifest (file, size, SHA-256) and a summary: functions, requirement counts by type, and coverage.

### Stage 8: report

Reframe builds one self-contained HTML report in the run folder (`outputs/report/index.html`, no network needed to view it). It is written for business users and functional subject-matter experts first, so it starts at the highest level and goes down one level at a time:

1. **Overview:** what was assessed (the source, its commit and SHA-256, the date), the key numbers (business domains, business functions, capabilities, requirements, business rules, open questions), and each business domain as a card with its description and review progress.
2. **Business domain:** its description from AWS's catalog and its business functions, each with its description and counts.
3. **Business function:** its description, its capabilities (AWS's user stories), the notes that apply to the whole function (global preconditions, job dependencies), and its open questions.
4. **Capability:** the user story; its schedule and restart and recovery notes when AWS gives them; each requirement in plain words, labelled by when it applies (always, when something happens, while a condition holds, if something goes wrong); under each requirement, the business rules that back it (rule name, its IF/THEN text and its source program); and the capability's open questions with the owner AWS names.

Names and descriptions come from AWS's business function catalog, not from folder names. Programs that AWS assigned to no business function are shown as their own group. The business rules AWS set aside as technical (disposition not applicable) are counted on each function and listed only on request, with AWS's reason.

A breadcrumb leads back up, and a search box finds any requirement, rule or question.

**Review.** Every requirement, business rule and open question can be marked Agree, Needs change or Question, with a comment. Marks are kept in the reviewer's browser, progress is shown on each domain and function, and the reviewer downloads their review as a CSV file (for a spreadsheet) or a JSON file, each naming the run, the source's SHA-256 and the reviewer. Reframe does not send reviews anywhere.

**Technical detail,** in its own section: every requirement in one filterable table; every business rule, with its disposition; the programs, batch jobs, screens and data stores of each function; AWS's data model; the assessment (classification of the source files, codebase issues, missing and unsupported files); links to AWS's coverage report and business function catalog, unpacked beside the report; and every answer Reframe gave AWS on the person's behalf, and why.

`reframe report --open` rebuilds it and opens it.

### Stage 9: teardown (on request)

The run keeps its AWS resources until the person runs `reframe teardown`. Then Reframe:

1. builds the inventory from the run's own records only (receipts and Terraform state, never names or guesses), adding any detached network interface AWS Transform left in the run's own VPC, and lists every resource at once: the job, workspace and connector, each Terraform resource (S3 buckets, IAM roles, the Neptune cluster and instance, VPC, subnets, security groups, endpoint); an existing cluster is never in the list;
2. asks the person to type `yes` to delete exactly that list;
3. records the consent (who, when, the list and its hash) in the run folder before deleting anything; a list that changes before deletion needs consent again;
4. deletes, in order:
   1. stops the job, waits until it has stopped, and deletes it;
   2. deletes the workspace;
   3. checks account-wide that the run's connector is gone; if it is still listed, calls `DeleteConnector` once and records the result; if AWS refuses, reports the connector by name as left over (its IAM role is removed in step 5, so it can no longer reach anything);
   4. deletes the detached AWS Transform network interfaces in the run's VPC, which block the security group and subnet from being deleted;
   5. destroys the project Terraform root, then the bootstrap root, each from a saved plan checked to destroy only what the run created; a destroy that stops part way is planned again for what is left and continued. What a run created is its record (`terraform/<root>/created.json`), written from each apply's own plan before the apply, so an apply that stops part way is recorded too (P1-32). If the state holds resources the record lacks, only the recorded ones are destroyed, by a destroy targeted at them and checked the same way, and the rest are named as left. While any are left, the bootstrap root (the state bucket, which holds the project's state) is kept, and the next teardown plans the project's destroy again;
5. checks, read-only, that nothing tagged with the run remains. AWS's tag index keeps entries for a while after deletion, so each entry it still lists is checked against its own service, and only one that still exists counts.

## 5. Modes

- **Autonomous** (default): Reframe makes every decision in section 4's table and records each one with its reason in the run's decisions file and the report. The person reads them afterwards.
- **Interactive**: Reframe waits at each question for `reframe answer`. All answers go from the Reframe CLI to AWS; the person never needs the AWS console or web app.

Teardown consent is always the person's, in both modes.

## 6. Code layout

Each area has its own folder, so it is clear where a change belongs:

| Folder | Holds |
|---|---|
| `src/reframe/core/` | The CLI and its commands, the run folder and records, errors, the shell helper, preflight, the background worker, status |
| `src/reframe/source/` | Reading a folder, a ZIP file or a GitHub repository, the snapshot, the S3 upload |
| `src/reframe/infrastructure/` | The Terraform runner, Neptune cluster discovery, network clean-up, and the Terraform roots and modules (`terraform/`) |
| `src/reframe/transform/` | The AWS Transform MCP client and API helper, the workspace and connector, the job driver and its answers, retrieval, and the Transform part of teardown |
| `src/reframe/report/` | The HTML report |
| `tests/` | Offline tests, in the same folders |

Later pipelines get their own folders (for example `src/reframe/claude/` for the Claude-based pipelines).

## 7. Run folder

`<workspace>/.reframe/<project>/<run>/` (the folder Reframe is run from; changed from `~/.reframe/projects/<project>/runs/<run>/` on 26 November 2026, S-14), owner-only permissions:

- `run.json`: inputs, mode, stage, status;
- `events.jsonl`: every event;
- `changes/`: intent and receipt for every AWS change;
- `decisions.json`: every answer Reframe gave and why;
- `inputs/`: the context people add, `reconcile/` and `design/`, each with a README saying what goes there;
- `outputs/`: the downloads, the manifest, the summary and the report;
- `terraform/`: the roots, saved plans and the bootstrap state;
- `teardown/`: the inventory, the consent and the deletion records.

Nothing from the run folder is committed to Git. GitHub issues, PRs and committed files never carry account IDs, ARNs, resource IDs, job IDs, profile names or bucket names.

## 8. Failures and resumption

- An expired sign-in stops the run with the login command; `reframe resume` continues it.
- An AWS refusal stops the run and keeps AWS's reason.
- A stage that fails can be rerun; changes with receipts are skipped.
- A run that stops at any point keeps what it created until `reframe teardown`.

## 9. Acceptance

Pipeline 1 is done when, run from the CLI only:

- three autonomous runs finish with no input except the AWS sign-in, one for each source form (a GitHub URL, a local folder, a local ZIP file), on any mainframe codebase;
- each downloads requirements covering every business domain and the unassigned programs, and the assessment files in section 4, stage 7, and builds the report;
- `reframe teardown` after each lists every resource, records consent and leaves a clean account: no resource tagged with the run, no workspace the run created, and no connector the run created, or, while the open question in section 10 stands, a connector reported by name whose IAM role is gone;
- one interactive run finishes with every answer sent through `reframe answer`;
- when the account has a suitable Neptune cluster, one run uses it, and teardown leaves the cluster as it was.

Reframe's builder runs one full round of these from the CLI before the PR; the owner then tests from the CLI and merges.

## 10. What spike 1 showed

- Function selection works from code, with a structured chat reply. No console is needed.
- The job's status stays EXECUTING while the optional "Add collaborators" form is open, even after every step has succeeded.
- AWS lists no job artifacts. The outputs are in the source bucket under `transform-output/<job>/`.
- Connectors outlive their workspace. After the earlier run, the connector was gone some time after its workspace was deleted. After spike 1 it was still listed, and `DeleteConnector` was refused as not authorized for the signing-in role (an earlier attempt returned HTTP 500). Open question: which permission `DeleteConnector` needs, and whether the owner's role can be given it.
- AWS Transform leaves a detached network interface in the graph's VPC after the job. Until it is deleted, the security group and subnet cannot be, and the Terraform AWS provider stopped responding twice while waiting on them.
- AWS's tag index still listed five deleted resources (a VPC endpoint and four security group rules) after teardown; each was NotFound in EC2.
- The S3 console's bucket list showed the deleted state bucket for a while after S3 itself returned 404 for it.
- AWS Transform workspaces are visible only to their members. The MCP server's identity owns everything Reframe creates, so the owner's own web-app user does not see it unless added as a collaborator.
- The AWS Transform CLI (`atx`) covers only "AWS Transform custom", not mainframe, so Reframe uses the MCP server's API client.
- From creating the workspace to the requirements being written took about 45 minutes.
