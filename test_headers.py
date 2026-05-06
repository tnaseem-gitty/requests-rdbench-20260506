import requests

def test_none_header():
    session = requests.Session()
    session.headers['Accept-Encoding'] = None
    
    print("Test 1: Setting Accept-Encoding to None")
    print("Session headers before request:")
    print(session.headers)
    
    response = session.get('https://httpbin.org/headers')
    
    print("\nSession headers after request:")
    print(session.headers)
    print("Headers sent:")
    print(response.json()['headers'])
    
    assert 'Accept-Encoding' not in response.json()['headers'], "Accept-Encoding header was not removed"
    
    print("Test 1 passed: Accept-Encoding header was successfully removed")

def test_empty_string_header():
    session = requests.Session()
    session.headers['Accept-Encoding'] = ''
    
    print("\nTest 2: Setting Accept-Encoding to empty string")
    print("Session headers before request:")
    print(session.headers)
    
    response = session.get('https://httpbin.org/headers')
    
    print("\nSession headers after request:")
    print(session.headers)
    print("Headers sent:")
    print(response.json()['headers'])
    
    assert response.json()['headers'].get('Accept-Encoding') == '', "Accept-Encoding header was not set to empty string"
    
    print("Test 2 passed: Accept-Encoding header was successfully set to empty string")

if __name__ == "__main__":
    test_none_header()
    test_empty_string_header()
