import smtplib
import ssl
from email.message import EmailMessage

sender_email = "tanishaasharma20@gmail.com"
receiver_email = "khushiagarwal6350@gmail.com"
password = "ftyh bvbd pqnw iugo"

# Create Email
msg = EmailMessage()

msg["Subject"] = "Python SMTP Testing"
msg["From"] = sender_email
msg["To"] = receiver_email

msg.set_content("""
Hello Khushi Agarwal,
You are fired because your irresponsible behaviour

Regards,
Tanisha
""")

# SMTP Configuration
smtp_server = "smtp.gmail.com"
smtp_port = 465

context = ssl.create_default_context()

# Send Email
try:
    with smtplib.SMTP_SSL(
        smtp_server,
        smtp_port,
        context=context
    ) as server:

        server.login(sender_email, password)

        server.send_message(msg)

    print("Email sent successfully!")

except Exception as e:
    print("Error:", e)