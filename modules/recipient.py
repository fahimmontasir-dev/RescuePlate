
import json
import uuid

from pathlib import Path
from datetime import datetime

from modules.matching import find_matching_donations
from modules.donation import load_donations


# Locate the data files.
BASE_DIR = Path(__file__).resolve().parent.parent
REQUESTS_FILE = BASE_DIR / "data" / "food_requests.json"


FOOD_CATEGORIES = [
    "Cooked Meals",
    "Bakery",
    "Fruits",
    "Vegetables",
    "Dairy",
    "Packaged Food",
    "Other"
]

URGENCY_LEVELS = ["Low", "Medium", "High"]


# Load food requests.
def load_requests():
    with open(REQUESTS_FILE, "r") as file:
        return json.load(file)


# Save food requests.
def save_requests(requests):
    with open(REQUESTS_FILE, "w") as file:
        json.dump(requests, file, indent=4)


# Submit a general food request.
def submit_food_request(recipient):

    print("\n========== SUBMIT FOOD REQUEST ==========")

    print("\nAvailable Food Categories:")

    for number, category in enumerate(FOOD_CATEGORIES, start=1):
        print(f"{number}. {category}")

    choice = input("\nSelect food category (1-7): ").strip()

    if not choice.isdigit() or not 1 <= int(choice) <= 7:
        print("\nInvalid category selection.")
        return

    food_category = FOOD_CATEGORIES[int(choice) - 1]

    description = input("\nDescribe the food you need: ").strip()
    quantity = input("Required number of portions: ").strip()
    people_count = input("Number of people to feed: ").strip()

    print("\nUrgency Level:")

    for number, level in enumerate(URGENCY_LEVELS, start=1):
        print(f"{number}. {level}")

    urgency_choice = input("\nSelect urgency (1-3): ").strip()

    if not urgency_choice.isdigit() or not 1 <= int(urgency_choice) <= 3:
        print("\nInvalid urgency selection.")
        return

    urgency = URGENCY_LEVELS[int(urgency_choice) - 1]

    required_date = input(
        "\nRequired Date (YYYY-MM-DD): "
    ).strip()

    pickup_location = input("Pickup Location: ").strip()
    additional_notes = input("Additional Notes (optional): ").strip()

    if not description or not pickup_location:
        print("\nDescription and pickup location are required.")
        return

    if not quantity.isdigit() or int(quantity) <= 0:
        print("\nPlease enter a valid quantity.")
        return

    if not people_count.isdigit() or int(people_count) <= 0:
        print("\nPlease enter a valid number of people.")
        return

    try:
        required_date = datetime.strptime(required_date, "%Y-%m-%d")
    except ValueError:
        print("\nInvalid date format. Please use YYYY-MM-DD.")
        return

    if required_date.date() < datetime.now().date():
        print("\nRequired date cannot be in the past.")
        return

    new_request = {
        "request_id": str(uuid.uuid4()),
        "recipient_email": recipient["email"],
        "donation_id": None,
        "preferred_donation": None,
        "food_category": food_category,
        "description": description,
        "quantity": int(quantity),
        "people_count": int(people_count),
        "urgency": urgency,
        "required_date": required_date.strftime("%Y-%m-%d"),
        "pickup_location": pickup_location,
        "additional_notes": additional_notes,
        "registration_date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "status": "pending"
    }

    requests = load_requests()
    requests.append(new_request)
    save_requests(requests)

    print("\n" + "=" * 40)
    print("FOOD REQUEST SUBMITTED SUCCESSFULLY!")
    print("=" * 40)

    print(f"Category: {food_category}")
    print(f"Quantity: {quantity} portions")
    print(f"People to feed: {people_count}")
    print(f"Urgency: {urgency}")
    print(f"Required Date: {required_date.strftime('%Y-%m-%d')}")
    print("Status: Pending")


# Browse all available food donations and select one.
def browse_available_donations(recipient):

    print("\n========== BROWSE AVAILABLE DONATIONS ==========")

    donations = load_donations()
    available_donations = []

    current_time = datetime.now()

    # Find donations that are available and not expired.
    for donation in donations:

        if donation.get("status") != "available":
            continue

        if donation.get("quantity", 0) <= 0:
            continue

        try:
            deadline = datetime.strptime(
                donation["collection_deadline"],
                "%Y-%m-%d %H:%M"
            )
        except (ValueError, KeyError):
            continue

        if deadline <= current_time:
            continue

        available_donations.append(donation)

    if not available_donations:
        print("\nSorry! There are currently no available donations.")
        return

    # Display available donations.
    for number, donation in enumerate(available_donations, start=1):

        print(f"\nDonation #{number}")
        print("-" * 40)

        print(f"Food: {donation['food_name']}")
        print(f"Category: {donation['food_category']}")
        print(f"Description: {donation.get('description', 'N/A')}")
        print(f"Available Quantity: {donation['quantity']} portions")
        print(f"Pickup Location: {donation['pickup_location']}")
        print(f"Collection Deadline: {donation['collection_deadline']}")

        print("-" * 40)

    # Let recipient select a preferred donation.
    choice = input(
        "\nSelect a donation to request (0 to go back): "
    ).strip()

    if choice == "0":
        print("\nReturning to recipient dashboard.")
        return

    if not choice.isdigit() or not 1 <= int(choice) <= len(available_donations):
        print("\nInvalid donation selection.")
        return

    selected_donation = available_donations[int(choice) - 1]

    print("\n========== SELECTED DONATION ==========")
    print(f"Food: {selected_donation['food_name']}")
    print(f"Available Quantity: {selected_donation['quantity']} portions")
    print(f"Pickup Location: {selected_donation['pickup_location']}")

    # Ask how much food the recipient needs.
    quantity = input("\nHow many portions do you need? ").strip()

    if not quantity.isdigit() or int(quantity) <= 0:
        print("\nPlease enter a valid quantity.")
        return

    if int(quantity) > selected_donation["quantity"]:
        print("\nRequested quantity exceeds the available quantity.")
        return

    people_count = input("Number of people to feed: ").strip()

    if not people_count.isdigit() or int(people_count) <= 0:
        print("\nPlease enter a valid number of people.")
        return

    # Select urgency.
    print("\nUrgency Level:")

    for number, level in enumerate(URGENCY_LEVELS, start=1):
        print(f"{number}. {level}")

    urgency_choice = input("\nSelect urgency (1-3): ").strip()

    if not urgency_choice.isdigit() or not 1 <= int(urgency_choice) <= 3:
        print("\nInvalid urgency selection.")
        return

    urgency = URGENCY_LEVELS[int(urgency_choice) - 1]

    # Validate required date.
    required_date = input(
        "\nWhen do you need this food? (YYYY-MM-DD): "
    ).strip()

    try:
        required_date = datetime.strptime(required_date, "%Y-%m-%d")
    except ValueError:
        print("\nInvalid date format. Please use YYYY-MM-DD.")
        return

    if required_date.date() < datetime.now().date():
        print("\nRequired date cannot be in the past.")
        return

    donation_deadline = datetime.strptime(
        selected_donation["collection_deadline"],
        "%Y-%m-%d %H:%M"
    )

    if required_date.date() > donation_deadline.date():
        print("\nYour required date is after the donation collection deadline.")
        return

    additional_notes = input("Additional Notes (optional): ").strip()

    # Create a request linked to the selected donation.
    new_request = {
        "request_id": str(uuid.uuid4()),
        "recipient_email": recipient["email"],
        "donation_id": selected_donation["donation_id"],
        "preferred_donation": selected_donation["food_name"],
        "food_category": selected_donation["food_category"],
        "description": selected_donation.get("description", ""),
        "quantity": int(quantity),
        "people_count": int(people_count),
        "urgency": urgency,
        "required_date": required_date.strftime("%Y-%m-%d"),
        "pickup_location": selected_donation["pickup_location"],
        "additional_notes": additional_notes,
        "registration_date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "status": "pending"
    }

    # Save the request.
    requests = load_requests()
    requests.append(new_request)
    save_requests(requests)

    print("\n" + "=" * 45)
    print("FOOD REQUEST SUBMITTED SUCCESSFULLY!")
    print("=" * 45)

    print(f"Selected Food: {selected_donation['food_name']}")
    print(f"Requested Quantity: {quantity} portions")
    print(f"People to Feed: {people_count}")
    print(f"Pickup Location: {selected_donation['pickup_location']}")
    print("Request Status: Pending Admin Approval")
    print("\nThe donation quantity has NOT been deducted yet.")
    print("Please wait for the administrator's decision.")


# View requests submitted by the logged-in recipient.
def view_my_food_requests(recipient):

    print("\n========== MY FOOD REQUESTS ==========")

    requests = load_requests()

    my_requests = [
        request for request in requests
        if request["recipient_email"] == recipient["email"]
    ]

    if not my_requests:
        print("\nYou haven't submitted any food requests yet.")
        return

    for number, request in enumerate(my_requests, start=1):

        print(f"\nRequest #{number}")
        print("-" * 40)

        print(f"Category: {request['food_category']}")
        print(f"Description: {request['description']}")
        print(f"Quantity: {request['quantity']} portions")
        print(f"People to feed: {request['people_count']}")
        print(f"Urgency: {request['urgency']}")
        print(f"Required Date: {request['required_date']}")
        print(f"Pickup Location: {request['pickup_location']}")

        if request.get("preferred_donation"):
            print(f"Preferred Donation: {request['preferred_donation']}")

        print(f"Status: {request['status'].capitalize()}")
        print("-" * 40)


# Update a pending food request.
def update_food_request(recipient):

    print("\n========== UPDATE FOOD REQUEST ==========")

    requests = load_requests()

    my_requests = [
        request for request in requests
        if request["recipient_email"] == recipient["email"]
        and request["status"] == "pending"
    ]

    if not my_requests:
        print("\nYou have no pending requests to update.")
        return

    for number, request in enumerate(my_requests, start=1):
        print(
            f"{number}. {request['food_category']} | "
            f"{request['quantity']} portions | "
            f"{request['required_date']}"
        )

    choice = input("\nSelect a request to update: ").strip()

    if not choice.isdigit() or not 1 <= int(choice) <= len(my_requests):
        print("\nInvalid selection.")
        return

    selected_request = my_requests[int(choice) - 1]

    print("\nWhat would you like to update?")
    print("1. Food Category")
    print("2. Description")
    print("3. Quantity")
    print("4. Number of People")
    print("5. Urgency")
    print("6. Required Date")
    print("7. Pickup Location")
    print("8. Additional Notes")

    # A donation-linked request must keep its selected donation details.
    if selected_request.get("donation_id"):
        print("\nThis request is linked to a selected donation.")
        print("Food category, quantity and pickup location cannot be changed here.")

    field_choice = input("\nSelect a field (1-8): ").strip()

    if selected_request.get("donation_id") and field_choice in ["1", "3", "7"]:
        print("\nThis field cannot be changed for a selected donation request.")
        return

    if field_choice == "1":

        for number, category in enumerate(FOOD_CATEGORIES, start=1):
            print(f"{number}. {category}")

        value = input("Select food category: ").strip()

        if not value.isdigit() or not 1 <= int(value) <= len(FOOD_CATEGORIES):
            print("\nInvalid category.")
            return

        selected_request["food_category"] = FOOD_CATEGORIES[int(value) - 1]

    elif field_choice == "2":

        value = input("Enter new description: ").strip()

        if not value:
            print("\nDescription cannot be empty.")
            return

        selected_request["description"] = value

    elif field_choice == "3":

        value = input("Enter new quantity: ").strip()

        if not value.isdigit() or int(value) <= 0:
            print("\nInvalid quantity.")
            return

        selected_request["quantity"] = int(value)

    elif field_choice == "4":

        value = input("Enter new number of people: ").strip()

        if not value.isdigit() or int(value) <= 0:
            print("\nInvalid number of people.")
            return

        selected_request["people_count"] = int(value)

    elif field_choice == "5":

        for number, level in enumerate(URGENCY_LEVELS, start=1):
            print(f"{number}. {level}")

        value = input("Select urgency: ").strip()

        if not value.isdigit() or not 1 <= int(value) <= 3:
            print("\nInvalid urgency.")
            return

        selected_request["urgency"] = URGENCY_LEVELS[int(value) - 1]

    elif field_choice == "6":

        value = input("Enter new required date (YYYY-MM-DD): ").strip()

        try:
            new_date = datetime.strptime(value, "%Y-%m-%d")
        except ValueError:
            print("\nInvalid date format.")
            return

        if new_date.date() < datetime.now().date():
            print("\nRequired date cannot be in the past.")
            return

        selected_request["required_date"] = new_date.strftime("%Y-%m-%d")

    elif field_choice == "7":

        value = input("Enter new pickup location: ").strip()

        if not value:
            print("\nPickup location cannot be empty.")
            return

        selected_request["pickup_location"] = value

    elif field_choice == "8":

        selected_request["additional_notes"] = input(
            "Enter new additional notes: "
        ).strip()

    else:
        print("\nInvalid selection.")
        return

    save_requests(requests)

    print("\nFood request updated successfully!")


# Cancel a pending food request.
def cancel_food_request(recipient):

    print("\n========== CANCEL FOOD REQUEST ==========")

    requests = load_requests()

    my_requests = [
        request for request in requests
        if request["recipient_email"] == recipient["email"]
        and request["status"] == "pending"
    ]

    if not my_requests:
        print("\nYou have no pending requests to cancel.")
        return

    for number, request in enumerate(my_requests, start=1):
        print(
            f"{number}. {request['food_category']} | "
            f"{request['quantity']} portions | "
            f"{request['required_date']}"
        )

    choice = input("\nSelect a request to cancel: ").strip()

    if not choice.isdigit() or not 1 <= int(choice) <= len(my_requests):
        print("\nInvalid selection.")
        return

    selected_request = my_requests[int(choice) - 1]

    confirmation = input(
        "\nAre you sure you want to cancel this request? (yes/no): "
    ).strip().lower()

    if confirmation != "yes":
        print("\nCancellation aborted.")
        return

    for request in requests:
        if request["request_id"] == selected_request["request_id"]:
            request["status"] = "cancelled"
            request["cancellation_date"] = datetime.now().strftime(
                "%Y-%m-%d %H:%M"
            )
            break

    save_requests(requests)

    print("\nFood request cancelled successfully!")


# View the complete food request history.
def view_request_history(recipient):

    print("\n========== REQUEST HISTORY ==========")

    requests = load_requests()

    my_requests = [
        request for request in requests
        if request["recipient_email"] == recipient["email"]
    ]

    if not my_requests:
        print("\nYou haven't submitted any food requests yet.")
        return

    my_requests.sort(
        key=lambda request: request["registration_date"],
        reverse=True
    )

    for number, request in enumerate(my_requests, start=1):

        print(f"\nRequest #{number}")
        print("-" * 40)

        print(f"Request ID: {request['request_id']}")
        print(f"Category: {request['food_category']}")
        print(f"Description: {request['description']}")
        print(f"Quantity: {request['quantity']} portions")
        print(f"People to feed: {request['people_count']}")
        print(f"Urgency: {request['urgency']}")
        print(f"Required Date: {request['required_date']}")
        print(f"Pickup Location: {request['pickup_location']}")

        if request.get("preferred_donation"):
            print(f"Preferred Donation: {request['preferred_donation']}")

        print(f"Submitted: {request['registration_date']}")
        print(f"Status: {request['status'].capitalize()}")

        if request["status"] == "cancelled":
            print(f"Cancelled: {request.get('cancellation_date', 'N/A')}")

        print("-" * 40)


# Check food availability for an existing food request.
def find_donations_for_request(recipient):

    print("\n========== CHECK FOOD AVAILABILITY ==========")

    requests = load_requests()

    my_requests = [
        request for request in requests
        if request["recipient_email"] == recipient["email"]
        and request["status"] == "pending"
    ]

    if not my_requests:
        print("\nYou have no pending requests.")
        return

    for number, request in enumerate(my_requests, start=1):

        print(
            f"{number}. {request['food_category']} | "
            f"{request['quantity']} portions | "
            f"Urgency: {request['urgency']}"
        )

    choice = input("\nSelect a request: ").strip()

    if not choice.isdigit() or not 1 <= int(choice) <= len(my_requests):
        print("\nInvalid selection.")
        return

    selected_request = my_requests[int(choice) - 1]

    print("\nChecking food availability...")

    matches = find_matching_donations(selected_request)

    if not matches:
        print("\nSorry! No suitable donations were found.")
        return

    print("\n========== MATCHING DONATIONS ==========")

    for number, donation in enumerate(matches, start=1):

        print(f"\nMatch #{number}")
        print("-" * 40)

        print(f"Food: {donation['food_name']}")
        print(f"Category: {donation['food_category']}")
        print(f"Available Quantity: {donation['quantity']} portions")
        print(f"Pickup Location: {donation['pickup_location']}")
        print(f"Collection Deadline: {donation['collection_deadline']}")
        print(f"Priority Score: {donation['score']}")

        print("-" * 40)
