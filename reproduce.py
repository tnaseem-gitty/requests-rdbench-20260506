import requests

# Create a session
session = requests.Session()

# Try to remove Accept-Encoding header by setting it to None
session.headers['Accept-Encoding'] = None

# Make a request to see the headers sent
response = requests.get('https://httpbin.org/headers', headers=session.headers)

# Print the headers that were sent
print(response.json())

print("Script completed successfully, no errors.")
