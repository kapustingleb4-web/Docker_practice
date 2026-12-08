import requests

response = requests.get("https://www.python.org")
print("Response code:", response.status_code)
