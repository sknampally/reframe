# Produce the catalog listing report (UP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk low

## Introduction

Produces a fresh report of every file and data group defined for the CardDemo application. It is for system administrators reviewing what the application has defined. It must always replace the previous report rather than add to it, and must not leave a half-written report behind if listing fails.

**User story:** As a system administrator, I want a fresh report of every CardDemo catalog entry, so that I can review the files and groups defined for the application.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C09-N-01**: The system shall let administrators produce, on each run, a new full-detail report of every data store defined for CardDemo, replacing any earlier report and keeping no report if the listing fails. (restates UP-REQ-F-049, UP-REQ-F-050)

## Requirements

### Requirement 1: UP-REQ-F-049 (design note)

**Business need (UP-C09-N-01):** The system shall let administrators produce, on each run, a new full-detail report of every data store defined for CardDemo, replacing any earlier report and keeping no report if the listing fails.

**As built today:** The system shall first remove any earlier catalog listing report (AWS.M2.CARDDEMO.LISTCAT), so that each run produces a new report.

#### Acceptance criteria

1. The system shall first remove any earlier catalog listing report (AWS.M2.CARDDEMO.LISTCAT), so that each run produces a new report. (rules UP-BR-055)
2. GIVEN AWS.M2.CARDDEMO.LISTCAT: exists from yesterday's run WHEN the catalog listing job processes these inputs THEN The old report is deleted before the new listing is produced. (UP-C09-AC-01; UP-BR-055)

### Requirement 2: UP-REQ-F-050 (formatting)

**Business need (UP-C09-N-01):** The system shall let administrators produce, on each run, a new full-detail report of every data store defined for CardDemo, replacing any earlier report and keeping no report if the listing fails.

**As built today:** When the cleanup step ends with return code 0, the system shall list every catalog entry under AWS.M2.CARDDEMO with full detail into a new 133-byte print report (AWS.M2.CARDDEMO.LISTCAT), keeping the report if the step succeeds and deleting it if the step fails.

#### Acceptance criteria

1. When the cleanup step ends with return code 0, the system shall list every catalog entry under AWS.M2.CARDDEMO with full detail into a new 133-byte print report (AWS.M2.CARDDEMO.LISTCAT), keeping the report if the step succeeds and deleting it if the step fails. (rules UP-BR-056)
2. GIVEN Cleanup step return code: 0 WHEN the catalog listing job processes these inputs THEN A full catalog listing of AWS.M2.CARDDEMO data sets is written to AWS.M2.CARDDEMO.LISTCAT and catalogued. (UP-C09-AC-02; UP-BR-056)
3. GIVEN Cleanup step return code: 8 WHEN the catalog listing job processes these inputs THEN The listing step is skipped and no report is produced. (UP-C09-AC-03; UP-BR-056)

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
