# Business Function Discovery — Delivery Package

This package contains the business-function decomposition of the analyzed
mainframe application: an interactive viewer for exploring the results, and
machine-readable exports for downstream tooling.

## How to open the viewer

**Easiest way:** double-click `index.html` (or open it from your browser's
File → Open menu). The viewer works directly from the filesystem — no
server, no installation, no network access needed.

**If the page stays blank** (some managed/enterprise browsers block pages
opened from local files), start the bundled mini-server instead:

1. If you received this package as a `.zip`, extract it fully first —
   the viewer does not work from inside an unextracted zip.
2. Open a terminal / command prompt **in the extracted package folder**
   (the folder containing `index.html` and this README). On Windows
   Explorer: type `cmd` in the address bar of that folder and press Enter.
   On macOS Finder: right-click the folder → Services → New Terminal at
   Folder (or `cd` to it).
3. Run ONE of the following — they are the same program, the name of the
   Python command just varies by system:

   ```
   python app/serve.py       # most Windows setups
   python3 app/serve.py      # most macOS / Linux setups
   py app/serve.py           # Windows with the Python launcher
   ```

   To pick a specific port, append it: `python app/serve.py 8080`.

4. Your browser opens automatically at `http://127.0.0.1:8000` (or the
   printed URL). When you are done, stop the server with `Ctrl-C` in the
   terminal.

Requirements: any Python 3.8 or newer — nothing to install, the server
uses only Python's standard library. Check what you have with
`python --version` (or `python3 --version`). The server is local-only: it
listens on 127.0.0.1 and is not reachable from other machines.

## What is in this package

| Path | Description |
|---|---|
| `index.html` | The viewer entry point — open this. |
| `README.md` | This file. |
| `business_function.csv` | One row per data path (spreadsheet-friendly summary; columns below). |
| `business_domains.json` | The business domains you can edit: one entry per business domain with its name and description, not the two groups (see Key concepts). This file can be edited and re-uploaded in chat to replace the domain list. |
| `app/` | The self-contained viewer: the application (`app.js`, `app.css`), the optional localhost launcher (`serve.py`), and the data it renders (`app/data/` — manifest, per-business-function and per-data-path payloads, search indexes, coverage census, the program / resource / launcher index parts under `app/data/program/`, `app/data/resource/`, `app/data/launcher/`, the field-level matrices under `app/data/rfields/` and `app/data/bfields/` when the run traced fields, UI text catalogs). Loaded by `index.html`; internal format, not meant to be read or edited directly. |
| `reports/business_domains/<business-domain-name>/<business-function-name>.json` | Per-BF machine-readable decomposition — one file per business function, grouped into one folder per business domain. The folder is named after the slugified domain name (e.g. `card-servicing/`), the file after the slugified business function name (e.g. `transaction-recording-and-reporting.json`). |
| `reports/business_domains/technical/` | The group of business functions that do technical support work (see Key concepts). It is counted in the viewer's Business Domains figure; the folder is absent when it holds no business function. |
| `reports/business_domains/unclassified/` | The group of the other business functions that are not in a business domain (see Key concepts). This folder is not a business domain — it is not counted as one — and it is absent when it holds no business function. |
| `reports/coverage_report.json` | Coverage totals and per-program detail (schema below). |

Keep the layout intact: the viewer resolves its data relative to the package
root, so moving or renaming files under `app/` breaks it.

## Key concepts

- **Business Domain** — a group of related business functions (for example
  card servicing, or transaction processing). Every business function
  belongs to exactly one business domain or to one of two groups, listed
  after the business domains. The first holds support work, such as moving,
  copying or monitoring data, that writes little business data (folder
  `technical/`); it is counted in the viewer's Business Domains figure. The
  second holds every other business function in no business domain: none
  fitted it, or the run produced no business domains (folder `unclassified/`); it is not a business domain and is not
  counted as one. The viewer shows each group under its own name; a group with
  no business functions is not shown.
- **Business Function (BF)** — one business capability, composed from the
  data paths that implement it.
- **Data Path (DP)** — one traced flow through the code: an entry point
  (transaction, job, or call) through the programs it executes to the data
  it finally reads or writes.
- **Exit** — a resource (dataset, table, queue, screen, report, transfer or
  boundary call) that one of a data path's terminal writes reaches. A path
  lists every exit in rank order (persistent datastores and queues first,
  screens last); the CSV `terminal_target` column is the first ranked exit.
- **Traced LOC** — the number of distinct source lines evidenced along a
  data path (union per program, deduplicated across a business function),
  from the underlying code analysis — not the raw file size. **Analyzed LOC**
  is the raw size: the physical line count of every file the code analysis
  catalogued, whether or not it reached a data path.
- **Program, Resource and Launcher pages** — one page per program, per
  resource and per launching identity (a transaction code or a scheduler
  task), listing the data paths and business functions that touch it.
- **Fields** — the record slots of a resource (a byte range of its record,
  else a DB2 column) and which programs read (`R`), write (`W`) or both
  (`RW`) each of them, as traced by the code analysis. Present only when the
  run traced accesses at field grain: a package without field-level tracing
  has no Fields tab and no Fields section at all, and a run that traced
  fields but found none for a business function shows one line saying so.

## Using the viewer

- **Landing page** — the business functions at a glance, with the Analyzed
  LOC and Traced LOC tiles for the whole codebase; click through to one to
  explore it.
- **Business function page** — its data paths (with program names, category
  and quality), the connections between them, its interfaces with other
  business functions, and — when the run traced fields — a Fields tab: one
  row per resource its data paths touch at field grain, each expanding to
  that resource's field × program matrix over this business function's paths.
- **Data path page** — the traced program/resource graph with evidence and
  exits in the sidebar; double-click a program, resource or launcher node to
  open its page.
- **Program, Resource and Launcher pages** — everything that touches one
  program (its data paths with an `entry` marker, resources, launches,
  schedule), one resource (data paths, programs, a Fields section when the
  run traced fields — the field × program matrix, with the columns switchable
  to data paths —, interfaces) or one launcher
  (the paths it starts, the programs it starts, the jobs it runs, the
  scheduler's facts); every name on these pages is a link.
- **Search** — business functions, data paths, programs, resources
  (datasets, tables, queues, screens, reports), launchers (transaction codes,
  scheduler tasks) and interfaces, from the box in the header.
- **Coverage** — how much of the analyzed evidence reached a data path,
  including the unclassified-program census.
- **Language** — the package is delivered in a single language; any entry
  that was not translated is shown in English.

## `business_function.csv` columns

The column names below are the ones used in this package's CSV; the cell text
is in the language of this package.

| Column | Meaning |
|---|---|
| `bf_name`, `bf_id`, `bf_description` | The owning business function (name, stable id, one-line description). |
| `path_name`, `path_id`, `dp_description` | The data path (name, stable id, one-line description). |
| `category` | The path's classification (e.g. online transaction, batch job). |
| `entry_point` | Where the path starts — the launching transaction, job or program and, in parentheses, how it is started (`CARDFILE (jcl)`, `CAVW (cics_transaction)`); the scheduler task and its scheduler when the path is scheduler-launched (`CLOSEFIL — DAILY-TransactionBackup (Control-M)`). Empty when the launcher could not be resolved. |
| `terminal_target` | The first ranked exit — the name of the resource (dataset, queue, screen, report, transfer, called program) the path's highest-ranked terminal write reaches. The full list of exits is in the per-BF JSON `exits[]`. |
| `program_count` | Number of programs participating in the path. |
| `loc` | Traced LOC for the path (see Key concepts). |
| `missing_file_count` | Source files referenced by the path but absent from the analyzed input. |
| `bd_id` | The fourth column: the stable id of the business domain the owning business function belongs to — the domain whose folder holds the per-BF JSON file; `BD-technical` or `BD-unclassified` for a business function in one of the two groups (see Key concepts). |
| `bd_name` | The fifth column: the name of that business domain, in the language of this package; the group's name, as the viewer shows it, for a business function in one of the two groups (see Key concepts). |
| `bd_description` | The sixth column: the description of that business domain, in the language of this package. |

## `reports/` schemas (machine-readable contract)

The JSON field names below are the ones used in this package's files.

- **`business_domains.json`** (at the package root, beside
  `business_function.csv`) — the business domains. `{document_version, domains[]}`;
  each domain carries `name` and `description`. The two groups are not
  listed: the document holds only the business domains you can edit. A
  domain with no business functions is listed, but has no folder under
  `reports/business_domains/`.
  This is the same document you can edit and re-upload in chat to replace the
  domain list.
- **`business_domains/<business-domain-name>/<business-function-name>.json`** —
  one file per business function, in the folder of the business domain it
  belongs to (`technical/` or `unclassified/` for the two groups); the folder is named after the
  slugified domain name and the file after the slugified business function
  name (e.g. `card-servicing/transaction-recording-and-reporting.json`).
  `{schema_version, run_id, business_functions[]}`;
  the single business function carries `bf_id`, `name`, `description`,
  `business_domain_id` (its domain's stable id), `quality_summary`, and its
  `data_paths[]` with their reads/writes, exits, trigger, quality profile and
  grouped evidence (`evidence.slices[]`). These per-BF mini-monoliths are the
  primary integration surface for downstream tooling; enumerate them by
  reading every `*.json` one folder below `business_domains/`.
- **`coverage_report.json`** — top-level fields `schema_version`, `run_id`,
  `totals`, `programs`. `totals` counts program evidence by outcome
  (`initial`, `used`, `unaccounted`, `pruned`, `unsupported_language`, `in_error`,
  `unrecognized_sinks_only`,
  `duplicated`); `programs` splits per-program detail into `supported` and
  `unsupported_language`.

Run metadata (run id, generation time, language) lives in these exports and
in `app/data/manifest.js` — this README is deliberately identical across
runs in the same language.

## Troubleshooting

- **Blank page after double-clicking `index.html`** — your browser policy
  blocks local scripts; follow the mini-server steps in "How to open the
  viewer" above.
- **`python` is not recognized / command not found** — try `python3` or
  `py` instead (step 3 above); if none exists, install Python 3 from
  python.org or your IT-approved software catalog.
- **"This package requires BFD viewer version …" screen** — the package was
  produced by a pipeline whose data schema is newer or older than this viewer; use the
  viewer shipped inside the same zip (never mix `app/` across packages).
- **Anything under `app/` looks unreadable** — that is expected; `app/` is
  the viewer's internal format. The supported machine-readable surface is
  `reports/` and the root CSVs.
