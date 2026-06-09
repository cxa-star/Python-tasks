from twilio.rest import Client

client = Client("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")

client.calls.create(
    to="+91xxxxxxxxxx",   #my number
    from_="+1xxxxxxxxxx",  #twilio number
    url="http://demo.twilio.com/docs/voice.xml"    #twilio voice  url
)

print("Calling...")