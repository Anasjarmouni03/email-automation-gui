import streamlit as st
from services.receiver import fetch_unread_emails
from services.alert import check_alert, send_alert

def render():
    st.title("🚨 Alertes")
    emails = fetch_unread_emails(limit=20)
    for mail in emails:
        if check_alert(mail["message"]):
            st.warning(f"⚠️ Mot-clé détecté dans : {mail['subject']}")
            if st.button("Envoyer alerte", key=mail['id']):
                send_alert("Anasjarmouni20@gmail.com", mail["message"])
                st.success("Alerte envoyée !")