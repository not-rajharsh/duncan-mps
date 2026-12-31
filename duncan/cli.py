import sys

import requests

from duncan.download import download_package
from duncan.extract import extract_package


def show_duncan_banner():
    cyan = "\033[96m"
    bold = "\033[1m"
    reset = "\033[0m"

    if not sys.stdout.isatty():
        cyan = bold = reset = ""

    banner = [
        f"{bold}{cyan}  ____  _   _ _   _  ____    _    _   _  {reset}",
        f"{bold}{cyan} |  _ \\| | | | \\ | |/ ___|  / \\  | \\ | | {reset}",
        f"{bold}{cyan} | | | | | | |  \\| | |     / _ \\ |  \\| | {reset}",
        f"{bold}{cyan} | |_| | |_| | |\\  | |___ / ___ \\| |\\  | {reset}",
        f"{bold}{cyan} |____/ \\___/|_| \\_|\\____/_/   \\_\\_| \\_| {reset}",
        f"{cyan}<>===[==================================> {reset}",
        "v0.1.0  |  MALICIOUS PACKAGE SCANNER",
    ]

    print("\n".join(banner))


def main():
    show_duncan_banner()

    if len(sys.argv) != 3:
        print("Usage: duncan <name> <version>")
        sys.exit(2)
    name, version = sys.argv[1], sys.argv[2]

    try:
        path = download_package(name, version)
        if not path:
            print("Package, version or files not found")
            sys.exit(1)
        print(f"Downloaded {path.name} ({path.stat().st_size} bytes)")

        dest = f"extracted/{name}-{version}"
        files = extract_package(path, dest)
        print(f"{len(files)} files extracted to {dest}")

    except requests.exceptions.Timeout:
        print("Could not check package: request timed out")
        sys.exit(1)
    except requests.exceptions.ConnectionError:
        print("Could not check package: connection failed")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"Could not check package: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Warning: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()