import requests
from requests.exceptions import InvalidURL
import pytest

def test_invalid_url():
    with pytest.raises(InvalidURL):
        requests.get("http://.example.com")

if __name__ == "__main__":
    test_invalid_url()
    print("Test completed successfully, no errors.")
