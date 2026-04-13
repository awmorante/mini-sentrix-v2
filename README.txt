# 🧠 Mini Sentrix V2

Sistema de gestión de incidentes con clasificación híbrida:

- reglas heurísticas
- modelo IA (HuggingFace zero-shot)
- fallback automático
- auditoría de decisiones

---

## 🚀 Features

### Clasificación inteligente
- rules-based (rápido)
- AI-based (HuggingFace)
- hybrid mode (decisión automática)
- fallback seguro

### Auditoría
Cada incidente guarda:
- modo de decisión
- score de IA
- tipo y prioridad asignada

### Dashboard
`/dashboard` muestra decisiones en tiempo real.

---

## 🧱 Stack

- Python 3
- Flask
- SQLite
- HuggingFace Inference API

---

## ⚙️ Configuración

### 1. Instalar dependencias
```bash
pip install -r requirements.txt