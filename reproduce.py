import requests

response = requests.get('http://amazon.com')
print('content-length' in response.request.headers)
print(response.request.headers)
