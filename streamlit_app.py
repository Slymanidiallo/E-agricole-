"""
app/streamlit_app.py
Interface utilisateur Streamlit pour l'assistant agricole RAG
"""
import streamlit as st
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent.parent))

from config import APP_TITLE, APP_DESCRIPTION, SUPPORTED_LANGUAGES
from src.vector_store import load_vector_store
from src.llm_chain import build_rag_chain, ask_question, format_sources

# Configuration de la page
st.set_page_config(
    page_title="Assistant Agricole IA",
    page_icon="🌾",
    layout="wide"
)

# Titre
st.title("🌾 Assistant Agricole IA")
st.markdown("Posez vos questions sur l'agriculture en français, wolof ou peulh")

# Chargement du RAG
@st.cache_resource
def load_rag():
    with st.spinner("Chargement de la base vectorielle..."):
        vs = load_vector_store()
    with st.spinner("Construction de la chaîne RAG..."):
        chain = build_rag_chain(vs)
    return chain

try:
    chain = load_rag()
    st.success("Assistant prêt !")
except Exception as e:
    st.error(f"Erreur: {e}")
    st.stop()

# Sidebar
with st.sidebar:
    st.header("Parametres")
    language = st.selectbox("Langue de reponse", list(SUPPORTED_LANGUAGES.keys()), index=0)
    lang_code = SUPPORTED_LANGUAGES[language]
    
    st.markdown("---")
    st.header("Questions suggerees")
    questions = [
        "Comment lutter contre la chenille legionnaire du mais ?",
        "Quel engrais utiliser pour le mil au Senegal ?",
        "Quand planter l'arachide en hivernage ?",
        "Comment ameliorer la fertilite des sols ?"
    ]
    for q in questions:
        if st.button(q, key=q):
            st.session_state.question = q

# Zone de question
question = st.text_area(
    "Votre question",
    value=st.session_state.get("question", ""),
    height=100
)

if st.button("Poser la question", type="primary") and question:
    with st.spinner("Recherche en cours..."):
        answer, sources = ask_question(chain, question, lang_code)
        
        st.markdown("---")
        st.markdown("### Reponse")
        st.markdown(answer)
        
        if sources:
            st.markdown("---")
            st.markdown("### Sources")
            st.markdown(format_sources(sources))