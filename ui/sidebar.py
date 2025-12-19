import streamlit as st

def sidebar():
    st.sidebar.title("📧 Email Automation")
    return st.sidebar.radio(
        "Menu",
        [
            "📥 Boîte de réception",
            "📤 Envoyer un email",
            "🔍 Filtrage avancé",
            "🗂 Archivage",
            "🚨 Alertes"
        ]
    )