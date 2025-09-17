import requests

# zentrale Konfiguration
BASE_URL = "https://dummyjson.com"
ENDPOINTS = [
    "/products",
    "/users",
    "/posts",
    "/carts"
]

def test_endpoint(endpoint: str) -> bool:
   ### Testet einen einzelnen Endpoint und gibt True/False zurück. 
    url = BASE_URL + endpoint
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print(f"✅ {endpoint} - Pass")
            return True
        else:
            print(f"❌ {endpoint} - Fail (Status {response.status_code})")
            return False
    except requests.RequestException as e:
        print(f"❌ {endpoint} - Fail ({e})")
        return False

def main():
    print("🔍 Testing API Liveness...\n")

    results = [test_endpoint(ep) for ep in ENDPOINTS]

    passed = sum(results)
    failed = len(results) - passed

    print("\n--- Summary ---")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print("----------------")

if __name__ == "__main__":
    main()