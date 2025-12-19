import streamlit as st
from services.receiver import fetch_unread_emails
from services.archiver import archive_email
from email.header import decode_header

def decode_subject(subject):
    """Decode encoded email subjects"""
    decoded, charset = decode_header(subject)[0]
    if isinstance(decoded, bytes):
        return decoded.decode(charset or "utf-8", errors="ignore")
    return decoded

def render():
    st.title("🗂 Archivage des emails")

    emails = fetch_unread_emails(limit=20)
    if not emails:
        st.info("Aucun email à afficher.")
        return

    for mail in emails:
        with st.container():
            # Card content
            st.markdown(
                f"""
                <div style="
                    border: 1px solid #ddd;
                    border-radius: 10px;
                    padding: 15px;
                    margin-bottom: 15px;
                    box-shadow: 2px 2px 10px rgba(0,0,0,0.05);
                    background-color: #fafafa;
                ">
                    <p><strong>De :</strong> {mail['from']}</p>
                    <p><strong>Sujet :</strong> {decode_subject(mail['subject'])}</p>
                    <p><strong>Date :</strong> {mail.get('date','')}</p>
                    <p style="color:#555;"><strong>Aperçu :</strong> {mail.get('body_preview','').replace('\\n',' ')[:100]}...</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            # Horizontal alignment for category + button
            col1, col2 = st.columns([3, 1])
            with col1:
                category = st.selectbox(
                    "",
                    ["Factures", "Personnel", "Projets"],
                    key=f"cat_{mail['id']}"
                )
            with col2:
                if st.button("Archiver", key=f"arch_{mail['id']}"):
                    archive_email(
                        email_id=mail["id"],
                        msg=mail["message"],
                        folder_name=category,
                        category=category.lower()
                    )
                    st.success(f"Email archivé dans {category} !")