# Requirements: Publish statements as PDF (ASGD-C06)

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
