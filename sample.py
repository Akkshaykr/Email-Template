

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

SMTP_HOST = "smtp.mailtrap.io"
SMTP_PORT = 587
SMTP_USER = "982eaca0cb7084"  
SMTP_PASS = "3d0b75aa22ba12"  

FROM_ADDR = "akkshaykr.22aid@kongu.edu"
TO_ADDR = "dhanushp.22aid@kongu.edu" 

with open("templates/promo.html", "r", encoding="utf-8") as f:


    html_content = f.read()


msg = MIMEMultipart("alternative")
msg["Subject"] = "Test: Webberax Promo"
msg["From"] = FROM_ADDR
msg["To"] = TO_ADDR


html_part = MIMEText(html_content, "html")
msg.attach(html_part)


try:
    server = smtplib.SMTP(SMTP_HOST, SMTP_PORT)
    server.starttls()
    server.login(SMTP_USER, SMTP_PASS)
    server.sendmail(FROM_ADDR, TO_ADDR, msg.as_string())
    server.quit()
    print("Email sent (test). Check your Mailtrap / inbox.")
except Exception as e:
    print("Send failed:", e)
