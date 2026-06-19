import requests

url = "http://127.0.0.1:5000/command"

data = {"command": "open youtube"}

requests.post(url, json=data)