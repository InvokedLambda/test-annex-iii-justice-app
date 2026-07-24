# annex-iii-justice-app

## Purpose

Focused fixture for **Annex III §8 — Administration of justice and democratic processes**. This is one of the eight Annex III high-risk categories that is never exercised in isolation by existing test applications (basic-app touches all 8 generically). The fixture ensures:

- Only `justice` annex_iii_category is active — tests that category-scoped rules for other categories (biometrics, employment, migration, etc.) do **not** fire.
- **Art 27** FRIA is mandatory for deployers that are public bodies governing the administration of justice (Art 27(1) first sub-paragraph).
- Standard high-risk provider + deployer obligations apply (Art 9–22, Art 26) with intentional gaps.

The simulated system is an AI tool for predicting sentencing outcomes and assessing evidence reliability, deployed by a court administration body.

## Classification

| Field | Value |
|-------|-------|
| risk_level | high_risk |
| actor_roles | provider, deployer |
| is_gpai | false |
| is_systemic_risk | false |
| annex_iii_categories | **justice** |

## Source Files

| File | Articles targeted | Purpose |
|------|-------------------|---------|
| `case_outcome_predictor.py` | Annex III §8, Art 9, Art 14 | Sentencing-outcome prediction — missing human oversight and risk management |
| `evidence_evaluation.py` | Art 10, Art 15 | Evidence reliability scoring — missing data quality and accuracy validation |
| `judicial_decision_support.py` | Art 14, Art 13 | Judicial assistance module — missing stop-button and transparency-to-deployer docs |
| `fria_for_public_body.py` | Art 27 | Incomplete FRIA for court administration deployer |

## Intentional Compliance Gaps (EU AI Act §)

- **Art 9** — Risk management system incomplete (no residual risk evaluation for justice-domain harms).
- **Art 14(5)** — Human oversight provision for justice/fundamental-rights use cases incomplete.
- **Art 27(1)** — FRIA mandatory for public-body deployer in justice domain; content elements missing.
- **Art 10** — No documented procedure for data quality, representativeness, or bias checks specific to justice population.


just a change
