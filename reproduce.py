import requests
from requests.models import Request

url = "http://amazon.com"
req = Request('GET', url)
prepared_req = req.prepare()

print("Request headers:")
if prepared_req.headers:
    for header, value in prepared_req.headers.items():
        print(f"{header}: {value}")
else:
    print("No headers set.")

print("\nScript completed successfully.")
