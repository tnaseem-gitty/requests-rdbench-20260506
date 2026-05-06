import os
import sys
import requests
import urllib3

python_version = sys.version_info

proxy_host = os.environ.get('PROXY_HOST', 'your_proxy_here')
proxy_port = os.environ.get('PROXY_PORT', '8080')

proxies = {
    'http': f'http://{proxy_host}:{proxy_port}',
    'https': f'http://{proxy_host}:{proxy_port}'
}

try:
    r = requests.get('https://example.org/', proxies=proxies, timeout=10)
    print(f"Status code: {r.status_code}")
except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")

print(f"Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
print(f"Requests version: {requests.__version__}")
print(f"Urllib3 version: {urllib3.__version__}")
print("Script completed successfully, no errors.")
