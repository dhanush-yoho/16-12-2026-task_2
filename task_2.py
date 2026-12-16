import csv
import json
from pathlib import Path
import os
import requests
from dotenv import load_dotenv

project_folder = Path(__file__).resolve().parent
csv_path = project_folder.parent / "task_1" / "employees.csv"

with csv_path.open(mode="r", newline="", encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)
    employees = list(reader)

# CSV fields are text; convert these fields so JSON stores numbers as numbers.
for employee in employees:
    employee["id"] = int(employee["id"])
    employee["salary"] = int(employee["salary"])

# Save all employees as JSON.
employees_json_path = project_folder / "employees.json"
with employees_json_path.open(mode="w", encoding="utf-8") as json_file:
    json.dump(employees, json_file, indent=4)

# Keep employees whose salary is strictly greater than 50,000.
high_earners = [
    employee for employee in employees
    if employee["salary"] > 50000
]

# Write those employees to a new CSV.
high_earners_path = project_folder / "high_earners.csv"
with high_earners_path.open(mode="w", newline="", encoding="utf-8") as csv_file:
    writer = csv.DictWriter(csv_file, fieldnames=employees[0].keys())
    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")

load_dotenv(dotenv_path=project_folder / ".env")
api_key = os.getenv("API_KEY")

# Print only whether the value loaded. Never print the key itself.
print("API key loaded:", bool(api_key))

users_url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(users_url, timeout=5)
    response.raise_for_status()
    users = response.json()

    for user in users[:3]:
        print(f"{user.get('id')} - {user.get('name')} - {user.get('email')}")

    users_for_json = []

    for user in users:
        address = user.get("address") or {}

        users_for_json.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": address.get("city"),
        })

    with (project_folder / "users.json").open(
        mode="w", encoding="utf-8"
    ) as json_file:
        json.dump(users_for_json, json_file, indent=4)

    print("Saved nested user data to users.json")

except requests.exceptions.Timeout:
    print("Users request timed out.")
except requests.exceptions.ConnectionError:
    print("Could not connect to the users API.")
except requests.exceptions.HTTPError as error:
    print(f"Users API returned an HTTP error: {error}")


not_found_url = "https://jsonplaceholder.typicode.com/users/9999"

try:
    not_found_response = requests.get(not_found_url, timeout=5)

    if not_found_response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        not_found_response.raise_for_status()
        print(f"/users/9999 -> unexpected status {not_found_response.status_code}")

except requests.exceptions.Timeout:
    print("/users/9999 request timed out.")
except requests.exceptions.ConnectionError:
    print("Could not connect while requesting /users/9999.")
except requests.exceptions.HTTPError as error:
    print(f"HTTP error for /users/9999: {error}")    