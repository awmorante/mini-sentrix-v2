import os
import requests

API_URL = "https://router.huggingface.co/hf-inference/models/facebook/bart-large-mnli"

HF_TOKEN = os.getenv("HF_TOKEN")

headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}

def query(payload):
    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=10)

        print("📡 STATUS:", response.status_code)
        print("📡 TEXT:", response.text)

        return response.json()

    except Exception as e:
        print("❌ ERROR HF:", e)
        return None


def clasificar_con_ia(texto):

    payload = {
        "inputs": texto,
        "parameters": {
            "candidate_labels": [
                "base de datos",
                "red",
                "servidor",
                "otro"
            ]
        }
    }

    res = query(payload)

    print("🔥 HF RESPONSE:", res)

    if not res:
        return None

    # 🔥 SI ES ERROR HF
    if isinstance(res, dict) and "error" in res:
        print("❌ HF ERROR:", res["error"])
        return None

    # 🔥 NUEVO FORMATO: LISTA
    if isinstance(res, list):
        return {
            "tipo": res[0]["label"],
            "score": res[0]["score"],
            "raw": res
        }

    print("⚠️ formato desconocido:", res)
    return None