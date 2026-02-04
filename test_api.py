import requests
import json

# Test the API
base_url = "http://localhost:8000/api/v1"

# Try to register a user
register_data = {
    "email": "test@example.com",
    "password": "testpassword"
}

try:
    response = requests.post(f"{base_url}/auth/register", json=register_data)
    print("Registration Response:", response.status_code)
    if response.content:
        print(response.json())
    else:
        print("Empty response body")
except Exception as e:
    print("Registration Error:", str(e))

# Try to login using form data
login_data = "username=test%40example.com&password=testpassword"  # URL-encoded form data

try:
    response = requests.post(f"{base_url}/auth/login",
                           data=login_data,
                           headers={'Content-Type': 'application/x-www-form-urlencoded'})
    print("Login Response:", response.status_code)
    if response.content:
        print(response.json())
    else:
        print("Empty response body")
except Exception as e:
    print("Login Error:", str(e))

# Try to get all tags (this might not require authentication)
try:
    response = requests.get(f"{base_url}/tags")
    print("Tags Response:", response.status_code)
    if response.content:
        print(response.json())
    else:
        print("Empty response body")
except Exception as e:
    print("Tags Error:", str(e))