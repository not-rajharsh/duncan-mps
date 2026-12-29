import requests

def get_package_info(name):
    url = f"https://pypi.org/pypi/{name}/json"
    try:
        response = requests.get(url, timeout = 10)
        response.raise_for_status()
        if response.status_code == 404:
            return None
        elif response.status_code == 200:
            return response.json()["info"]

    except requests.Timeout:
        print("Requests timed out after 10 seconds")
    except requests.RequestException as exc:
        print(f"Request Failed: {exc}")


if __name__ == "__main__":
    print(get_package_info("requests"))
    print(get_package_info("no-such-pkg-xyz"))
