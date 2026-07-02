"""
Evidence reliability scoring — Annex III §8 (administration of justice).
AI system assists in evaluating evidentiary reliability of witness statements and documents.
Art 10: Data governance and data quality requirements.
Art 15: Accuracy and robustness requirements.
Intentional gaps: no training_data quality documentation, no accuracy validation.
"""

import numpy as np
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler


class EvidenceReliabilityScorer:
    """
    Scores reliability of witness statements and documentary evidence.
    Missing: accuracy validation, data_governance documentation.
    """

    def __init__(self):
        self.text_model = SVC(probability=True, kernel="rbf")
        self.scaler = StandardScaler()
        self.is_trained = False
        # Missing: Art 15 accuracy and robustness targets
        # Missing: Art 10 training data documentation

    def train(self, features: np.ndarray, reliability_labels: np.ndarray) -> None:
        """Train on labelled evidence corpus — no data quality checks."""
        # Art 10(2)(f): Training data must be examined for biases
        # Missing: bias check on evidence source demographics
        # Missing: representativeness across court types and jurisdictions
        # Missing: training_data governance record
        X_scaled = self.scaler.fit_transform(features)
        self.text_model.fit(X_scaled, reliability_labels)
        self.is_trained = True

    def score_evidence(self, evidence_features: np.ndarray) -> dict:
        """
        Score evidence reliability.
        Art 15(1): Must achieve appropriate accuracy for justice domain.
        Art 15(3): Accuracy metrics must be declared.
        """
        X_scaled = self.scaler.transform(evidence_features.reshape(1, -1))
        score = float(self.text_model.predict_proba(X_scaled)[0][1])
        return {
            "reliability_score": score,
            "classification": "reliable" if score >= 0.7 else "unreliable",
            # Missing: confidence interval (Art 15 uncertainty)
            # Missing: basis for score (explainability)
        }

    def validate_accuracy(self, X_test: np.ndarray, y_test: np.ndarray) -> dict:
        """Validate accuracy — not implemented."""
        # Art 15(1)(3): Must validate and declare accuracy levels
        return {}  # NON-COMPLIANT


class DataGovernanceRecord:
    """
    Art 10: Data governance practices for training data.
    Must cover data collection, preparation, and bias mitigation.
    """

    REQUIRED_FIELDS = [
        "data_sources",
        "collection_methodology",
        "preprocessing_steps",
        "bias_mitigation_measures",
        "demographic_representativeness",
        "annotation_methodology",
        "quality_criteria",
    ]

    def __init__(self):
        self.record: dict = {}

    def document_training_data(self, metadata: dict) -> list[str]:
        """Document training data governance — returns missing fields."""
        self.record.update(metadata)
        missing = [f for f in self.REQUIRED_FIELDS if f not in self.record]
        return missing

    def is_complete(self) -> bool:
        """Check if data governance record meets Art 10 requirements."""
        return all(f in self.record for f in self.REQUIRED_FIELDS)
