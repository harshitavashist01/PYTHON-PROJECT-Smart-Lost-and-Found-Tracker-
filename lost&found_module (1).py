
import json
import os
import re
from datetime import datetime, date

FILE_NAME = "items.json"



def load_data():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []



def save_data(items):
    with open(FILE_NAME, "w") as file:
        json.dump(items, file, indent=4)



def get_required_input(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("Error: This field cannot be empty.")



def get_valid_date():
    while True:
        value = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            item_date = datetime.strptime(
                value, "%Y-%m-%d"
            ).date()

            if item_date > date.today():
                print("Error: Date cannot be in the future.")
                continue

            return value

        except ValueError:
            print("Invalid date! Use YYYY-MM-DD.")



def get_valid_contact():
    while True:
        contact = input(
            "Enter email or 10-digit phone number: "
        ).strip()

        email_pattern = r"^[\w.+-]+@[\w-]+(?:\.[\w-]+)+$"
        phone_pattern = r"^[6-9]\d{9}$"

        if (re.fullmatch(email_pattern, contact)
                or re.fullmatch(phone_pattern, contact)):
            return contact

        print("Enter a valid email or Indian mobile number.")



def report_item(item_type):
    items = load_data()

    print(f"\n--- Report {item_type} Item ---")

    name = get_required_input("Item name: ")
    category = get_required_input("Category: ")
    description = get_required_input("Description: ")
    location = get_required_input("Location: ")
    item_date = get_valid_date()
    contact = get_valid_contact()

    item = {
        "id": max(
            (record.get("id", 0) for record in items),
            default=0
        ) + 1,
        "type": item_type,
        "name": name,
        "category": category,
        "description": description,
        "location": location,
        "date": item_date,
        "contact": contact,
        "status": "Active"
    }

    items.append(item)
    save_data(items)

    print("\nReport submitted successfully!")
    print("Report ID:", item["id"])
    print("Type:", item["type"])
    print("Status:", item["status"])


def report_lost_item():
    report_item("Lost")


def report_found_item():
    report_item("Found")



if __name__ == "__main__":
    while True:
        print("\n===== Lost and Found System =====")
        print("1. Report Lost Item")
        print("2. Report Found Item")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            report_lost_item()
        elif choice == "2":
            report_found_item()
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")
