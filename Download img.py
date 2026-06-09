# Python task 9 - Go on a website and download the entire data using Python

import requests

url = "https://static.vecteezy.com/system/resources/thumbnails/035/633/699/small/birdgraphy-bird-picture-most-beautiful-birdgraphy-naturegraphy-free-photo.jpg"

open("pic.jpg", "wb").write(
    requests.get(url).content
)
print("Photo downloaded!")