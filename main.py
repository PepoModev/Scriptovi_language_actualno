

import smtplib
from email.mime.text import MIMEText

email_address = ""
email_password = ""
to_email = ""

body = (
    "Хей!\n\n"
    "Имаме нещо ново, което прави нещата по-лесни и по-комфортни.\n"
    "Няма сложности, отнема само 5 секунди. Купи нашата прахосмукачка, която почиства сама.\n\n"
    "Ако ти харесва, пиши.\n\n"
    "Поздрави,\nПетър Модев"
)

message = MIMEText(body)
message["From"] = email_address
message["To"] = to_email
message["Subject"] = "Python Email"

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(email_address, email_password)
    server.send_message(message)

print("✅ Email sent successfully.")
