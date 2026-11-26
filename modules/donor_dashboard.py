from modules.donation import add_donation
from modules.donation import view_my_donations
from modules.donation import update_donation
from modules.donation import remove_donation
from modules.donation import view_donation_history

def display_donor_dashboard(donor):

    while True:

        print("\n" + "=" * 45)
        print("             DONOR DASHBOARD")
        print("=" * 45)

        print(f"\nWelcome, {donor['name']}!\n")

        print("1. Add a New Food Donation")
        print("2. View My Donations")
        print("3. Update Donation Details")
        print("4. Remove a Donation")
        print("5. View Donation History")
        print("6. Logout")

        print("\n" + "=" * 45)

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            add_donation(donor)

        elif choice == "2":
            view_my_donations(donor)
        elif choice == "3":
            update_donation(donor)

        elif choice == "4":
            remove_donation(donor)

        elif choice == "5":
            view_donation_history(donor)

        elif choice == "6":
            print("\nLogging out...")
            return

        else:
            print("\nInvalid choice. Please select 1-6.")

        input("\nPress Enter to continue...")
