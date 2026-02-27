from presidio_analyzer import EntityRecognizer, RecognizerResult
from app.anonymization.gliner_engine import analyze_with_gliner


class GlinerRecognizer(EntityRecognizer):

    def __init__(self, score_threshold: float = 0.5):
        super().__init__(
            supported_entities=[
                "person",
                "age",
                "doctor",
                "hospital",
                "organization",
                "phone number",
                "email",
                "address",
                "date",
                "period_of_time",
                "codes"
            ],
            name="GlinerRecognizer"
        )

        self.score_threshold = score_threshold

    def analyze(self, text, entities, nlp_artifacts=None):

        gliner_results = analyze_with_gliner(text)

        gliner_results = [
            r for r in gliner_results
            if r.score >= self.score_threshold
        ]

        if entities:
            gliner_results = [
                r for r in gliner_results
                if r.entity_type in entities
            ]

        gliner_results = sorted(
            gliner_results,
            key=lambda x: x.score,
            reverse=True
        )

        filtered = []
        occupied = set()

        for r in gliner_results:
            if not any(i in occupied for i in range(r.start, r.end)):
                filtered.append(r)
                for i in range(r.start, r.end):
                    occupied.add(i)

        return filtered
