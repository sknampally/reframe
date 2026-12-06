<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/readme/logo-dark.svg" />
    <img src="docs/images/readme/logo-light.svg" alt="Reframe logo" width="88" height="88" />
  </picture>
</p>

<h1 align="center">Reframe</h1>

<p align="center">
  <b>From legacy source to reviewed requirements, business rules and a design to build from.</b>
  <br />
  <sub>Tested end to end on mainframe COBOL and CICS, and live on Java and .NET web applications with Claude only. PHP is tested offline.</sub>
</p>

<p align="center">
  <a href="https://github.com/sknampally/reframe/actions/workflows/ci.yml"><img src="https://github.com/sknampally/reframe/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI" /></a>
  <a href="https://github.com/sknampally/reframe/tags"><img src="https://img.shields.io/github/v/tag/sknampally/reframe?sort=semver&label=version&color=2f5d8a" alt="Version" /></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.10%20%E2%80%93%203.13-2f5d8a" alt="Python 3.10 to 3.13" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2f5d8a" alt="MIT License" /></a>
  <a href="docs/pipeline-3.md#81-the-accuracy-audit-p3-11"><img src="https://img.shields.io/badge/audited%20accuracy-91%25%20of%20rules-2f5d8a" alt="Audited accuracy: 91% of sampled rules correct" /></a>
  <a href="https://sknampally.github.io/reframe/"><img src="https://img.shields.io/badge/example%20output-CardDemo-2f5d8a" alt="Example output: CardDemo" /></a>
</p>

<p align="center">
  <a href="https://sknampally.github.io/reframe/"><b>Example output</b></a>
  &nbsp;·&nbsp;
  <a href="docs/why-reframe.md">Why Reframe</a>
  &nbsp;·&nbsp;
  <a href="#quick-start">Quick start</a>
  &nbsp;·&nbsp;
  <a href="#how-it-works">How it works</a>
  &nbsp;·&nbsp;
  <a href="docs/guide.md">The guide</a>
  &nbsp;·&nbsp;
  <a href="CHANGELOG.md">Changelog</a>
  &nbsp;·&nbsp;
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/readme/review-dark.png" />
  <img src="docs/images/readme/review-light.png" alt="The reconciled review of AWS's CardDemo: rules to check first, each with its confidence, worked examples, how it was decided, and the source lines behind it quoted on the rule, linked to that program's page under Source code" width="100%" />
</picture>

Reframe reads a legacy codebase and tells you, in plain words a business can review, what it does. It assesses the code with Claude's [code-modernization plugin](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-modernization), and with AWS Transform as well if you have it, then checks every business rule against the source code itself. From that it designs the modern application, down to a package an AI coding tool can build from.

Reframe works out what the codebase is first, its *stack profile*, and picks its tools and readers from it:

| Family | Tools | How the design reads screens, flow and data | Proven |
|---|---|---|---|
| **Mainframe:** COBOL, PL/I, JCL, CICS, BMS, IMS | Claude's assessment and AWS Transform's, reconciled | Exact readers with no model: BMS maps, CICS transfers and definitions (CSD or resource-builder YAML), copybooks | **End to end** on AWS's CardDemo |
| **Java:** Java, JSP, JSF, Groovy, Kotlin | Claude only: AWS Transform writes requirements only for the mainframe | The general reader: views, fields and actions by a checked Claude step; links from routes and patterns; SQL DDL with no model, entities by a checked step | **Live** on JPetStore 6, Claude only ([results](docs/any-legacy.md)) |
| **.NET:** C#, VB.NET, ASP.NET, Razor | Claude only | The general reader, with the MVC and Web Forms conventions | **Live** on eShopModernizing, Claude only ([results](docs/any-legacy.md)) |
| **Web scripts:** PHP, Perl, Ruby, Python, classic ASP | Claude only | The general reader | Offline, on small fixtures |
| **Front end, native, 4GL, mixed** | Claude only | The general reader | **Not yet:** they run, unproven |

A codebase with no screens (a batch system, a service or a library) gets its specifications, golden datasets, package and backlog without journeys, screens or a prototype. Both live codebases were also built in another language from the package alone, as a test of the package ([the results](docs/any-legacy.md)).

It is for modernization teams, architects and the business people who have to say "yes, that is what the system does" before anything is rebuilt.

## Why Reframe

- **Two assessments, one answer.** AWS Transform and Claude assess the same snapshot. Where they agree, the rule stands; where they don't, Claude decides against the source code, and Reframe checks that every line it cites exists.
- **Evidence, not opinion.** Every recommended rule cites the source lines behind it, with a confidence Reframe sets from what it checked, its kind, worked examples and any possible defect.
- **Measured.** On CardDemo, 51 of 56 sampled rules were judged correct (91%) by two independent model judges, with the disputes settled by a person. A [pack for a mainframe expert](docs/pipeline-3.md#813-a-mainframe-experts-own-check-sc-06) lets someone independent check the same sample.
- **Built to hand over.** Final specifications with acceptance criteria, data contracts and golden datasets, an AI-DLC package for Kiro, Claude Code or Spec Kit, and a backlog for Jira or Azure DevOps, every ID traced back to the legacy source.
- **People decide.** Reviewers mark *Agree*, *Needs change* or *Question*, answer the SME list and sign off by function; the next round redoes only what they touched.

### Why not run AWS Transform or Claude's plugin directly?

Reframe drives both tools — and closes the gap between *raw model output* and *something engineering, security, and business owners can sign off and rebuild from*:

| Question | Running either tool alone | With Reframe |
|---|---|---|
| **Can you trust one tool?** | CardDemo had **220 AWS-only** and **50 Claude-only** rules; Bank-of-Z had **only 33 of 862** match directly | Reconciles both against one immutable **SHA-256 snapshot** (**26/26** reconciled audit rules accurate) |
| **Do cited rules actually run?** | Models emit dead code (`TYPRUN=SCAN`, unreachable branches) and rate weak rules "high" | Checks every `file:line`, quoted example, and **execution reachability**; sets `high`/`medium`/`low` from facts |
| **What about non-mainframes & limits?** | AWS Transform writes rules for **mainframe only**; plugin runs can skip phases on 5-hr limits | Detects stack via `stack-profile.json`; `reframe resume` finishes skipped phases without redoing work |
| **How do teams review & prove parity?** | Separate exports with no SME loop, prototype, or test datasets | HTML review workbooks, deduplicated SME CSV, clickable prototype, **AI-DLC package**, and `golden/` equivalence tests |
| **Does code stay inside AWS & Claude?** | Yes — though teams still build ad-hoc glue scripts | **Zero SaaS or external telemetry** (`110` Python files, `3` deps: `mcp`, `PyYAML`, `rich`); calls only your local `aws`, `claude` (or `--auth bedrock`), and `terraform` |

Read the full comparison and security FAQ: **[Why Reframe instead of AWS Transform or Claude alone](docs/why-reframe.md)**.

## From green screen to a design

<table>
  <tr>
    <th width="50%">The legacy screen, drawn from its BMS source</th>
    <th width="50%">The modern screen Reframe designs from it</th>
  </tr>
  <tr>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/images/readme/before-dark.png" />
        <img src="docs/images/readme/before-light.png" alt="CardDemo's 3270 sign-on screen, drawn by Reframe from the BMS map with no model" width="100%" />
      </picture>
    </td>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/images/readme/after-dark.png" />
        <img src="docs/images/readme/after-light.png" alt="The modern Sign in screen in Reframe's clickable prototype, with each field's rule and keyboard behaviour" width="100%" />
      </picture>
    </td>
  </tr>
</table>

Every legacy field, key and message is mapped to what replaces it, and the prototype shows each modern screen beside the one it replaces. The design page sums it up:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/readme/design-dark.png" />
  <img src="docs/images/readme/design-light.png" alt="The design page for CardDemo: 21 legacy screens, 20 modern screens, 17 journeys, 683 legacy items mapped, 154 capabilities, 1,136 requirements and 1,503 acceptance criteria" width="100%" />
</picture>

**See what it makes before you run it:** the [example output for CardDemo](https://sknampally.github.io/reframe/carddemo/) (AWS's sample, 44 COBOL programs), from one run end to end: every review, the prototype, the design and the package, to click through. It is a showcase of the results, not a hosted service: Reframe runs on your own machine, on your own code. It is also in this repository: clone it and open `reports/carddemo/index.html`.

## What it makes

- **Business reviews:** domains, business functions, capabilities, requirements, business rules and open questions, from overview down to each rule. Reviewers mark *Agree*, *Needs change* or *Question* and send their marks back.
- **Rules checked against the code:** each recommended rule cites the source lines that back it. Each has a confidence Reframe sets from what it checked, a kind and worked examples. Possible defects are noted.
- **The code behind the review:** every source file in full, with the rules that cite it marked on their lines, how much of each program the rules explain, and what it connects to (transactions, jobs, programs, screens, files and Db2 tables), with AWS Transform's own analysis of the code beside Reframe's. Every program and citation in the reviews opens it.
- **One SME list:** every question the code cannot settle, with the rules it holds up, to answer and feed back into the next round.
- **The design:** legacy screens and how they connect, user journeys, modern screens with every legacy field mapped, and a clickable prototype beside the legacy screens. A final specification for every capability, with acceptance criteria and data contracts.
- **An AI-DLC package:** the specifications in Kiro, Claude Code and Spec Kit form, with every ID traced back to the legacy source, a golden dataset per capability for equivalence tests, and a `START-HERE.md` for the team that builds it.
- **Exports:** the reconciled results as one Excel workbook, and the design as a backlog for Jira or Azure DevOps.

<details>
<summary><b>AWS Transform and Claude, side by side</b></summary>
<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/readme/compare-dark.png" />
  <img src="docs/images/readme/compare-light.png" alt="The comparison page: AWS Transform's and Claude's domains, functions, capabilities, requirements, rules and open questions for the same CardDemo snapshot" width="100%" />
</picture>

Both tools assess the same snapshot. The comparison shows where they agree and where each found something the other did not; the reconciliation settles every difference against the code.

</details>

<details>
<summary><b>The code behind the review</b></summary>
<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/readme/code-dark.png" />
  <img src="docs/images/readme/code-light.png" alt="A program's page: its lines and how many of them the rules cite, AWS Transform's figures for it (lines of code, complexity, how much its rules cover, its business function), and what it connects to, drawn as a graph and listed with the line that shows each link and whether Reframe, AWS Transform or both found it" width="100%" />
</picture>

Each source file has a page in the report: the file in full, an outline, the rules that cite it marked on their lines, and what no rule explains yet. What a program connects to is read from the source with no model, and AWS Transform's own dependency analysis is merged in, each link marked by who found it. See [the code behind the review](docs/code-pages.md).

</details>

## How it works

[How Reframe works](docs/how-it-works.md) explains it in two pages: the four pipelines, traceability from a line of legacy code to a test, and where reviewers' marks live and how they come back.

![How a Reframe run works: the snapshot, the two assessments side by side, the reports, the reconciliation against the source code, the design, sharing and teardown](docs/images/reframe.svg)

| Step | Command | What happens |
|---|---|---|
| Assess | `reframe run` | One snapshot of the source is assessed by Claude's plugin, and by AWS Transform alongside it if you choose. Each gets a business review. |
| Reconcile | `reframe reconcile` | Claude checks every rule the tools don't describe the same way against the source code. Reframe checks that each cited line exists. Out come recommended rules, requirements and one SME list. |
| Design | `reframe design` | Journeys, modern screens, the prototype, final specifications, golden datasets and the AI-DLC package. A later round redoes only what new context touches. |
| Share (optional) | `reframe publish`, `reframe export` | A copy cleaned of your account's identifiers, to a folder, your AWS account or GitHub Pages; a workbook; a backlog. |

Every step is recorded before it starts and confirmed after it ends, so a run that stops (an expired sign-in, say) continues with `reframe resume` without repeating work. When Claude's usage limit is reached, the run waits for it to reset and continues by itself.

## Quick start

You need macOS or Linux (on Windows, WSL2), Python 3.10 or later and [uv](https://docs.astral.sh/uv/).

```bash
uv tool install "git+https://github.com/sknampally/reframe@v1.2.0"
```

### With Claude only

You need [Claude Code](https://docs.anthropic.com/en/docs/claude-code), signed in with your Claude subscription (or `--auth api-key` with an Anthropic API key, or `--auth bedrock`). You don't need an AWS account.

```bash
reframe setup --tools claude
```

```bash
reframe run --tools claude --source https://github.com/aws-samples/aws-mainframe-modernization-carddemo
```

```bash
reframe reconcile
```

```bash
reframe design --open
```

<details>
<summary><b>With AWS Transform as well</b></summary>
<br />

You also need an AWS account where AWS Transform is available, with an AWS CLI profile that signs in through IAM Identity Center. `reframe setup` checks the rest and offers to install it: the AWS CLI, Terraform and the AWS Transform MCP server.

```bash
reframe setup
```

```bash
reframe run
```

The guided run asks for the profile, the source (a folder, a ZIP file, an S3 location or a GitHub URL) and a project name, then runs both assessments in the background. `reframe status` says where a run is and what to do next. When both are done:

```bash
reframe compare --open
```

```bash
reframe reconcile
```

```bash
reframe design --open
```

```bash
reframe teardown
```

</details>

`reframe` on its own shows your runs, the suggested next step and a menu. Run every command from one folder, your workspace: each run lives in `.reframe/<project>/<run>/` there, with `inputs/` for the context you add and `outputs/` for what Reframe makes.

## Proof on CardDemo

| | On AWS's CardDemo (44 COBOL programs, 21 screens) |
|---|---|
| Recommended business rules | 1,185, each citing its source lines; 51 of 56 sampled judged correct ([the audit](docs/pipeline-3.md#81-the-accuracy-audit-p3-11)) |
| Requirements | 1,136, in 154 capabilities (52 signed off as final) |
| Acceptance criteria | 1,503 in Given/When/Then, from the rules' worked examples |
| Golden datasets | 1,595 cases the new system must answer as the old one does ([how](docs/pipeline-4.md#d10-golden-datasets-and-equivalence-tests-p4-11)) |
| The design | 20 modern screens for 21 legacy ones, 683 legacy items mapped, 17 journeys, 40 data contracts |
| The package | Kiro, Claude Code and Spec Kit forms, with every ID traced to the legacy source; every check passed |

Everything Reframe writes is model output for people to review, and the pages say so.

## What it takes

| Step | Time | At API prices, on CardDemo |
|---|---|---|
| Claude assessment | about 2 hours | the plugin's agents, on your Claude subscription, within an agent limit you set |
| AWS Transform assessment | about 1 hour, alongside Claude | AWS charges for the job and the run's resources, until `reframe teardown`; a later run can reuse them with `--reuse <run>` instead of making its own |
| Reconciliation | 30 to 90 minutes | about $30 to $70 for a full round; a later round only what changed. With Claude only, every rule is checked: estimated $15 to $40 |
| Design | about 30 to 60 minutes | about $35 for a first round; a round that redoes every screen about $60 |
| Publish, package, export | seconds | none |

The figures are from live runs and are recorded in [docs/acceptance.md](docs/acceptance.md), [docs/pipeline-3.md](docs/pipeline-3.md) and [docs/pipeline-4.md](docs/pipeline-4.md).

## Documentation

| Read | For |
|---|---|
| [Why Reframe](docs/why-reframe.md) | Why use Reframe instead of AWS Transform or Claude's modernization plugin alone (plus Security Audit FAQ) |
| [How to run Reframe](docs/how-to-run.md) | One page from install to handover |
| [The guide](docs/guide.md) | Every step in detail: the guided run, Claude only, results, reviews, the reconciliation, the design, sharing and teardown |
| [Commands](docs/cli.md) | Every command, option and example |
| Specifications | [The AWS Transform assessment](docs/specification.md), [the Claude assessment](docs/pipeline-2.md), [the reconciliation](docs/pipeline-3.md), [the design](docs/pipeline-4.md), [sharing](docs/sharing.md), [release 1.0](docs/release-1.md), [any legacy codebase](docs/any-legacy.md) |
| [The plan](docs/plan.md) | Every story, with what done means and the results |

## Roadmap

- **Beyond the mainframe (1.1):** done: the stack profile, Claude-only runs by family, the reconciliation in the stack's words, and screens, flows, data contracts and "runs as" read for each stack, live on JPetStore 6 and eShopModernizing ([the results](docs/any-legacy.md)).
- **A second public mainframe codebase (1.1):** done: IBM's Bank-of-Z end to end, with both tools ([the results](docs/bank-of-z.md)). From it, the design now reads the web front end beside the BMS maps and the DB2 tables defined inside JCL.
- **Proof at scale:** a codebase several times CardDemo's size, and a mainframe expert's own check of the audit.
- **Later:** real legacy outputs in the golden datasets (the GnuCOBOL spike is done), and Claude on Amazon Bedrock, live ([docs/plan.md](docs/plan.md)).

## Contributing

Issues and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) says how to set up, run the offline tests and checks, and propose a change, and [SECURITY.md](SECURITY.md) how to report a problem privately. What has changed in each release is in [CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE).

The example reports describe AWS's [CardDemo](https://github.com/aws-samples/aws-mainframe-modernization-carddemo), under the Apache License 2.0; the extracts they quote stay AWS's ([notice](reports/carddemo/NOTICE.md)). Reframe is not made or endorsed by AWS or Anthropic.
