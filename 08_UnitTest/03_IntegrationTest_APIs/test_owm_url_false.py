import unittest
import requests

class TestWebsiteReachability(unittest.TestCase):

    def test_openweathermap_reachable(self):
        
        url = "https://api.openweathermap.org/data/2.5/weather?q=Berlin&appid=a40d32d92994f36fbf31e815dc7b86b7"
        try:
            response = requests.get(url, timeout=5)
    
        except requests.exceptions.RequestException as e:
            self.fail(f"Website {url} konnte nicht erreicht werden: {e}")
            
    def test_openweathermap_api_reachable(self):
        
        url = "https://api.openweathermap.org/data/2.5/weather?q=Berlin&appid=a40d32d92994f36fbf31e815dc7b86b7"
        try:
            response = requests.get(url, timeout=5)
            # Bei falschem API-Key wird 401 oder 403 erwartet (401: Unauthorized oder 403: Forbidden)
            self.assertIn(response.status_code, [401, 403],
                          f"API {url} nicht erreichbar, Status: {response.status_code}")
        except requests.exceptions.RequestException as e:
            self.fail(f"API {url} konnte nicht erreicht werden: {e}")


if __name__ == "__main__":
    unittest.main()

