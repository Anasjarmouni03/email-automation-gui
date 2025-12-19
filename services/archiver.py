import os
import imaplib
import logging
from email.message import Message
from config.settings import EMAIL, PASSWORD, IMAP_SERVER

# Setup logging
os.makedirs("data/logs", exist_ok=True)
logging.basicConfig(
    filename="data/logs/app.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

def save_email_locally(msg: Message, category="factures"):
    """
    Save a copy of the email locally in data/archive/<category> as .eml
    """
    folder_path = os.path.join("data", "archive", category)
    os.makedirs(folder_path, exist_ok=True)

    subject = (msg["Subject"] or "no_subject").replace(" ", "_").replace("/", "_")
    filename = os.path.join(folder_path, f"{subject}.eml")

    with open(filename, "wb") as f:
        f.write(msg.as_bytes())

def log_archive(msg: Message, category="factures"):
    logging.info(f"Archived email from {msg['From']} with subject '{msg['Subject']}' to category {category}")

def archive_email(email_id, msg: Message, folder_name="Archive", category="factures"):
    """
    Archives an email:
    - Moves it in Gmail to folder_name
    - Saves a local copy in data/archive/<category>
    - Logs the action
    """

    save_email_locally(msg, category)

    log_archive(msg, category)
    
    mail = imaplib.IMAP4_SSL(IMAP_SERVER)
    mail.login(EMAIL, PASSWORD)
    mail.create(folder_name)
    mail.copy(email_id, folder_name)
    mail.store(email_id, "+FLAGS", "\\Deleted")
    mail.expunge()
    mail.logout()