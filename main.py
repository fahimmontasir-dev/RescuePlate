from modules.authentication import (
    donor_login,
    recipient_login,
    admin_login
)

def display_welcome():
    print("\n" + "=" * 45)
    print("               RESCUEPLATE")
    print("     Food Donation & Redistribution System")
    print("=" * 45)

    print("\n       Welcome! Choose your account type\n")

    print("       1. Donor Login")
    print("          Restaurants and food donors\n")

    print("       2. Recipient Login")
    print("          Food banks and organisations\n")

    print("       3. Admin Login")
    print("          Manage the entire platform\n")

    print("       4. Exit")

    print("\n" + "=" * 45)


def main():
    while True:
        display_welcome()

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":
            donor_login()

        elif choice == "2":
            recipient_login()

        elif choice == "3":
            admin_login()

        elif choice == "4":
            print("\nThank you for using RescuePlate. Goodbye!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2, 3 or 4.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()




