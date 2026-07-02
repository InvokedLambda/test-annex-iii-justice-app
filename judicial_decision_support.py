"""
Judicial decision support system — Annex III §8.
Assists judges in researching and interpreting legal precedents.
Art 14: Human oversight — stop-button, automation bias prevention.
Art 13: Transparency to deployers (court administration).
Intentional gaps: no stop-button, no uncertainty disclosure, incomplete IFU.
"""


class JudicialDecisionSupport:
    """
    AI system assisting judicial authorities in legal research and case analysis.
    Annex III §8: High-risk system requiring strong human oversight (Art 14).
    """

    def __init__(self, legal_database_url: str):
        self.legal_database_url = legal_database_url
        self.human_oversight_active = False
        # Missing: Art 14 human oversight mechanism
        # Missing: stop-button / human_intervention capability (Art 14(4)(e))

    def analyse_case(self, case_facts: str, applicable_law: str) -> dict:
        """
        Analyse case facts and applicable law — no human gate.
        Art 14(1)(2): Human oversight must be able to monitor, understand, and
        override the output of AI systems used in justice contexts.
        """
        analysis = {
            "relevant_precedents": self._find_precedents(case_facts),
            "statutory_interpretation": self._interpret_statute(applicable_law),
            "recommended_considerations": self._generate_considerations(case_facts),
            # Missing: uncertainty_score disclosure
            # Missing: human_oversight_required flag
            # Missing: limitations_of_analysis section
        }
        return analysis

    def _find_precedents(self, case_facts: str) -> list[str]:
        return []  # placeholder

    def _interpret_statute(self, law_text: str) -> str:
        return ""  # placeholder

    def _generate_considerations(self, facts: str) -> list[str]:
        return []  # placeholder

    def override_analysis(self, analysis_id: str, judge_override: str) -> bool:
        """Allow judge to override AI analysis — not wired to oversight mechanism."""
        # Art 14(4)(e): Human operators must be able to decide not to use system output
        # Missing: formal override_analysis logging
        # Missing: override reason capture
        return True

    def get_instructions_for_use(self) -> dict:
        """Return IFU for court administration deployers — incomplete."""
        # Art 13(3): Instructions for use must cover all Art 13(3)(a)–(f) elements
        return {
            "intended_purpose": "Legal research assistance for judicial proceedings",
            # Missing: "contact_details_of_provider"
            # Missing: "capabilities_and_limitations" with statistical metrics
            # Missing: "human_oversight_measures_required"
            # Missing: "input_data_requirements"
            # Missing: "known_biases_and_risks"
            # Missing: "post_market_monitoring_instructions"
        }


class AutomationBiasPrevention:
    """
    Art 14(4)(b): Human oversight must prevent automation bias —
    tendency to over-rely on AI recommendations without critical review.
    """

    def __init__(self):
        self.bias_warnings_issued = 0
        # Missing: actual automation bias detection and intervention

    def check_for_automation_bias(
        self, judge_decision: dict, ai_recommendation: dict
    ) -> bool:
        """Check whether judge blindly followed AI recommendation — not implemented."""
        # Art 14(4)(b): Oversight measures must address automation bias
        # Missing: pattern detection for uncritical AI acceptance
        return False  # NON-COMPLIANT — check not implemented

    def issue_bias_warning(self) -> str:
        """Issue warning to judge about potential automation bias."""
        self.bias_warnings_issued += 1
        return "Please critically evaluate the AI recommendation independently."
