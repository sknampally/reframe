# Feature specification: Produce the catalog listing report

**Feature:** UP-C09 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C09)

As a system administrator, I want a fresh report of every CardDemo catalog entry, so that I can review the files and groups defined for the application.

Produces a fresh report of every file and data group defined for the CardDemo application. It is for system administrators reviewing what the application has defined. It must always replace the previous report rather than add to it, and must not leave a half-written report behind if listing fails.

**Acceptance scenarios:**

1. **Given** AWS.M2.CARDDEMO.LISTCAT: exists from yesterday's run, **when** the catalog listing job processes these inputs, **then** The old report is deleted before the new listing is produced. (UP-C09-AC-01)
2. **Given** Cleanup step return code: 0, **when** the catalog listing job processes these inputs, **then** A full catalog listing of AWS.M2.CARDDEMO data sets is written to AWS.M2.CARDDEMO.LISTCAT and catalogued. (UP-C09-AC-02)
3. **Given** Cleanup step return code: 8, **when** the catalog listing job processes these inputs, **then** The listing step is skipped and no report is produced. (UP-C09-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C09-N-01**: The system shall let administrators produce, on each run, a new full-detail report of every data store defined for CardDemo, replacing any earlier report and keeping no report if the listing fails. (restates UP-REQ-F-049, UP-REQ-F-050)

## Requirements

### Functional requirements

- **UP-REQ-F-049** (design note): The system shall let administrators produce, on each run, a new full-detail report of every data store defined for CardDemo, replacing any earlier report and keeping no report if the listing fails. *As built today:* The system shall first remove any earlier catalog listing report (AWS.M2.CARDDEMO.LISTCAT), so that each run produces a new report. Rules: UP-BR-055.
- **UP-REQ-F-050** (formatting): The system shall let administrators produce, on each run, a new full-detail report of every data store defined for CardDemo, replacing any earlier report and keeping no report if the listing fails. *As built today:* When the cleanup step ends with return code 0, the system shall list every catalog entry under AWS.M2.CARDDEMO with full detail into a new 133-byte print report (AWS.M2.CARDDEMO.LISTCAT), keeping the report if the step succeeds and deleting it if the step fails. Rules: UP-BR-056.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-055 | Produce the CardDemo catalog listing report | design note | THE catalog listing job SHALL first remove any earlier catalog listing report (AWS.M2.CARDDEMO.LISTCAT), so that each run produces a new report. | medium | samples/jcl/LISTCAT.jcl:21-26, samples/jcl/LISTCAT.jcl:27-35 |
| UP-BR-056 | Produce the CardDemo catalog listing report | formatting | WHEN the cleanup step ends with return code 0, THE catalog listing job SHALL list every catalog entry under AWS.M2.CARDDEMO with full detail into a new 133-byte print report (AWS.M2.CARDDEMO.LISTCAT), keeping the report if the step succeeds and deleting it if the step fails. | medium | samples/jcl/LISTCAT.jcl:21-26, samples/jcl/LISTCAT.jcl:27-35 |

### Key entities

None found in the source.

### Needs clarification

None.

### Decision table gaps

None.
