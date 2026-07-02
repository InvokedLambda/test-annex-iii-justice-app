"""
FRIA for public-body justice deployer — Art 27 EU AI Act.
The court administration body deploying this system is a body governed by public law;
a Fundamental Rights Impact Assessment is mandatory before deployment.
Intentional gaps: missing period of use, categories of affected persons, harm-mitigation measures.
"""

from datetime import date


class CourtAdministrationFRIA:
    """
    Art 27(1): Bodies governed by public law that deploy high-risk AI systems
    in the area of justice must conduct a FRIA before deployment.
    Art 27(2): FRIA content requirements (a)–(f).
    """

    # Art 27(2)(c): Categories of natural persons likely to be affected
    AFFECTED_GROUPS_JUSTICE_DOMAIN = [
        "defendants",
        "accused_persons",
        "victims",
        "witnesses",
        "civil_parties",
        "minors_in_proceedings",
        "persons_with_disabilities",
        "persons_from_minority_groups",
    ]

    def __init__(self):
        self.fria_report: dict = {}
        self.assessment_complete = False

    def conduct_fria(self, deployment_context: str) -> dict:
        """
        Conduct FRIA before deploying AI in court administration.
        Missing: period of use, full affected groups, harm-mitigation measures.
        """
        self.fria_report = {
            # Art 27(2)(a): Description of processes and purpose — partial
            "process_description": deployment_context,
            "purpose": "Assist judicial decision-making in criminal sentencing",
            # Missing: Art 27(2)(b) — period in which system will be used and frequency
            # Missing: Art 27(2)(c) — complete categories of natural persons affected
            # Missing: Art 27(2)(d) — specific risks of harm to rights and freedoms
            # Missing: Art 27(2)(e) — human oversight measures and responsibilities
            # Missing: Art 27(2)(f) — measures to address identified risks
        }
        return self.fria_report

    def list_affected_persons(self) -> list[str]:
        """List categories of natural persons affected — incomplete."""
        # Art 27(2)(c): Must enumerate all categories including vulnerable groups
        return ["defendants"]  # NON-COMPLIANT — missing most categories

    def assess_rights_risks(self) -> list[dict]:
        """Assess risks to fundamental rights and freedoms — incomplete."""
        # Art 27(2)(d): Specific risks of harm to fundamental rights
        # Charter of Fundamental Rights: Art 47 (effective remedy), Art 48 (presumption of innocence)
        return [
            {
                "right": "right_to_fair_trial_art_47_charter",
                "risk_level": "high",
                "assessment": "incomplete",
                # Missing: specific harm scenarios
                # Missing: mitigation measures
            }
            # Missing: Art 21 Charter (non-discrimination)
            # Missing: Art 8 Charter (data protection)
        ]

    def define_human_oversight_responsibilities(self) -> dict:
        """Define oversight responsibilities — stub."""
        # Art 27(2)(e): Human oversight measures and responsibilities
        return {}  # NON-COMPLIANT — required element not populated

    def define_risk_mitigation(self) -> list[dict]:
        """Define measures to address identified risks — not implemented."""
        # Art 27(2)(f): Measures to address identified fundamental rights risks
        return []  # NON-COMPLIANT

    def register_fria_in_eu_database(self) -> str | None:
        """Register FRIA in EU database — Art 27(4)."""
        # Art 27(4): FRIA must be registered before deployment
        return None  # NOT IMPLEMENTED

    def notify_data_protection_authority(self) -> bool:
        """Notify DPA when required by Art 27(3)."""
        # Art 27(3): Notify DPA when processing likely to result in high risk
        return False  # NOT IMPLEMENTED
