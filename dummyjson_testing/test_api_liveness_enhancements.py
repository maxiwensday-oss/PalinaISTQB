import requests
import argparse
import logging
from datetime import datetime
from colorama import init, Fore, Style

# Farbunterstützung initialisieren
init(autoreset=True)

# zentrale Konfiguration
BASE_URL = "https://dummyjson.com"
ENDPOINTS = {
    "Products List": "/products",
    "Single Product (id=1)": "/products/1",
    "Search Product (q=phone)": "/products/search?q=phone",
    "Products in Category": "/products/category/smartphones",
    "Users List": "/users",
    "User by ID (id=1)": "/users/1",
    "Carts List": "/carts",
    "Carts by ID (id=1)": "/carts/1"
}

## Logging konfigurieren
logging.basicConfig(
    filename="api_test.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def log_result(endpoint: str, success: bool, status: int = None, error: str = None):
    """Ergebnis ins Logfile schreiben."""
    if success:
        logging.info(f"{endpoint} - PASS (Status {status})")
    else:
        logging.error(f"{endpoint} - FAIL ({error or status})")


def test_endpoint(name: str, path: str) -> bool:
    """Testet einen einzelnen Endpoint und gibt True/False zurück."""
    url = BASE_URL + path
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print(f"{Fore.GREEN}✅ {name} ({path}) - PASS")
            log_result(name, True, status=response.status_code)
            return True
        else:
            print(f"{Fore.RED}❌ {name} ({path}) - FAIL (Status {response.status_code})")
            log_result(name, False, status=response.status_code)
            return False
    except requests.RequestException as e:
        print(f"{Fore.RED}❌ {name} ({path}) - FAIL ({e})")
        log_result(name, False, error=str(e))
        return False


def main():
    parser = argparse.ArgumentParser(description="TESTING API ENDPOINTS")
    parser.add_argument(
        "--endpoints",
        nargs="+",
        choices=ENDPOINTS.keys(),
        help="Welche Endpoints sollen getestet werden (Standard: alle)",
    )
    
    args = parser.parse_args()

    selected_endpoints = args.endpoints if args.endpoints else ENDPOINTS.keys()

    print(f"{Fore.CYAN}TESTING API ENDPOINTS ({datetime.now().strftime('%Y-%m-%d %H:%M:%S')})\n")

    results = [test_endpoint(name, ENDPOINTS[name]) for name in selected_endpoints]

    passed = sum(results)
    failed = len(results) - passed

    print(f"\n{Style.BRIGHT}--- Summary ---")
    print(f"{Fore.GREEN}✅ Passed: {passed}")
    print(f"{Fore.RED}❌ Failed: {failed}")
    print(f"{Style.BRIGHT}----------------")

    logging.info(f"Summary: {passed} passed, {failed} failed")


if __name__ == "__main__":
    main()