import streamlit as st
from services.sender import send_email

def render():
    st.title("📤 Envoyer un email")

    to = st.text_input("Destinataire")
    subject = st.text_input("Sujet")
    message = st.text_area("Message")
    attachment = st.file_uploader("Joindre un fichier", type=None)

    if st.button("Envoyer"):
        try:
            file_path = None
            if attachment:
                file_path = f"temp_{attachment.name}"
                with open(file_path, "wb") as f:
                    f.write(attachment.getbuffer())
            send_email(to, subject, message, attachment_path=file_path)
            st.success("Email envoyé avec succès !")
        except Exception as e:
            st.error(f"Erreur lors de l'envoi : {e}")