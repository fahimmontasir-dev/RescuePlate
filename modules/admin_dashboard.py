
from datetime import datetime

from modules.donation import load_donations
from modules.recipient import load_requests
from modules.matching import find_matching_donations
from modules.distribution import review_pending_requests
from modules.distribution import manage_distribution_menu



# Display all food donations.
def view_all_donations():

    print("\n========== ALL FOOD DONATIONS ==========")

    donations = load_donations()

    if not donations:
        print("\nNo food donations have been registered.")
        return

    for number, donation in enumerate(donations, start=1):

        print(f"\nDonation #{number}")
        print("-" * 45)

        print(f"Food: {donation['food_name']}")
        print(f"Category: {donation['food_category']}")
        print(f"Description: {donation.get('description', 'N/A')}")
        print(f"Quantity: {donation['quantity']} portions")
        print(f"Donor: {donation['donor_email']}")
        print(f"Pickup Location: {donation['pickup_location']}")
        print(f"Collection Deadline: {donation['collection_deadline']}")
        print(f"Status: {donation['status'].capitalize()}")

        print("-" * 45)


# Display all food requests.
def view_all_food_requests():

    print("\n========== ALL FOOD REQUESTS ==========")

    requests = load_requests()

    if not requests:
        print("\nNo food requests have been submitted.")
        return

    for number, request in enumerate(requests, start=1):

        print(f"\nRequest #{number}")
        print("-" * 45)

        print(f"Request ID: {request['request_id']}")
        print(f"Recipient: {request['recipient_email']}")
        print(f"Food Category: {request['food_category']}")
        print(f"Description: {request.get('description', 'N/A')}")
        print(f"Requested Quantity: {request['quantity']} portions")
        print(f"People to Feed: {request.get('people_count', 'N/A')}")
        print(f"Urgency: {request['urgency']}")
        print(f"Required Date: {request['required_date']}")

        if request.get("preferred_donation"):
            print(f"Preferred Donation: {request['preferred_donation']}")
            print(f"Donation ID: {request.get('donation_id')}")
        else:
            print("Preferred Donation: Not selected")

        print(f"Pickup Location: {request['pickup_location']}")
        print(f"Status: {request['status'].capitalize()}")

        print("-" * 45)


# Display matching recommendations for pending requests.
def view_matching_recommendations():

    print("\n========== MATCHING RECOMMENDATIONS ==========")

    requests = load_requests()
    donations = load_donations()

    pending_requests = [
        request for request in requests
        if request["status"] == "pending"
    ]

    if not pending_requests:
        print("\nThere are no pending food requests.")
        return

    current_time = datetime.now()

    for number, request in enumerate(pending_requests, start=1):

        print(f"\nREQUEST #{number}")
        print("=" * 45)

        print(f"Recipient: {request['recipient_email']}")
        print(f"Food Category: {request['food_category']}")
        print(f"Requested Quantity: {request['quantity']} portions")
        print(f"Urgency: {request['urgency']}")
        print(f"Required Date: {request['required_date']}")

        # Recipient selected a preferred donation.
        if request.get("donation_id"):

            print("\nRecipient's Preferred Donation:")

            selected_donation = next(
                (
                    donation for donation in donations
                    if donation["donation_id"] == request["donation_id"]
                ),
                None
            )

            if selected_donation is None:
                print("Selected donation could not be found.")
                print("Admin Review: Cannot proceed.")

            else:
                print(f"Food: {selected_donation['food_name']}")
                print(
                    f"Available Quantity: "
                    f"{selected_donation['quantity']} portions"
                )
                print(
                    f"Pickup Location: "
                    f"{selected_donation['pickup_location']}"
                )
                print(
                    f"Collection Deadline: "
                    f"{selected_donation['collection_deadline']}"
                )

                try:
                    deadline = datetime.strptime(
                        selected_donation["collection_deadline"],
                        "%Y-%m-%d %H:%M"
                    )
                except ValueError:
                    deadline = None

                enough_quantity = (
                    selected_donation["quantity"] >= request["quantity"]
                )

                available = (
                    selected_donation["status"] == "available"
                    and deadline is not None
                    and deadline > current_time
                )

                if available and enough_quantity:
                    print("\nAvailability: Suitable")
                    print("Admin Review: Ready for approval.")

                elif not available:
                    print("\nAvailability: Donation is unavailable or expired.")
                    print("Admin Review: Cannot approve.")

                else:
                    print("\nAvailability: Insufficient quantity.")
                    print("Admin Review: Cannot approve.")

        # Recipient did not select a donation.
        else:

            print("\nSearching for suitable donations...")

            matches = find_matching_donations(request)

            if not matches:
                print("No suitable donations found.")

            else:
                print(f"\nFound {len(matches)} matching donation(s):")

                for match_number, donation in enumerate(matches, start=1):

                    print(f"\nMatch #{match_number}")
                    print("-" * 40)

                    print(f"Food: {donation['food_name']}")
                    print(f"Category: {donation['food_category']}")
                    print(
                        f"Available Quantity: "
                        f"{donation['quantity']} portions"
                    )
                    print(f"Pickup Location: {donation['pickup_location']}")
                    print(
                        f"Collection Deadline: "
                        f"{donation['collection_deadline']}"
                    )
                    print(f"Priority Score: {donation['score']}")

        print("\n" + "=" * 45)


# Main admin dashboard.
def display_admin_dashboard():

    while True:

        print("\n" + "=" * 45)
        print("             ADMIN DASHBOARD")
        print("=" * 45)

        print("\n1. View All Food Donations")
        print("2. View All Food Requests")
        print("3. View Matching Recommendations")
        print("4. Review & Approve Requests")
        print("5. Manage Distribution")
        print("6. Logout")

        print("\n" + "=" * 45)

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            view_all_donations()

        elif choice == "2":
            view_all_food_requests()

        elif choice == "3":
            view_matching_recommendations()

        elif choice == "4":
            review_pending_requests()

        elif choice == "5":
            manage_distribution_menu()

        elif choice == "6":
            print("\nLogging out...")
            return

        else:
            print("\nInvalid choice. Please select 1-6.")

        input("\nPress Enter to continue...")
