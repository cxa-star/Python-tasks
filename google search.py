# Python task 7 - Search on Google using Python and get the output
import webbrowser

topic = input("Enter topic: ")

webbrowser.open("https://www.google.com/search?q=" + topic)

print("Google Search Opened")