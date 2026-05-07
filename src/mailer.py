import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

async def send_html(from_name, from_email, to_email, subject, html, config):
    msg = MIMEMultipart('alternative')
    msg['From'] = f"{from_name} <{from_email}>"
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(html, 'html'))

    try:
        with smtplib.SMTP_SSL(config['host'], config['port']) as server:
            server.login(config['user'], config['pass'])
            server.send_message(msg)
        return {"ok": True}
    except Exception as e:
        return {"ok": False, "error": str(e)}