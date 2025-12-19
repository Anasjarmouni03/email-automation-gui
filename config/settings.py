import streamlit as st

EMAIL = st.secrets["EMAIL"]
PASSWORD = st.secrets["PASSWORD"]

SMTP_SERVER = st.secrets.get("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = 465

IMAP_SERVER = st.secrets.get("IMAP_SERVER", "imap.gmail.com")

DEFAULT_ALERT_KEYWORD = "urgent"