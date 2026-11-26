
from modules.recipient import (
    submit_food_request,
    view_my_food_requests,
    update_food_request,
    cancel_food_request,
    view_request_history,
    find_donations_for_request,
    browse_available_donations
)


def display_recipient_dashboard(recipient):
    while True:
        print("\n" + "=" * 45)
        print("          RECIPIENT DASHBOARD")
        print("=" * 45)

        print(f"\nWelcome, {recipient['name']}!\n")

        print("1. Submit a Food Request")
        print("2. View My Food Requests")
        print("3. Update Food Request")
        print("4. Cancel Food Request")
        print("5. View Request History")
        print("6. Check Food Availability")
        print("7. Browse Available Donations")
        print("8. Logout")

        print("\n" + "=" * 45)

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            submit_food_request(recipient)

        elif choice == "2":
            view_my_food_requests(recipient)

        elif choice == "3":
            update_food_request(recipient)

        elif choice == "4":
            cancel_food_request(recipient)

        elif choice == "5":
            view_request_history(recipient)

        elif choice == "6":
            find_donations_for_request(recipient)

        elif choice == "7":
            browse_available_donations(recipient)

        elif choice == "8":
            print("\nLogging out...")
            return

        else:
            print("\nInvalid choice. Please select 1-8.")

        input("\nPress Enter to continue...")
