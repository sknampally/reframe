# Modernization Brief: demo

A recorded example for Reframe's offline tests (P2-16), made up by hand: no real run wrote it.
Inputs: ASSESSMENT.md, topology.json, BUSINESS_RULES.md, PREFLIGHT.md, INTENT.md (all 2026-11-30).

## 1. Objective

Move the demo card system from COBOL batch and CICS screens to a web application with a service back end, because the
people who know the COBOL are leaving.

## 2. Target Architecture

```mermaid
C4Container
  Container(web, "Web front end", "React with TypeScript")
  Container(api, "Card service", "Java 21 with Spring Boot")
  ContainerDb(db, "Accounts", "PostgreSQL")
  Rel(web, api, "calls")
  Rel(api, db, "reads and writes")
```

| Legacy component | Target component |
|---|---|
| PROG1 (credit limit check) | Card service |
| JOB1 (nightly interest) | Scheduled job in the card service |

**Target versions**

| Component | Version | Support ends | Checked | Status |
|---|---|---|---|---|
| Java | newest LTS | | | unverified |
| PostgreSQL | newest stable | | | unverified |

## 3. Phased Sequence

Phase 1 is a pilot, and this brief is a hypothesis: what the pilot finds is expected to revise it.

```mermaid
flowchart LR
  P1[Phase 1: credit limit] --> P2[Phase 2: interest]
```

#### Phase 1 — Credit limit
Command: /code-modernization:modernize-transform
Modules: PROG1
Scale: S
Risk: Low; the rule is direct and covered by RULE-001
Entry criteria:
- [ ] baseline recorded in `analysis/demo/BASELINE.md`
Exit criteria:
- [ ] RULE-001 proven equivalent

#### Phase 2 — Interest
Command: /code-modernization:modernize-transform
Modules: JOB1
Scale: M
Risk: Medium; the rounding of negative interest is open (RULE-002)
Entry criteria:
- [ ] RULE-002 confirmed by finance
Exit criteria:
- [ ] interest postings match the legacy run for one month of sample data

## 4. Business Walkthroughs

| Persona | What happens | Legacy modules | Phase |
|---|---|---|---|
| Cardholder | A purchase over the limit is declined | PROG1 | 1 |

## 5. Behavior Contract

- RULE-001: a purchase over the credit limit is declined (High confidence).

## 6. Validation Strategy

Characterization tests for Phase 1; a dual-execution diff for Phase 2.

## 7. Open Questions

- [ ] Which rounding mode does finance expect for negative interest? (RULE-002)
- [ ] Pin the Java and PostgreSQL versions before Phase 1.

## 8. Approval Block

```
Approved by: ________________  Date: __________
Approval covers: Phase 1 only | Full plan
```
