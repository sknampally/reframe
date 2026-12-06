# Requirements: Carry sensitive customer and card data through migration in clear (MDLBM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Master Data Loading and Branch Migration · runs as scheduled job · risk high

## Introduction

Records that the branch migration carries customers' SSN, government ID, date of birth, EFT account and FICO score, and cards' CVV codes, without masking or encryption, from export through import. Compliance and the build team need this to secure those files or change the handling. These values must never reach anyone who should not see them.

**User story:** As a compliance officer, I want to know which sensitive customer and card values the migration export and import carry unprotected, so that the files can be secured or the handling changed.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **MDLBM-C08-N-01**: The migration export shall carry each customer's SSN, government ID, date of birth, EFT account and FICO score, and each card's CVV code, exactly as held, without masking or encryption. (restates MDLBM-REQ-N-001, MDLBM-REQ-N-002)
- **MDLBM-C08-N-02**: The migration import shall pass the customer SSN and government ID and the card CVV code into the receiving branch's data exactly as exported, without masking or encryption. (restates MDLBM-REQ-N-003)

## Requirements

### Requirement 1: MDLBM-REQ-N-001 (business rule)

**Business need (MDLBM-C08-N-01):** The migration export shall carry each customer's SSN, government ID, date of birth, EFT account and FICO score, and each card's CVV code, exactly as held, without masking or encryption.

**As built today:** The system shall write each customer's SSN, government ID, date of birth, EFT account and FICO score into the export file without masking or encryption.

#### Acceptance criteria

1. The system shall write each customer's SSN, government ID, date of birth, EFT account and FICO score into the export file without masking or encryption. (rules MDLBM-BR-026)
2. GIVEN Customer SSN: 123456789; Date of birth: 1980-04-15 WHEN the Branch Migration Export processes these inputs THEN The type 'C' export record holds SSN 123456789 and DOB 1980-04-15 in readable form. (MDLBM-C08-AC-01; MDLBM-BR-026)

### Requirement 2: MDLBM-REQ-N-002 (business rule)

**Business need (MDLBM-C08-N-01):** The migration export shall carry each customer's SSN, government ID, date of birth, EFT account and FICO score, and each card's CVV code, exactly as held, without masking or encryption.

**As built today:** The system shall write each card's CVV code into the export file, stored as a binary number but not masked or encrypted.

#### Acceptance criteria

1. The system shall write each card's CVV code into the export file, stored as a binary number but not masked or encrypted. (rules MDLBM-BR-027)
2. GIVEN Card CVV: 123 WHEN the Branch Migration Export processes these inputs THEN The type 'D' export record holds the value 123 in binary form, recoverable by anyone reading the file. (MDLBM-C08-AC-02; MDLBM-BR-027)

### Requirement 3: MDLBM-REQ-N-003 (business rule)

**Business need (MDLBM-C08-N-02):** The migration import shall pass the customer SSN and government ID and the card CVV code into the receiving branch's data exactly as exported, without masking or encryption.

**As built today:** The system shall copy the customer SSN and government ID and the card CVV code into the import files as exported, without masking or encryption.

#### Acceptance criteria

1. The system shall copy the customer SSN and government ID and the card CVV code into the import files as exported, without masking or encryption. (rules MDLBM-BR-028)
2. GIVEN SSN: 123456789; CVV code: 123 WHEN the Branch Migration Import processes these inputs THEN The customer import file holds SSN 123456789 and the card import file holds CVV 123 in clear. (MDLBM-C08-AC-03; MDLBM-BR-028)
