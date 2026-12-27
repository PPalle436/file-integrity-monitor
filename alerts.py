"""Email (SMTP) and SMS (Twilio) alerting, optional via env vars."""
import os, smtplib
from email.message import EmailMessage
def send_email(subject, body):
    host=os.getenv("SMTP_HOST"); 
    if not host: return False
    m=EmailMessage(); m["Subject"]=subject; m["From"]=os.getenv("SMTP_FROM"); m["To"]=os.getenv("ALERT_EMAIL"); m.set_content(body)
    with smtplib.SMTP(host, int(os.getenv("SMTP_PORT","587"))) as s:
        s.starttls(); s.login(os.getenv("SMTP_USER"), os.getenv("SMTP_PASS")); s.send_message(m)
    return True
def send_sms(body):
    sid=os.getenv("TWILIO_SID")
    if not sid: return False
    from twilio.rest import Client
    Client(sid, os.getenv("TWILIO_TOKEN")).messages.create(body=body, from_=os.getenv("TWILIO_FROM"), to=os.getenv("ALERT_PHONE"))
    return True
