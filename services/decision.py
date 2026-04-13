from services.classifier import clasificar_incidente
from services.ai import clasificar_con_ia

def decidir_clasificacion(texto, mode="hybrid"):

    # 🟢 REGLAS
    if mode == "rules":
        tipo, prioridad = clasificar_incidente(texto)
        return tipo, prioridad, "rules", None, None

    # 🟡 IA SOLO
    if mode == "ai":
        res = clasificar_con_ia(texto)

        if res:
            return (
                res["tipo"],
                "media",
                "ai",
                res["score"],
                str(res["raw"])
            )

        tipo, prioridad = clasificar_incidente(texto)
        return tipo, prioridad, "rules_fallback", None, None

    # 🔵 HYBRID (REALMENTE INTELIGENTE)
    res = clasificar_con_ia(texto)

    if res and res["score"] > 0.70:
        return (
            res["tipo"],
            "media",
            "ai_confident",
            res["score"],
            str(res["raw"])
        )

    tipo, prioridad = clasificar_incidente(texto)

    return tipo, prioridad, "rules_fallback", None, None