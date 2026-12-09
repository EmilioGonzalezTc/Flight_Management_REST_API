import requests
import json

url = "http://localhost:1337/api/flights"

payload = "\r\n\r\n"
headers = {
  'Content-Type': 'application/json'
}

response = requests.request("GET", url, headers=headers, data=payload)

print(response.text)
