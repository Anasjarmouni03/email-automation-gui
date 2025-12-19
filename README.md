# Email Automation GUI

A Python project that allows users to **send, receive, filter, archive, and set alerts** on emails via a **Streamlit GUI**.

## Features

1. **Send Emails**
   - Send personalized emails with optional attachments.
   - Input recipient, subject, body, and attach files via the GUI.

2. **Inbox**
   - Display the latest unread emails (default 5).
   - Emails displayed in clean cards with sender, subject, date, and body preview.

3. **Advanced Filtering**
   - Filter emails by sender, subject, date, or body content.
   - Supports **regular expressions** for complex searches.

4. **Archiving**
   - Archive emails into categories (`Factures`, `Personnel`, `Projets`) either locally or in Gmail folders.
   - Archive action accessible directly from the GUI.

5. **Alerts**
   - Automatically detect emails that match specific conditions:
     - Subject contains **XXXXXXXXX**
     - Sender is **XXXXXX**
   - Sends alert email notifications to Prof Mawane.
   - Displays flagged emails in a dedicated **Alert section**.

## Project Structure

