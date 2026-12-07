
import requests

API_URL = "https://api.github.com/users/octocat"

try:
    response = requests.get(API_URL, timeout=10)

    if response.status_code == 200:
        user = response.json()

        print("\n===== GitHub User Report =====")
        print("Username:", user.get("login"))
        print("Name:", user.get("name"))
        print("Company:", user.get("company"))
        print("Public Repositories:", user.get("public_repos"))
        print("Followers:", user.get("followers"))
        print("=============================")

    else:
        print("API request failed!")
        print("HTTP Status Code:", response.status_code)

except requests.exceptions.Timeout:
    print("Error: Request timed out.")

except requests.exceptions.RequestException as error:
    print("Network error:", error)

except ValueError:
    print("Error: Invalid JSON response.")
