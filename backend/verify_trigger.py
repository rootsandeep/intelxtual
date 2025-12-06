
import requests
import sys

BASE_URL = "http://127.0.0.1:8000/api/collect/"

def test_trigger(platform):
    print(f"Testing trigger for {platform}...")
    try:
        response = requests.post(BASE_URL, json={"platform": platform})
        if response.status_code == 200:
            print(f"SUCCESS: {response.json()}")
        else:
            print(f"FAILED: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"ERROR: {str(e)}")

if __name__ == "__main__":
    platforms = ['twitter', 'instagram', 'youtube', 'reddit', 'telegram', 'news', 'blogs', 'invalid_platform']
    for p in platforms:
        test_trigger(p)
