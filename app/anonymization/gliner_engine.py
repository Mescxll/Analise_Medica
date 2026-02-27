from gliner import GLiNER
from presidio_analyzer import RecognizerResult

gliner_model = GLiNER.from_pretrained("urchade/gliner_medium-v2.1")

CUSTOM_LABELS = [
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
]

def analyze_with_gliner(text: str):

    entities = gliner_model.predict_entities(text, CUSTOM_LABELS)

    results = []

    for ent in entities:
        results.append(RecognizerResult(ent))
        results.append(RecognizerResult(ent))
        results.append(
            RecognizerResult(
                entity_type=ent["label"],
                start=ent["start"],
                end=ent["end"],
                score=ent["score"]
            )
        )

    return results