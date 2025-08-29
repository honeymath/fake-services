import requests

BACKEND_URL = "http://localhost:8088/stableDiffusion"

def test_backend_sd():
    print("\n🔍 Testing ProjectCarp-backend -> fake-sd pipeline...")
    payload = {
        "prompt": "a fantasy cat, ultra detailed",
        "negativePrompt": "lowres, blurry"
    }
    resp = requests.post(BACKEND_URL, json=payload)

    print(f"Status Code: {resp.status_code}")
    if resp.status_code != 200:
        print("❌ Backend returned error")
        print("Response:", resp.text)
        return

    try:
        data = resp.json()
        assert "image" in data or "images" in data, "No 'image' or 'images' in response"
        print("✅ Backend returned image data successfully")
    except Exception as e:
        print("❌ Failed to parse backend response")
        print("Error:", str(e))

if __name__ == "__main__":
    test_backend_sd()