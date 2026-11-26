
import json
import uuid

from pathlib import Path
from datetime import datetime

from modules.donation import load_donations, save_donations
from modules.recipient import load_requests, save_requests
from modules.matching import find_matching_donations


BASE_DIR = Path(__file__).resolve().parent.parent
DISTRIBUTIONS_FILE = BASE_DIR / "data" / "distributions.json"


def load_distributions():
    with open(DISTRIBUTIONS_FILE, "r") as file:
        return json.load(file)


def save_distributions(distributions):
    with open(DISTRIBUTIONS_FILE, "w") as file:
        json.dump(distributions, file, indent=4)


def approve_food_request(request_id):
    requests = load_requests()
    donations = load_donations()
    distributions = load_distributions()

    # Find the selected request.
    request = next(
        (item for item in requests
         if item["request_id"] == request_id),
        None
    )

    if request is None:
        print("\nRequest not found.")
        return

    if request["status"] != "pending":
        print("\nThis request has already been processed.")
        return

    donation_id = request.get("donation_id")

    # A donation must be selected before approval.
    if not donation_id:
        print("\nThis request does not have a selected donation.")
        print("Please select a suitable donation first.")
        return

    # Find the selected donation.
    donation = next(
        (item for item in donations
         if item["donation_id"] == donation_id),
        None
    )

    if donation is None:
        print("\nThe selected donation could not be found.")
        return

    # Check donation availability.
    if donation["status"] != "available":
        print("\nThis donation is no longer available.")
        return

    if donation["quantity"] < request["quantity"]:
        print("\nInsufficient donation quantity.")
        print(f"Available: {donation['quantity']} portions")
        print(f"Requested: {request['quantity']} portions")
        return

    # Deduct the approved quantity.
    donation["quantity"] -= request["quantity"]

    if donation["quantity"] == 0:
        donation["status"] = "reserved"

    # Update request status.
    request["status"] = "approved"
    request["approval_date"] = datetime.now().strftime(
        "%Y-%m-%d %H:%M"
    )

    # Create distribution record.
    distribution = {
        "distribution_id": str(uuid.uuid4()),
        "request_id": request["request_id"],
        "donation_id": donation["donation_id"],
        "donor_email": donation["donor_email"],
        "recipient_email": request["recipient_email"],
        "food_name": donation["food_name"],
        "allocated_quantity": request["quantity"],
        "pickup_location": donation["pickup_location"],
        "approval_date": request["approval_date"],
        "distribution_date": None,
        "status": "approved"
    }

    distributions.append(distribution)

    # Save all changes.
    save_donations(donations)
    save_requests(requests)
    save_distributions(distributions)

    print("\nFood request approved successfully!")
    print(f"Food: {donation['food_name']}")
    print(f"Allocated quantity: {request['quantity']} portions")
    print(f"Remaining donation: {donation['quantity']} portions")


def reject_food_request(request_id):
    requests = load_requests()

    request = next(
        (item for item in requests
         if item["request_id"] == request_id),
        None
    )

    if request is None:
        print("\nRequest not found.")
        return

    if request["status"] != "pending":
        print("\nThis request has already been processed.")
        return

    reason = input("\nEnter rejection reason: ").strip()

    request["status"] = "rejected"
    request["rejection_reason"] = reason
    request["rejection_date"] = datetime.now().strftime(
        "%Y-%m-%d %H:%M"
    )

    save_requests(requests)

    print("\nFood request rejected successfully!")


def view_all_distributions():
    distributions = load_distributions()

    print("\n========== DISTRIBUTION RECORDS ==========")

    if not distributions:
        print("\nNo distribution records found.")
        return

    for index, distribution in enumerate(distributions, start=1):
        print(f"\nDISTRIBUTION #{index}")
        print("-" * 40)
        print(f"Food: {distribution['food_name']}")
        print(f"Quantity: {distribution['allocated_quantity']} portions")
        print(f"Recipient: {distribution['recipient_email']}")
        print(f"Pickup Location: {distribution['pickup_location']}")
        print(f"Status: {distribution['status']}")


def mark_distribution_completed(distribution_id):
    distributions = load_distributions()
    requests = load_requests()

    distribution = next(
        (item for item in distributions
         if item["distribution_id"] == distribution_id),
        None
    )

    if distribution is None:
        print("\nDistribution record not found.")
        return

    if distribution["status"] != "approved":
        print("\nThis distribution cannot be completed.")
        return

    distribution["status"] = "distributed"
    distribution["distribution_date"] = datetime.now().strftime(
        "%Y-%m-%d %H:%M"
    )

    # Update the related request.
    for request in requests:
        if request["request_id"] == distribution["request_id"]:
            request["status"] = "completed"
            request["completion_date"] = distribution["distribution_date"]
            break

    save_distributions(distributions)
    save_requests(requests)

    print("\nDistribution marked as completed!")


def review_pending_requests():
    requests = load_requests()

    pending_requests = [
        request for request in requests
        if request["status"] == "pending"
    ]

    print("\n========== REVIEW FOOD REQUESTS ==========")

    if not pending_requests:
        print("\nNo pending requests found.")
        return

    for index, request in enumerate(pending_requests, start=1):
        print(f"\nREQUEST #{index}")
        print("-" * 40)
        print(f"Recipient: {request['recipient_email']}")
        print(f"Category: {request['food_category']}")
        print(f"Quantity: {request['quantity']} portions")
        print(f"Urgency: {request['urgency']}")
        print(f"Required Date: {request['required_date']}")

        donation_id = request.get("donation_id")

        # Find a donation if the recipient has not selected one.
        if not donation_id:
            matches = find_matching_donations(request)

            if not matches:
                print("\nNo suitable donations available.")
                continue

            print("\nAvailable Matching Donations:")

            for match_index, donation in enumerate(matches, start=1):
                print(f"\n{match_index}. {donation['food_name']}")
                print(f"   Quantity: {donation['quantity']} portions")
                print(f"   Location: {donation['pickup_location']}")
                print(f"   Priority Score: {donation['score']}")

            print("\n0. Skip this request")

            try:
                choice = int(input("\nSelect a donation: "))
            except ValueError:
                print("\nInvalid selection. Request skipped.")
                continue

            if choice == 0:
                continue

            if choice < 1 or choice > len(matches):
                print("\nInvalid selection. Request skipped.")
                continue

            selected = matches[choice - 1]

            request["donation_id"] = selected["donation_id"]
            request["preferred_donation"] = selected["food_name"]
            request["pickup_location"] = selected["pickup_location"]

            save_requests(requests)

        else:
            print(f"\nSelected Donation: {request.get('preferred_donation')}")

        print("\n1. Approve Request")
        print("2. Reject Request")
        print("3. Skip Request")

        action = input("\nChoose an action: ").strip()

        if action == "1":
            approve_food_request(request["request_id"])

        elif action == "2":
            reject_food_request(request["request_id"])

        elif action == "3":
            print("\nRequest skipped.")

        else:
            print("\nInvalid choice. Request skipped.")


def manage_distribution_menu():

    while True:

        distributions = load_distributions()

        approved_distributions = [
            item for item in distributions
            if item["status"] == "approved"
        ]

        print("\n========== DISTRIBUTION MANAGEMENT ==========")

        if not approved_distributions:
            print("\nNo approved distributions are waiting for collection.")
            return

        print("\nApproved Distributions:")

        for number, distribution in enumerate(
            approved_distributions, start=1
        ):
            print(f"\nDISTRIBUTION #{number}")
            print("-" * 40)
            print(f"Food: {distribution['food_name']}")
            print(f"Quantity: {distribution['allocated_quantity']} portions")
            print(f"Recipient: {distribution['recipient_email']}")
            print(f"Donor: {distribution['donor_email']}")
            print(f"Pickup Location: {distribution['pickup_location']}")
            print(f"Approval Date: {distribution['approval_date']}")
            print(f"Status: {distribution['status'].capitalize()}")

        print("\n0. Back to Admin Dashboard")

        try:
            choice = int(input("\nSelect a distribution to complete: "))
        except ValueError:
            print("\nPlease enter a valid number.")
            continue

        if choice == 0:
            return

        if choice < 1 or choice > len(approved_distributions):
            print("\nInvalid selection.")
            continue

        selected = approved_distributions[choice - 1]

        print("\nConfirm Food Collection")
        print(f"Food: {selected['food_name']}")
        print(f"Recipient: {selected['recipient_email']}")
        print(f"Quantity: {selected['allocated_quantity']} portions")

        confirmation = input(
            "\nHas the recipient collected this food? (y/n): "
        ).strip().lower()

        if confirmation == "y":
            mark_distribution_completed(selected["distribution_id"])

        elif confirmation == "n":
            print("\nDistribution was not changed.")

        else:
            print("\nInvalid confirmation.")

        input("\nPress Enter to continue...")
