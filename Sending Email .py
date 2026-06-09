# Python task 3 - Send email using Python
import smtplib
server = smtplib.SMTP(
    "smtp.gmail.com",
    587
)

server.starttls()

server.login(
    "cxasharma27024@gmail.com",
    "password"
)

server.sendmail(
    "cxasharma27024@gmail.com",
    "receiver@gmail.com",
    "hello from python!"
)

server.quit()