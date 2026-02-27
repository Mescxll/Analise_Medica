from presidio_analyzer import AnalyzerEngine, PatternRecognizer, Pattern
from presidio_analyzer.nlp_engine import SpacyNlpEngine
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer.entities import OperatorConfig
from app.anonymization.gliner_recognizer import GlinerRecognizer


class ReversibleAnonymizer:

    def __init__(self):
        nlp_engine = SpacyNlpEngine(
            models=[{
                "lang_code": "pt",
                "model_name": "pt_core_news_sm",
                "disable": ["ner"]
            }]
        )

        self.analyzer = AnalyzerEngine(
            nlp_engine=nlp_engine,
            supported_languages=["pt"]
        )

        self.anonymizer = AnonymizerEngine()

        self.analyzer.registry.add_recognizer(GlinerRecognizer())

        self._add_custom_recognizers()

    def _add_custom_recognizers(self):

        cpf_pattern = Pattern(
            name="CPF",
            regex=r"\b\d{11}\b",
            score=0.9
        )

        phone_pattern = Pattern(
            name="Telefone",
            regex=r"\b\d{10,11}\b",
            score=0.8
        )

        self.analyzer.registry.add_recognizer(
            PatternRecognizer(supported_entity="CPF", patterns=[cpf_pattern])
        )

        self.analyzer.registry.add_recognizer(
            PatternRecognizer(supported_entity="TELEFONE", patterns=[phone_pattern])
        )

    def anonymize_text(self, text: str) -> str:
        results = self.analyzer.analyze(
            text=text,
            language="pt"
        )

        operators = {}

        for result in results:
            entity_type = result.entity_type

            operators[entity_type] = OperatorConfig(
                "replace",
                {"new_value": f"<{entity_type}>"}
            )

        anonymized = self.anonymizer.anonymize(
            text=text,
            analyzer_results=results,
            operators=operators
        )

        return anonymized.text