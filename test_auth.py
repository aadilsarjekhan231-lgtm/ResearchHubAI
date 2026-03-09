import requests

# Replace with your actual access token
ACCESS_TOKEN = "<YOUR_ACCESS_TOKEN>"

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}

# Test /me endpoint
response = requests.get("http://127.0.0.1:8000/me", headers=headers)

if response.status_code == 200:
    print("✅ Authentication successful!")
    print("User data:", response.json())
else:
    print("❌ Authentication failed!")
    print("Status code:", response.status_code)
    print("Response:", response.text)