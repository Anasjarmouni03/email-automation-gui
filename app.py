import streamlit as st
from ui.sidebar import sidebar

st.set_page_config(page_title="Email Automation", layout="wide")
page = sidebar()

if page == "📥 Boîte de réception":
    from ui.inbox_page import render
    render()
elif page == "📤 Envoyer un email":
    from ui.send_page import render
    render()
elif page == "🔍 Filtrage avancé":
    from ui.filter_page import render
    render()
elif page == "🗂 Archivage":
    from ui.archive_page import render
    render()
elif page == "🚨 Alertes":
    from ui.alert_page import render
    render()