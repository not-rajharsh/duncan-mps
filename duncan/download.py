import requests
import hashlib
from pathlib import Path

def download_package(name, version, dest_dir = "downloads"):
    main = f"https://pypi.org/pypi/{name}/{version}/json"


    response = requests.get(main, timeout = 10)
    if response.status_code == 404:
        return None
    response.raise_for_status()

    urls = response.json().get("urls") or []
    if not urls:
        return None

    chosen = urls[0]
    for item in urls:
        if item.get("packagetype") == "sdist":
            chosen = item
            break

    file_response = requests.get(chosen['url'], timeout=30)
    file_response.raise_for_status()

    if hashlib.sha256(file_response.content).hexdigest() == chosen.get("digests", {}).get("sha256"):
        output_dir = Path(dest_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        output_path = output_dir / chosen["filename"]
        output_path.write_bytes(file_response.content)
        return output_path

    else:
        raise ValueError("SHA-256 mismatch")


if __name__ == "__main__":
    path = download_package("requests", "0.0.0.0")
    if path:
        print(f"Downloaded {path.name} ({path.stat().st_size} bytes)")
    else:
        print("Package, version or files not found")
