# Bank-of-Z end to end (MP-05)

Story MP-05 (#490), 29 November 2026. Every pipeline was run from the CLI on IBM's public [Bank-of-Z](https://github.com/IBM/Bank-of-Z) sample, with both tools, as far as each goes. This page records the time, the cost and every failure. Nothing from the run is committed: its source files carry IBM's licence notices, so this page gives numbers only. What each step does is in [how-it-works.md](how-it-works.md).

## The run

- **Source:** Bank-of-Z at commit `418a6c0` (23 November 2026), taken from GitHub by `reframe run`.
- **Tools:** AWS Transform and Claude, in autonomous mode, with a new Neptune graph.
- **Claude:** signed in with a Claude subscription. Costs below are what the same work would cost at API prices.
- **Agent limit:** raised to 900 for rule extraction.
- **Reframe:** 1.1 from `develop`, with the fixes the run found (below) made between the steps.

### What the source is

The snapshot has 724 files. The stack profile names it `mainframe`:

| Language | Files | Lines |
|---|---|---|
| COBOL (programs and copybooks) | 141 | 37,312 |
| BMS | 10 | 1,062 |
| Assembler (HLASM) | 17 | 709 |
| PL/I | 2 | 1,258 |
| JCL | 3 | 124 |
| JavaScript (the browser front end) | 10 | 2,280 |
| Java | 11 | 1,269 |
| Python | 4 | 1,080 |

The package check (MP-03), before the upload:

- 173 files are mainframe source by AWS Transform's table of extensions or by their content.
- 537 have an extension AWS Transform's table does not name, mostly YAML, Markdown, Jinja templates and scripts. 32 of them look like mainframe source all the same: JCL inside `.j2` templates.
- The 2 PL/I files end in `.pli`, which AWS Transform's table does not name.
- 17 files hold something other than their extension says: IMS DBD and PSB definitions in `.asm` files.
- 19 files are not text.
- The CICS definitions are IBM's resource-builder YAML (read since MP-02). There is no catalog listing, IMS Stage 1 or CA-7 report.

## Time and cost

| Step | Time | Claude, at API prices | Result |
|---|---|---|---|
| Preflight and the Neptune choice | 13 s | – | – |
| AWS resources (Terraform) | 9 min | – | 33 resources |
| AWS Transform's job, download and report | 35 min | – (AWS bills its own service) | 12 business functions in 5 domains, 679 requirements |
| Claude: preflight, assess, map | 3 + 15 + 15 min | $1.02 + $6.62 + $7.35 | an inventory, a risk assessment, the dependency map |
| Claude: rule extraction | 63 min, stopped at the usage limit; 33 s after the reset | $54.17 | 299 rules; see failure 1 |
| Claude: requirements, graph, report | 14 + 21 + 0 min | $4.71 | 205 of the 299 rules cited by Claude's requirements, in 9 domains |
| The comparison | 10 min | $3.05 | 429 pairs of rules |
| The reconciliation, round 1 | 50 min | $70.42 | see below |
| Teardown | 35 min | – | everything but one item deleted; see failure 4 |
| The design, round 1 | 23 min | $16.63 | see below |
| The exports (xlsx, Jira, Azure DevOps) | 3 s | – | see below |

AWS Transform was done 44 minutes after the start. Claude stopped at its five-hour usage limit 1 hour 46 minutes in, and was resumed 3½ hours later, after the reset. Both assessments and the comparison were done 6 hours after the start. The steps ran for about 4 hours in all, over 12 hours from the start to the design's end, with the waits between them. Claude's work over the whole run came to about $164 at API prices.

### What each step produced

- **The reconciliation.** 862 rules went in: 299 from Claude and the rest from AWS Transform. 33 were agreed by both tools. The estimate was 87 batches, 22 to 66 minutes and $44 to $100. Of the 403 units decided against the code, 284 were kept, 99 merged, 6 rewritten and 11 rejected, and 3 left for an SME. It wrote 941 recommended rules and 780 recommended requirements, which cite every rule but one. It flagged 180 possible defects. The SME list has 211 questions, from 250 before duplicates were merged.
- **The design.**
  - 10 legacy screens (BMS maps) with 370 fields, linked by 43 links, 35 transactions and 16 returns.
  - 13 journeys in 3 domains.
  - 11 modern screens, mapping 238 legacy fields and actions: 82 kept, 97 merged, 12 split and 47 dropped.
  - 115 capabilities: 24 online, 46 scheduled jobs and 45 services. All are *draft*, since no function was signed off.
  - 1,110 acceptance criteria, 28 data contracts, 83 decision tables with 77 gaps, and about 1,200 golden cases.
  - An order of replacement in 3 waves.
- **The exports.**
  - The workbook (`--to xlsx`): 780 requirements, 941 rules, 487 decision-table rows and the SME list's 391 items.
  - Jira: 12 epics and 115 stories with 1,110 acceptance criteria.
  - Azure DevOps: 12 features and 115 stories.

## What went wrong

### 1. Claude's usage limit during rule extraction (fixed in MP-06, #503)

The subscription's five-hour usage limit stopped rule extraction after 63 minutes. The plugin had covered all 51 shards, but 79 of its 529 agents were refused at the limit. So 37 of the 51 highest-priority (P0) rules got no verdict from the plugin's two-judge check, and its data-object catalog came back empty. The run showed three defects in Reframe:

- **The gaps were accepted.** The plugin's result listed the two phases it had skipped, and Reframe took the step as done because no shard was missing. Now a skipped phase makes the step incomplete, and the follow-up resumes the plugin's own workflow, so only the refused agents run again.
- **The resume did not say the limit had reset.** Claude answered that it would resume after the reset time, which had already passed. The resume prompt now says the limit has reset and to finish the step.
- **The tokens were recorded as 0.** A step stopped at the limit has an empty last usage. Reframe now counts the whole session's tokens, agents included.

This run went on with the gaps. Its 37 unchecked P0 rules went into the reconciliation, which decided them against the code like every other rule, and Claude's model has no data objects. A run with MP-06 finishes both phases before it goes on.

### 2. The design held the terminal (fixed in MP-07, #505)

`reframe design` ran its round in the terminal, unlike the assessment and the reconciliation. It now runs in a background worker, `reframe status` shows its stage, and `reframe resume` finishes a round that stopped part-way.

### 3. Teardown held the terminal (fixed in MP-08, #507)

Teardown waited 32 of its 35 minutes for AWS to release the graph loader's network interfaces, with the terminal held. Now the consent stays in the terminal and the deleting runs in a background worker, which acts only on the consent the terminal recorded, and only once.

### 4. AWS refused to delete the connector (not a Reframe defect)

AWS refused `DeleteConnector` for the account: the sign-in's role was not allowed that call. Reframe tried once, recorded the refusal and went on, as designed. The connector is left, but its IAM role was deleted with the rest, so it can reach nothing. Every other resource was deleted, and the check after teardown found nothing else left. Deleting the connector needs a role that is allowed `DeleteConnector`.

### 5. Gaps the run measured (new stories)

- **The web front end is not designed (MP-09).** Bank-of-Z has a browser front end beside its BMS screens: 10 HTML pages and their scripts, which call the programs through z/OS Connect. Claude's map read them. On a mainframe codebase the design reads only the BMS maps, so the modern screens cover the 3270 screens and not the browser's pages. *Fixed in MP-09: the pages are read beside the maps, and each page's calls are followed through z/OS Connect to the programs they reach ([pipeline-4.md](pipeline-4.md), D1).*
- **The DB2 tables come from copybooks only (MP-10).** The `CREATE TABLE` statements are in two JCL templates (`.j2`), which the design's data contracts do not read. The 28 contracts come from copybooks, including the DB2 host-variable copybooks, so the tables' keys and SQL types are not in the package. *Fixed in MP-10: the four tables are read from the templates with their keys (unique indexes) and SQL types, matched to their host-variable copybooks, with the differences named ([pipeline-4.md](pipeline-4.md), D6).*

## What was not tried

- A second reconciliation round with reviewers' marks or SME answers, and a design round with context. Both were proven on CardDemo.
- `reframe publish`.
- Amazon Bedrock, which waits for security clearance.
- Running the plugin's two skipped phases again on this run.
