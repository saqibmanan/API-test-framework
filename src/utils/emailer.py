from __future__ import annotations
import os, smtplib, ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from .config import cfg

def send_simple_email(subject: str, body: str) -> bool:
    # Use env/Config for SMTP settings
    host = cfg.email_host
    port = cfg.email_port
    user = cfg.email_user
    pwd  = cfg.email_pass
    to   = cfg.email_to

    if not all([host, port, user, pwd, to]):
        return False

    msg = MIMEMultipart()
    msg["From"] = user
    msg["To"]   = to
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    context = ssl.create_default_context()
    with smtplib.SMTP(host, port) as server:
        server.starttls(context=context)
        server.login(user, pwd)
        server.send_message(msg)
    return True
