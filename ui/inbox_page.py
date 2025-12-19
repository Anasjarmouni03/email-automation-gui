import streamlit as st
from services.receiver import fetch_unread_emails
from datetime import datetime

def render():
    st.title("📥 Boîte de réception - 5 derniers emails non lus")
    
    try:
        emails = fetch_unread_emails(limit=5)
        if not emails:
            st.info("Aucun email non lu.")
            return

        # Loop through emails
        for mail in emails:
            with st.container():
                st.markdown(
                    """
                    <div style="
                        border:1px solid #ddd; 
                        border-radius:10px; 
                        padding:15px; 
                        margin-bottom:10px; 
                        box-shadow: 2px 2px 5px rgba(0,0,0,0.05);
                        background-color:#f9f9f9;
                    ">
                        <p><strong>De :</strong> {from_email}</p>
                        <p><strong>Sujet :</strong> {subject}</p>
                        <p><strong>Date :</strong> {date}</p>
                    </div>
                    """.format(
                        from_email=mail["from"],
                        subject=mail["subject"],
                        date=mail["date"]
                    ),
                    unsafe_allow_html=True
                )

    except Exception as e:
        st.error(f"Erreur lors de la récupération des emails : {e}")