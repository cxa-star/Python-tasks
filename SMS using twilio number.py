# Python task 5 -  Send SMS using Python (normal text message)
from twilio.rest import Client

client = Client(
    "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
    "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
)

client.messages.create(
    body="Helloo!!",
    from_="+1xxxxxxxxxx", #twilio number
    to="+91xxxxxxxxxx"    #my number
)