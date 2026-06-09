# Python task 4 - Send WhatsApp message to anyone without using your contact number

from twilio.rest import Client

client = Client(
    "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
)
client.messages.create(
    body="have a good day",
    from_="whatsapp:+1xxxxxxxxxx",   #twilio number
    to="whatsapp:+91xxxxxxxxxx"     #my or any other number
)
print("Message Sent")