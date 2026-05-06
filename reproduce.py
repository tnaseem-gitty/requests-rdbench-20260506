import requests

# This should work
files = {u'file': open(u'/usr/bin/diff', u'rb')}
response = requests.request(method='POST', url=u'http://httpbin.org/post', files=files)
print("First request completed successfully")

# This should raise an error
files = {u'file': open(u'/usr/bin/diff', u'rb')}
response = requests.request(method=u'POST', url=u'http://httpbin.org/post', files=files)
print("Second request completed successfully")

print("Script completed successfully, no errors.")
