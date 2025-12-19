import re
from datetime import datetime

def advanced_filter(msg, sender=None, subject=None, after_date=None, body_regex=None):

    from_email = msg["From"].lower() if msg["From"] else ""
    subject_text = msg["Subject"].lower() if msg["Subject"] else ""


    try:
        email_date = datetime.strptime(msg["Date"][:16], "%a, %d %b %Y")
    except Exception:
        email_date = datetime.now()  

    body = ""
    try:
        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() == "text/plain":
                    payload = part.get_payload(decode=True)
                    try:
                        body += payload.decode("utf-8")
                    except UnicodeDecodeError:
                        body += payload.decode("latin1")
        else:
            payload = msg.get_payload(decode=True)
            try:
                body = payload.decode("utf-8")
            except UnicodeDecodeError:
                body = payload.decode("latin1")
    except Exception:
        body = ""

    conditions = []

    if sender:
        conditions.append(sender.lower() in from_email)
    if subject:
        conditions.append(subject.lower() in subject_text)
    if after_date:
        if isinstance(after_date, datetime):
            after_dt = after_date
        else:
            after_dt = datetime.combine(after_date, datetime.min.time())
        conditions.append(email_date >= after_dt)
    if body_regex:
        conditions.append(re.search(body_regex, body) is not None)

    return all(conditions)