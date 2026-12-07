import argparse
import requests
from urllib.parse import urlparse


def validate_url(url):
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise argparse.ArgumentTypeError("Invalid API URL")
    return url


def main():
    parser = argparse.ArgumentParser(
        description="Fetch and display API information"
    )

    parser.add_argument(
        "--url",
        required=True,
        type=validate_url,
        help="API URL"
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=10,
        help="Request timeout in seconds"
    )

    args = parser.parse_args()

    if args.timeout <= 0:
        parser.error("Timeout must be greater than zero")

    try:
        response = requests.get(args.url, timeout=args.timeout)

        if response.status_code != 200:
            print("API Error:", response.status_code)
            return

        data = response.json()

        if not isinstance(data, dict):
            print("Error: Expected a JSON object.")
            return

        print("\n===== API REPORT =====")

        for key, value in data.items():
            if not isinstance(value, (dict, list)):
                print(f"{key}: {value}")

        print("======================")

    except requests.exceptions.Timeout:
        print("Error: API request timed out.")

    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to API.")

    except requests.exceptions.RequestException as error:
        print("Request error:", error)

    except ValueError:
        print("Error: Invalid JSON response.")


if __name__ == "__main__":
    main()
