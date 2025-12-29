
# 🏥 Medical Assistant – Agent Development Kit (ADK)

## 📌 Description générale

Ce projet implémente un **assistant intelligent de prise de rendez-vous médical** basé sur une **architecture multi-agents** en utilisant **Google Agent Development Kit (ADK)** et des **LLM locaux via Ollama**.

L’assistant permet de :

* collecter les informations d’un patient,
* identifier la spécialité médicale demandée,
* proposer des créneaux de rendez-vous,
* consulter la météo,
* enregistrer les données utilisateur de manière persistante,
* assurer une observabilité complète via des callbacks,
* évaluer automatiquement le comportement du système.

---

## 🎯 Objectifs pédagogiques

Ce projet répond aux objectifs suivants :

* ✔ Comprendre et implémenter une **architecture multi-agents**
* ✔ Utiliser des **LLM locaux (Ollama)**
* ✔ Créer et exploiter des **Tools internes et externes**
* ✔ Gérer différents types de **mémoire**
* ✔ Mettre en place des **callbacks (observabilité)**
* ✔ Réaliser une **évaluation automatique (golden dataset)**

---

## 🧠 Architecture globale

### 🔹 Orchestration

* `SequentialAgent` : exécute les agents dans un ordre défini.

### 🔹 Agents spécialisés

| Agent              | Rôle                                            |
| ------------------ | ----------------------------------------------- |
| `agent_patient`    | Collecte et validation des informations patient |
| `agent_specialite` | Identification de la spécialité médicale        |
| `agent_rdv`        | Proposition de créneaux de rendez-vous          |
| `agent_meteo`      | Consultation météo via API externe              |
| `agent_conseil`    | Conseils médicaux généraux                      |

---

## 🧰 Tools utilisés

### 🔸 Tool externe

* **API météo Open-Meteo**
* Donne la météo par ville et date

### 🔸 Tools internes

* Validation Regex téléphone / email
* Résolution de date (`demain`, `YYYY-MM-DD`)
* Génération de créneaux horaires

### 🔸 Tool métier

* Sauvegarde de la mémoire utilisateur (`user_memory.json`)

---

## 💾 Gestion de la mémoire

| Type               | Description                               |
| ------------------ | ----------------------------------------- |
| **Session Memory** | Gérée automatiquement par ADK             |
| **User Memory**    | Persistée dans `user_memory.json`         |
| **App Memory**     | Constantes globales (spécialités, règles) |

---

## 🔍 Observabilité (Callbacks)

Des callbacks sont attachés à chaque agent pour tracer :

* 🔹 Début / fin d’agent
* 🔹 Appels LLM
* 🔹 Appels tools et paramètres

Les logs sont visibles **dans le terminal** lors de l’exécution :

```
[BEFORE_AGENT] agent_patient
[BEFORE_MODEL] agent_patient
[BEFORE_TOOL] save_user_memory_tool
[AFTER_TOOL]
[AFTER_AGENT] agent_patient
```

---

## 📊 Évaluation automatique

Un **golden dataset** est utilisé pour vérifier automatiquement le bon fonctionnement du système.

📄 `evaluation/golden.json`

```json
[
  {
    "input": "Je veux un rendez-vous chez un dermatologue à Rabat demain matin",
    "expected_contains": "créneau"
  }
]
```

📄 `evaluation/run_eval.py`

* Lance l’évaluation avec `google.adk.evaluate`
* Compare les réponses attendues

---

## 📂 Structure du projet

```
medical-assistant-adk/
│
├── clinic_agent/
│   ├── agent.py
│   ├── agent_patient.py
│   ├── agent_specialite.py
│   ├── agent_rdv.py
│   ├── agent_meteo.py
│   ├── agent_conseil.py
│   └── callbacks/
│       ├── __init__.py
│       └── log_callbacks.py
│
├── shared/
│   ├── tools/
│   ├── memory/
│   └── evaluation/
│
├── .venv/
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation et exécution

### 1️⃣ Créer l’environnement virtuel

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2️⃣ Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3️⃣ Installer Ollama et modèles

```bash
ollama pull qwen2.5:7b
ollama pull llama3
```

### 4️⃣ Lancer l’application

```bash
adk web
```

➡️ Accès : [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 🧪 Exemples de tests

```
Je m'appelle Yassine, j'ai 22 ans, j'habite Rabat, mon numéro est 0612345678
```

```
Je veux un dentiste demain matin
```

```
Quelle est la météo à Rabat le 2025-12-20 ?
```

---

## 🎓 Conclusion

Ce projet démontre :

* une **maîtrise avancée d’ADK**,
* une **architecture modulaire et maintenable**,
* une **gestion propre des outils et de la mémoire**,
* une **observabilité complète**,
* une **évaluation automatique reproductible**.

👉 Il constitue une **implémentation complète et professionnelle** d’un système multi-agents basé sur ADK.

