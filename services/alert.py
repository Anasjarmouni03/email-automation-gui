from services.sender import send_email

ALERT_RECIPIENT = "prof.mawane@example.com"
ALERT_KEYWORD = "jamal mawane"  
ALERT_SENDER = "prof.mawane@example.com"  


def check_alert(msg):
    """
    Check if an email should trigger an alert.

    Trigger if:
    - Subject contains 'Jamal MAWANE' (case-insensitive)
    OR
    - Sender matches Prof Mawane
    """
    subject = msg.get("Subject", "").lower()
    sender = msg.get("From", "").lower()

    if ALERT_KEYWORD.lower() in subject:
        return True
    if ALERT_KEYWORD.lower() in sender:
        return True
    if ALERT_SENDER.lower() in sender:
        return True

    return False


def send_alert(msg):
    """
    Send an alert email to Prof Mawane with email info.
    Includes sender, subject, date, and a short body preview.
    """
    sender = msg.get("From", "Inconnu")
    subject = msg.get("Subject", "Sans sujet")
    date = msg.get("Date", "Inconnue")

    body_preview = ""
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                try:
                    body_preview += part.get_payload(decode=True).decode(errors="ignore")
                except:
                    pass
    else:
        try:
            body_preview = msg.get_payload(decode=True).decode(errors="ignore")
        except:
            body_preview = ""

    body_preview = body_preview[:200].replace("\n", " ") + "..."

    alert_message = f"""
⚠️ Alerte Email détectée !

Expéditeur : {sender}
Sujet : {subject}
Date : {date}
Aperçu du corps : {body_preview}
"""

    send_email(ALERT_RECIPIENT, f"⚠️ Alerte : {subject}", alert_message)
