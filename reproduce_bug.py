import requests

try:
    requests.get("http://.example.com")
except Exception as e:
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {str(e)}")

print("Script completed.")
