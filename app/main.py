# from app.database.connection import fetch_data
from app.pipeline.processor import process_record

if __name__ == "__main__":

    # query = """
    # SELECT id, ds_observacao
    # FROM pacientes
    # LIMIT 5
    # """
    # records = fetch_data(query)

    # Baseados na tb_antecedente e tb_encaminhamento
    records = [
        {
            "id": 1,
            "ds_observacao": "DOCUMENTOS 546.673.182-33 E 54667318233 NEGA HIPERTENSÃO, NEGA DIABETES. REFERE QUE HÁ TRES ANOS ATRAS, A FLORA INTESTINAL DESRREGULOU."
        },
        {
            "id": 2,
            "ds_observacao": "Diagnóstico de HAS e DM há aproximadamente 3 anos. Sem histórico de IAM e AVC."
        },
        {
            "id": 3,
            "ds_observacao": "COMORBIDADES PREVIAS: DM E HAS, DRC GRAU V, MEDICAÇÕES EM USO: LOSARTANA 50MG 2XDIA"
        },
        {
            "id": 4,
            "ds_observacao": "PACIENTE REALIZOU INSERÇÃO DO DIU NO HOSPITAL ESAC MATERS EM 2018 COM O DR. LUIS NUNES"
        },
        {
            "id": 5,
            "ds_observacao": "Fernanda Fulana 39 anos, 77968653429, G5P4A0 ,procura a unidade USF LUISIANA XX após 38 dias pos parto para consulta de puerperio"
        },
        {
            "id": 6,
            "ds_observacao": "PAI HIPERTENSO. MÃE SEM COMORBIDADES."
        },
        {
            "id": 7,
            "ds_observacao": "HAS"
        },
        {
            "id": 8,
            "ds_observacao": "PROCURAR EMFA MATILDE NO CAE 2 DIAS DE TERCA E SABADO AS 10HS"
        },
        {
            "id": 9,
            "ds_observacao": "G2P1AO, gestante com histórico prévio de HAS, vinha em uso de losartana 50mg de 12/12hs e HCTZ 25mg 1x dia. No momento avaliada pela médica Cátia."
        }
    ]

    for record in records:
        result = process_record(record)
        print("\n" + result)
        print("\n-----------------------------------------------")

