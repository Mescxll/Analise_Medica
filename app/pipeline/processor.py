from app.anonymization.reversible_anonymizer import ReversibleAnonymizer
from app.llm.llm_client import analyze_with_llm
from app.anonymization.gliner_recognizer import GlinerRecognizer

def process_record(record: dict):
    anonymizer = ReversibleAnonymizer()
    anonymized_record = {}

    print("\n--- REGISTRO ORIGINAL ---")
    print(record['ds_observacao'])

    for col, value in record.items():
        if isinstance(value, str):
            anonymized_value = anonymizer.anonymize_text(value)
            anonymized_record[col] = anonymized_value

            print(f"\n--- CAMPO ANONIMIZADO: {col} ---")
            print(anonymized_value)

        else:
            anonymized_record[col] = value

    data_text = anonymized_record.get("ds_observacao", "")

    prompt = f"""
        Você é um médico auditor sênior. Analise o texto clínico abaixo.
        
        TEXTO DO PRONTUÁRIO:
        "{data_text}"
        
        OBJETIVO:
        Identificar se o paciente tem diagnóstico confirmado ou tratamento ativo para HIPERTENSÃO ARTERIAL (HAS/Pressão Alta).
        
        REGRAS CRÍTICAS:
        1. Responda 'true' se o paciente tiver a doença ou tomar remédio para ela.
        2. Responda 'false' se for apenas histórico familiar (ex: "mãe hipertensa") ou se o paciente negar (ex: "nega has").
        3. Responda 'false' se for apenas uma hipótese não confirmada.
        
        FORMATO DE SAÍDA (Responda APENAS o JSON):
        {{
            "tem_hipertensao": true/false,
            "justificativa": "Explicação breve em 1 frase",
            "confianca": "Alta/Media/Baixa"
        }}
    """

    ai_response = analyze_with_llm(prompt)

    return ai_response
