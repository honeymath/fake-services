import requests
import json

BASE_URL = "http://localhost:7860"

def test_txt2img():
    print("\n🔍 Testing /sdapi/v1/txt2img...")
    payload = {
        "prompt": "a cute cat riding a rocket",
        "alwayson_scripts": {},
        "width": 512,
        "height": 512,
        "steps": 20
    }
    resp = requests.post(f"{BASE_URL}/sdapi/v1/txt2img", json=payload)
    assert resp.status_code == 200, "❌ txt2img failed"
    data = resp.json()
    assert "images" in data and isinstance(data["images"], list), "❌ No images in response"
    print("✅ /txt2img passed")

def test_model_list():
    print("\n🔍 Testing /controlnet/model_list...")
    resp = requests.get(f"{BASE_URL}/controlnet/model_list")
    assert resp.status_code == 200, "❌ model_list failed"
    data = resp.json()
    assert "model_list" in data and isinstance(data["model_list"], list), "❌ Invalid model_list format"
    print("✅ /model_list passed")

def test_rembg():
    print("\n🔍 Testing /rembg...")
    payload = {
        "input_image": "fake_base64_here"
    }
    resp = requests.post(f"{BASE_URL}/rembg", json=payload)
    assert resp.status_code == 200, "❌ rembg failed"
    data = resp.json()
    assert "image" in data, "❌ No image in rembg response"
    print("✅ /rembg passed")

if __name__ == "__main__":
    test_txt2img()
    test_model_list()
    test_rembg()
    print("\n🎉 All tests passed!")