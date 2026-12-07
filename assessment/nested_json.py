import json


def get_nested(data, path):
    value = data

    for key in path.split("."):
        value = value[key]

    return value


json_data = """
{
    "user": {
        "name": "raeez",
        "profile": {
            "email": "raeez@example.com",
            "age": 21
        },
        "address": {
            "city": "Bengaluru",
            "country": "India"
        }
    }
}
"""

try:
    data = json.loads(json_data)

    fields = {
        "Name": "user.name",
        "Email": "user.profile.email",
        "Age": "user.profile.age",
        "City": "user.address.city",
        "Country": "user.address.country"
    }

    print("===== USER REPORT =====")

    for label, path in fields.items():
        print(f"{label}: {get_nested(data, path)}")

    print("=======================")

except (KeyError, TypeError, ValueError) as error:
    print("JSON extraction error:", error)
