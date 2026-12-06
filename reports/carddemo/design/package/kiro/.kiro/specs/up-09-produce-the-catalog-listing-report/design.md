# Design: Produce the catalog listing report (UP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Produces a fresh report of every file and data group defined for the CardDemo application. It is for system administrators reviewing what the application has defined. It must always replace the previous report rather than add to it, and must not leave a half-written report behind if listing fails.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-055 | Produce the CardDemo catalog listing report | design note | THE catalog listing job SHALL first remove any earlier catalog listing report (AWS.M2.CARDDEMO.LISTCAT), so that each run produces a new report. | medium | samples/jcl/LISTCAT.jcl:21-26, samples/jcl/LISTCAT.jcl:27-35 |
| UP-BR-056 | Produce the CardDemo catalog listing report | formatting | WHEN the cleanup step ends with return code 0, THE catalog listing job SHALL list every catalog entry under AWS.M2.CARDDEMO with full detail into a new 133-byte print report (AWS.M2.CARDDEMO.LISTCAT), keeping the report if the step succeeds and deleting it if the step fails. | medium | samples/jcl/LISTCAT.jcl:21-26, samples/jcl/LISTCAT.jcl:27-35 |

### Worked examples

- UP-BR-055: AWS.M2.CARDDEMO.LISTCAT = exists from yesterday's run → The old report is deleted before the new listing is produced.
- UP-BR-056: Cleanup step return code = 0 → A full catalog listing of AWS.M2.CARDDEMO data sets is written to AWS.M2.CARDDEMO.LISTCAT and catalogued.
- UP-BR-056: Cleanup step return code = 8 → The listing step is skipped and no report is produced.

## Decision tables

None.

## Design notes

- UP-BR-055: Delete or overwrite the previous inventory report before generating a new one; in the new application this is an inventory query over the data platform's catalog or infrastructure state, written atomically.

## Open questions

None.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).