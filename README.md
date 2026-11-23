# AI Agricultural Assistant | Assistant agricole intelligent

> **EN:** Streamlit interface for a retrieval-augmented agricultural question-answering assistant.  
> **FR :** Interface Streamlit pour un assistant agricole de questions-réponses fondé sur la génération augmentée par récupération (RAG).

## 🇬🇧 English
### Overview
The Streamlit entry point presents an agricultural assistant that accepts questions in French, Wolof or Pulaar. It loads a vector store, builds a RAG chain and displays answers with supporting sources when available.

### Features visible in the application code
- Language selection based on a configured language mapping.
- Suggested questions about crop pests, fertilizers, planting seasons and soil fertility.
- Question submission through a Streamlit interface.
- Answer and source display.

### Current repository limitation
The tracked repository currently exposes `streamlit_app.py`, which imports `config`, `src.vector_store` and `src.llm_chain`. Those modules are not present in the repository root listing. The application therefore cannot be run from this repository alone until the missing modules and their dependencies are added.

## 🇫🇷 Français
### Présentation
Le point d'entrée Streamlit présente un assistant agricole qui accepte des questions en français, wolof ou peul. Il charge une base vectorielle, construit une chaîne RAG et affiche les réponses ainsi que les sources disponibles.

### Fonctionnalités visibles dans le code
- Choix de la langue à partir d'une configuration.
- Questions suggérées sur les ravageurs, les engrais, les périodes de semis et la fertilité des sols.
- Saisie et envoi d'une question depuis Streamlit.
- Affichage de la réponse et des sources.

### Limite actuelle du dépôt
Le dépôt contient actuellement `streamlit_app.py`, qui importe `config`, `src.vector_store` et `src.llm_chain`. Ces modules ne figurent pas dans la liste des fichiers à la racine. L'application ne peut donc pas être exécutée à partir de ce seul dépôt tant que les modules et dépendances manquants n'y sont pas ajoutés.
