# Publish statements as PDF (ASGD-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Account Statement Generation and Delivery · runs as scheduled job · risk low

## Introduction

After statements are created, automatically publishes the text statements as a PDF so they can be delivered in that form. It serves the statement operations team and, through them, cardholders. It must always run after statement creation completes and must not block others from reading the text statements.

**User story:** As a statement operations team, I want the text statements converted to PDF after statement creation, so that statements can be delivered in PDF form.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASGD-C06-N-01**: The system shall publish the statements as a PDF automatically every time statement creation completes. (restates ASGD-REQ-F-031)
- **ASGD-C06-N-02**: The system shall convert the text statements into a PDF document while leaving the text statements available to other readers. (restates ASGD-REQ-F-032)

## Requirements

### Requirement 1: ASGD-REQ-F-031 (design note)

**Business need (ASGD-C06-N-01):** The system shall publish the statements as a PDF automatically every time statement creation completes.

**As built today:** When the statement creation job completes, the system shall start the Statement PDF Publishing job and always run its conversion step, because its return-code condition has no earlier step in the job to test.

#### Acceptance criteria

1. When the statement creation job completes, the system shall start the Statement PDF Publishing job and always run its conversion step, because its return-code condition has no earlier step in the job to test. (rules ASGD-BR-035)
2. GIVEN CREASTMT: completed; steps before the conversion in TXT2PDF1: none WHEN the scheduler processes these inputs THEN The conversion step runs; the 'COND=(0,NE)' test never skips it. (ASGD-C06-AC-01; ASGD-BR-035)

### Requirement 2: ASGD-REQ-F-032 (design note)

**Business need (ASGD-C06-N-02):** The system shall convert the text statements into a PDF document while leaving the text statements available to other readers.

**As built today:** The system shall convert the statement text file, read in shared mode, into a PDF file named AWS.M2.CARDDEMO.STATEMNT.PS.PDF, using the TXT2PDF conversion routine with browse option 'Y'.

#### Acceptance criteria

1. The system shall convert the statement text file, read in shared mode, into a PDF file named AWS.M2.CARDDEMO.STATEMNT.PS.PDF, using the TXT2PDF conversion routine with browse option 'Y'. (rules ASGD-BR-036)
2. GIVEN statement text file: AWS.M2.CARDDEMO.STATEMNT.PS holding this month's account statements WHEN the Statement PDF Publishing job processes these inputs THEN The job writes the same statements as PDF to 'AWS.M2.CARDDEMO.STATEMNT.PS.PDF'. (ASGD-C06-AC-02; ASGD-BR-036)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASGD-BR-035 | Convert statements text to PDF document | design note | WHEN the statement creation job (CREASTMT) completes, THE scheduler SHALL start the Statement PDF Publishing job, and the conversion step SHALL always run, because its return-code condition has no earlier step in the job to test. | medium | app/jcl/TXT2PDF1.JCL:24-26, app/jcl/TXT2PDF1.JCL:31-39, app/scheduler/CardDemo.ca7:494-495, app/jcl/CREASTMT.JCL:75 |
| ASGD-BR-036 | Convert statements text to PDF document | design note | THE Statement PDF Publishing job SHALL convert the statement text file (AWS.M2.CARDDEMO.STATEMNT.PS), read in shared mode, into a PDF file named AWS.M2.CARDDEMO.STATEMNT.PS.PDF, using the TXT2PDF conversion routine with browse option 'Y'. | medium | app/jcl/TXT2PDF1.JCL:24-26, app/jcl/TXT2PDF1.JCL:31-39, app/scheduler/CardDemo.ca7:494-495, app/jcl/CREASTMT.JCL:75 |

### Worked examples

- ASGD-BR-035: CREASTMT = completed; steps before the conversion in TXT2PDF1 = none → The conversion step runs; the 'COND=(0,NE)' test never skips it.
- ASGD-BR-036: statement text file = AWS.M2.CARDDEMO.STATEMNT.PS holding this month's account statements → The job writes the same statements as PDF to 'AWS.M2.CARDDEMO.STATEMNT.PS.PDF'.

## Decision tables

None.

## Design notes

- ASGD-BR-035: A scheduled job triggered by completion of the statement creation job; the conversion step runs unconditionally.
- ASGD-BR-036: A text-to-PDF conversion (any PDF library) reading the text statement output in shared, read-only mode and writing a PDF alongside it, in place of the TXT2PDF routine.

## Open questions

- SME-294: When statements are turned from text into PDF, a browse option is set to "Y", but what it means for the business is not stated. Does the new PDF process need an equivalent setting, and what should it do? (Statement operations) On ASGD-BR-036.
- SME-295: The PDF statement output (AWS.M2.CARDDEMO.STATEMNT.PS.PDF) has no standard name. What should the new system call the generated PDF statements, and how long should they be kept? (Data architecture) On ASGD-BR-036.
- DEF-114: Is this intended? The conversion step carries COND=(0,NE), which reads as 'skip if an earlier step failed', but it is the only step in the job, so the test never applies; whether a failed statement run stops the PDF depends only on the scheduler trigger. (Subject-matter expert) On ASGD-BR-036.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
