# Feature specification: Carry sensitive customer and card data through migration in clear

**Feature:** MDLBM-C08 · Master Data Loading and Branch Migration · Account Administration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (MDLBM-C08)

As a compliance officer, I want to know which sensitive customer and card values the migration export and import carry unprotected, so that the files can be secured or the handling changed.

Records that the branch migration carries customers' SSN, government ID, date of birth, EFT account and FICO score, and cards' CVV codes, without masking or encryption, from export through import. Compliance and the build team need this to secure those files or change the handling. These values must never reach anyone who should not see them.

**Acceptance scenarios:**

1. **Given** Customer SSN: 123456789; Date of birth: 1980-04-15, **when** the Branch Migration Export processes these inputs, **then** The type 'C' export record holds SSN 123456789 and DOB 1980-04-15 in readable form. (MDLBM-C08-AC-01)
2. **Given** Card CVV: 123, **when** the Branch Migration Export processes these inputs, **then** The type 'D' export record holds the value 123 in binary form, recoverable by anyone reading the file. (MDLBM-C08-AC-02)
3. **Given** SSN: 123456789; CVV code: 123, **when** the Branch Migration Import processes these inputs, **then** The customer import file holds SSN 123456789 and the card import file holds CVV 123 in clear. (MDLBM-C08-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C08-N-01**: The migration export shall carry each customer's SSN, government ID, date of birth, EFT account and FICO score, and each card's CVV code, exactly as held, without masking or encryption. (restates MDLBM-REQ-N-001, MDLBM-REQ-N-002)
- **MDLBM-C08-N-02**: The migration import shall pass the customer SSN and government ID and the card CVV code into the receiving branch's data exactly as exported, without masking or encryption. (restates MDLBM-REQ-N-003)

## Requirements

### Functional requirements

- **MDLBM-REQ-N-001** (business rule): The migration export shall carry each customer's SSN, government ID, date of birth, EFT account and FICO score, and each card's CVV code, exactly as held, without masking or encryption. *As built today:* The system shall write each customer's SSN, government ID, date of birth, EFT account and FICO score into the export file without masking or encryption. Rules: MDLBM-BR-026.
- **MDLBM-REQ-N-002** (business rule): The migration export shall carry each customer's SSN, government ID, date of birth, EFT account and FICO score, and each card's CVV code, exactly as held, without masking or encryption. *As built today:* The system shall write each card's CVV code into the export file, stored as a binary number but not masked or encrypted. Rules: MDLBM-BR-027.
- **MDLBM-REQ-N-003** (business rule): The migration import shall pass the customer SSN and government ID and the card CVV code into the receiving branch's data exactly as exported, without masking or encryption. *As built today:* The system shall copy the customer SSN and government ID and the card CVV code into the import files as exported, without masking or encryption. Rules: MDLBM-BR-028.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-026 | Sensitive customer and card data exported in clear | business rule | THE Branch Migration Export SHALL write each customer's SSN, government ID, date of birth, EFT account and FICO score into the export file without masking or encryption. | medium | app/cbl/CBEXPORT.cbl:294-299, app/cbl/CBEXPORT.cbl:537, app/cpy/CVEXPORT.cpy:36-41, app/cpy/CVEXPORT.cpy:96 |
| MDLBM-BR-027 | Sensitive customer and card data exported in clear | business rule | THE Branch Migration Export SHALL write each card's CVV code into the export file, stored as a binary number but not masked or encrypted. | medium | app/cbl/CBEXPORT.cbl:294-299, app/cbl/CBEXPORT.cbl:537, app/cpy/CVEXPORT.cpy:36-41, app/cpy/CVEXPORT.cpy:96 |
| MDLBM-BR-028 | Build and write customer record | business rule | THE Branch Migration Import SHALL copy the customer SSN and government ID and the card CVV code into the import files as exported, without masking or encryption. | high | app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:352-369, app/cbl/CBIMPORT.cbl:372-399 |

### Key entities

- CVACT01Y (file record)
- CVACT02Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CVEXPORT (file record)
- CVTRA05Y (file record)

### Needs clarification

- SME-029: The import writes card records to a card output file, but the job keeps only the customer, account, cross-reference and transaction files. Should the card file be kept, is it meant to be discarded, or is it missing from the job? Should the new import produce a permanent card import file? (Data migration team) On MDLBM-BR-028.
- SME-030: When an import run fails, should its error report be kept for investigation, or deleted along with the other import files? (Data migration team) On MDLBM-BR-028.
- DEF-032: Is this intended? The program opens a card output file (CARDOUT), but the only job that runs it defines no CARDOUT DD. Unless the run-time environment allocates the file dynamically, the open fails and the run abends before it reads any record. (Subject-matter expert) On MDLBM-BR-028.
- DEF-164: Confirm this is deliberate: The card's CVV is copied into a migration file; card-industry rules forbid keeping the CVV after authorisation, and the SSN and other identity data are also unprotected. The moves are explicit, so this was meant. (Subject-matter expert) On MDLBM-BR-027.

### Decision table gaps

None.
