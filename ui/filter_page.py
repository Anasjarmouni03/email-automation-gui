import streamlit as st
from services.receiver import fetch_unread_emails
from services.filter_engine import advanced_filter
from datetime import datetime

def render():
    st.title("🔍 Filtrage avancé des emails")

    sender = st.text_input("Filtrer par expéditeur")
    subject = st.text_input("Filtrer par sujet")
    after_date = st.date_input("Après la date")
    body_regex = st.text_input("Regex dans le corps")

    if st.button("Appliquer le filtre"):
        emails = fetch_unread_emails(limit=20)
        filtered = [e for e in emails if advanced_filter(
            e["message"], sender, subject, after_date, body_regex
        )]
        if not filtered:
            st.info("Aucun email ne correspond aux critères.")
            return
        for mail in filtered:
            st.markdown(f"""
            **De :** {mail['from']}  
            **Sujet :** {mail['subject']}  
            **Date :** {mail['date']}  
            ---
            """)