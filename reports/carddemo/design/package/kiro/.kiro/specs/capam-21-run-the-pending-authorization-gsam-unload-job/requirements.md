# Requirements: Run the pending authorization GSAM unload job (CAPAM-C21)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of CAPAM-C17 Extract pending authorizations to summary and detail files.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as scheduled job · risk medium

## Introduction

A scheduled job runs the pending authorization extract into the standing summary (root) and detail (child) files kept for recovery. It must write only to those existing files and must never delete them, whatever the outcome.

**User story:** As an operations analyst, I want a batch job that unloads the pending authorization database to existing root and child GSAM files, so that pending authorizations are available in those files for recovery.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C21-N-01**: The system shall extract all pending authorization summaries and their authorizations into the standing summary and detail recovery files, without stopping online use of the data. (restates CAPAM-REQ-F-177)
- **CAPAM-C21-N-02**: The system shall write only to recovery files that already exist, with no other job writing to them at the same time, and shall keep them whether the run succeeds or fails. (restates CAPAM-REQ-N-012)

## Requirements

### Requirement 1: CAPAM-REQ-F-177 (design note)

**Business need (CAPAM-C21-N-01):** The system shall extract all pending authorization summaries and their authorizations into the standing summary and detail recovery files, without stopping online use of the data.

**As built today:** The system shall run the unload program (DBUNLDGS) as an IMS batch program with program specification DLIGSAMP, reading the pending authorization database and its index in shared mode and writing summary records to the root file AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM and detail records to the child file AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM.

#### Acceptance criteria

1. The system shall run the unload program (DBUNLDGS) as an IMS batch program with program specification DLIGSAMP, reading the pending authorization database and its index in shared mode and writing summary records to the root file AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM and detail records to the child file AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM. (rules CAPAM-BR-193)
2. GIVEN pending authorization database: 1 summary with 2 authorization details WHEN the Pending Authorization GSAM Unload job processes these inputs THEN 1 summary record goes to the ROOT.GSAM file and 2 detail records go to the CHILD.GSAM file. (CAPAM-C21-AC-01; CAPAM-BR-193)

### Requirement 2: CAPAM-REQ-N-012 (design note)

**Business need (CAPAM-C21-N-02):** The system shall write only to recovery files that already exist, with no other job writing to them at the same time, and shall keep them whether the run succeeds or fails.

**As built today:** The system shall use the root and child output files only if they already exist, holding them exclusively and keeping them whether the job succeeds or fails.

#### Acceptance criteria

1. The system shall use the root and child output files only if they already exist, holding them exclusively and keeping them whether the job succeeds or fails. (rules CAPAM-BR-194)
2. GIVEN AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM: exists; job result: abends WHEN the Pending Authorization GSAM Unload job processes these inputs THEN The root and child files are kept, not deleted. (CAPAM-C21-AC-02; CAPAM-BR-194)
