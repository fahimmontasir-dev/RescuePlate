
import json
import uuid

from pathlib import Path
from datetime import datetime


# Locate the donations data file.
BASE_DIR = Path(__file__).resolve().parent.parent
DONATIONS_FILE = BASE_DIR / "data" / "donations.json"


# Available food categories.
FOOD_CATEGORIES = [
    "Cooked Meals",
    "Bakery",
    "Fruits",
    "Vegetables",
    "Dairy",
    "Packaged Food",
    "Other"
]


# Load existing donations.
def load_donations():

    with open(DONATIONS_FILE, "r") as file:
        return json.load(file)


# Save donations to JSON.
def save_donations(donations):

    with open(DONATIONS_FILE, "w") as file:
        json.dump(donations, file, indent=4)


# Register a new food donation.
def add_donation(donor):

    print("\n========== NEW FOOD DONATION ==========")

    food_name = input("Food Name: ").strip()

    if not food_name:
        print("\nFood name cannot be empty.")
        return

    # Display available food categories.
    print("\nAvailable Food Categories:")

    for number, category in enumerate(FOOD_CATEGORIES, start=1):
        print(f"{number}. {category}")

    choice = input("\nSelect food category (1-7): ").strip()

    if not choice.isdigit() or not 1 <= int(choice) <= 7:
        print("\nInvalid category selection.")
        return

    food_category = FOOD_CATEGORIES[int(choice) - 1]

    description = input("\nFood Description: ").strip()

    quantity = input("Number of Portions: ").strip()

    if not quantity.isdigit() or int(quantity) <= 0:
        print("\nPlease enter a valid quantity.")
        return

    preparation_date = input("Preparation Date (YYYY-MM-DD): ").strip()

    collection_deadline = input("Collection Deadline (YYYY-MM-DD HH:MM): ").strip()

    storage_requirements = input("Storage Requirements: ").strip()

    pickup_location = input("Pickup Location: ").strip()

    
    # Validate date formats and date logic.
    try:
        preparation_date = datetime.strptime(
            preparation_date, "%Y-%m-%d"
        )

        collection_deadline = datetime.strptime(
            collection_deadline, "%Y-%m-%d %H:%M"
        )

    except ValueError:
        print("\nInvalid date format.")
        print("Preparation Date: YYYY-MM-DD")
        print("Collection Deadline: YYYY-MM-DD HH:MM")
        return


    # Get the current date and time.
    current_datetime = datetime.now()

    # Check whether preparation date is in the future.
    if preparation_date.date() > current_datetime.date():
        print("\nPreparation date cannot be in the future.")
        return

    # Check whether collection deadline has passed.
    if collection_deadline <= current_datetime:
        print("\nCollection deadline must be in the future.")
        return

    # Check whether collection deadline is after preparation.
    if collection_deadline.date() < preparation_date.date():
        print("\nCollection deadline cannot be before preparation date.")
        return


    # Create the donation record.
    new_donation = {
        "donation_id": str(uuid.uuid4()),
        "donor_email": donor["email"],
        "food_name": food_name,
        "food_category": food_category,
        "description": description,
        "quantity": int(quantity),
        "preparation_date": preparation_date.strftime("%Y-%m-%d"),
        "collection_deadline": collection_deadline.strftime("%Y-%m-%d %H:%M"),
        "storage_requirements": storage_requirements,
        "pickup_location": pickup_location,
        "registration_date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "status": "available"
    }

    # Save the donation.
    donations = load_donations()
    donations.append(new_donation)
    save_donations(donations)

    print("\n" + "=" * 40)
    print("FOOD DONATION REGISTERED SUCCESSFULLY!")
    print("=" * 40)
    print(f"Food: {food_name}")
    print(f"Category: {food_category}")
    print(f"Quantity: {quantity} portions")
    print("Status: Available")


# View donations belonging to the logged-in donor.
def view_my_donations(donor):

    print("\n========== MY FOOD DONATIONS ==========")

    # Load all donations.
    donations = load_donations()

    # Filter donations by donor email.
    my_donations = [
        donation for donation in donations
        if donation["donor_email"] == donor["email"]
    ]

    # Check whether the donor has any donations.
    if not my_donations:
        print("\nYou haven't registered any food donations yet.")
        return

    # Display each donation.
    for number, donation in enumerate(my_donations, start=1):

        print("\n" + "-" * 40)
        print(f"DONATION #{number}")
        print("-" * 40)

        print(f"Food Name: {donation['food_name']}")
        print(f"Category: {donation['food_category']}")
        print(f"Description: {donation['description']}")
        print(f"Quantity: {donation['quantity']} portions")
        print(f"Preparation Date: {donation['preparation_date']}")
        print(f"Collection Deadline: {donation['collection_deadline']}")
        print(f"Storage: {donation['storage_requirements']}")
        print(f"Pickup Location: {donation['pickup_location']}")
        print(f"Status: {donation['status']}")

    print("\n" + "=" * 40)
    print(f"Total Donations: {len(my_donations)}")
    print("=" * 40)



# Update an existing food donation.
def update_donation(donor):

    print("\n========== UPDATE FOOD DONATION ==========")

    donations = load_donations()

    # Find donations belonging to this donor.
    my_donations = [
        donation for donation in donations
        if donation["donor_email"] == donor["email"]
    ]

    if not my_donations:
        print("\nYou have no donations to update.")
        return

    # Display the donor's donations.
    for number, donation in enumerate(my_donations, start=1):
        print(
            f"{number}. {donation['food_name']} "
            f"({donation['quantity']} portions)"
        )

    choice = input("\nSelect donation to update: ").strip()

    if not choice.isdigit() or not 1 <= int(choice) <= len(my_donations):
        print("\nInvalid donation selection.")
        return

    selected_donation = my_donations[int(choice) - 1]

    # Display editable fields.
    print("\nWhich information would you like to update?")
    print("1. Food Name")
    print("2. Food Category")
    print("3. Description")
    print("4. Quantity")
    print("5. Preparation Date")
    print("6. Collection Deadline")
    print("7. Storage Requirements")
    print("8. Pickup Location")
    print("9. Cancel")

    field_choice = input("\nEnter your choice (1-9): ").strip()

    fields = {
        "1": "food_name",
        "2": "food_category",
        "3": "description",
        "4": "quantity",
        "5": "preparation_date",
        "6": "collection_deadline",
        "7": "storage_requirements",
        "8": "pickup_location"
    }

    if field_choice == "9":
        print("\nUpdate cancelled.")
        return

    if field_choice not in fields:
        print("\nInvalid selection.")
        return

    field = fields[field_choice]

    # Update food category using fixed options.
    if field == "food_category":

        print("\nAvailable Food Categories:")

        for number, category in enumerate(FOOD_CATEGORIES, start=1):
            print(f"{number}. {category}")

        new_value = input("\nSelect category (1-7): ").strip()

        if not new_value.isdigit() or not 1 <= int(new_value) <= 7:
            print("\nInvalid category selection.")
            return

        updated_value = FOOD_CATEGORIES[int(new_value) - 1]

    else:
        updated_value = input("\nEnter new value: ").strip()

        if not updated_value:
            print("\nValue cannot be empty.")
            return

        # Validate quantity.
        if field == "quantity":
            if not updated_value.isdigit() or int(updated_value) <= 0:
                print("\nPlease enter a valid quantity.")
                return

            updated_value = int(updated_value)

        # Validate dates.
        elif field == "preparation_date":
            try:
                updated_value = datetime.strptime(
                    updated_value, "%Y-%m-%d"
                )
            except ValueError:
                print("\nInvalid date format. Use YYYY-MM-DD.")
                return

            if updated_value.date() > datetime.now().date():
                print("\nPreparation date cannot be in the future.")
                return

            updated_value = updated_value.strftime("%Y-%m-%d")

        elif field == "collection_deadline":
            try:
                updated_value = datetime.strptime(
                    updated_value, "%Y-%m-%d %H:%M"
                )
            except ValueError:
                print("\nInvalid date format. Use YYYY-MM-DD HH:MM.")
                return

            if updated_value <= datetime.now():
                print("\nCollection deadline must be in the future.")
                return

            updated_value = updated_value.strftime("%Y-%m-%d %H:%M")

    # Apply the update.
    selected_donation[field] = updated_value

    # Save updated donation records.
    save_donations(donations)

    print("\nDonation updated successfully!")
    print(f"Updated {field.replace('_', ' ').title()}.")



# Delete an existing food donation.
def remove_donation(donor):

    print("\n========== REMOVE FOOD DONATION ==========")

    donations = load_donations()

    # Find donations belonging to this donor.
    my_donations = [
        donation for donation in donations
        if donation["donor_email"] == donor["email"]
    ]

    if not my_donations:
        print("\nYou have no donations to remove.")
        return

    # Display available donations.
    for number, donation in enumerate(my_donations, start=1):

        print(
            f"{number}. {donation['food_name']} "
            f"({donation['quantity']} portions)"
        )

    choice = input("\nSelect donation to remove: ").strip()

    if not choice.isdigit() or not 1 <= int(choice) <= len(my_donations):
        print("\nInvalid donation selection.")
        return

    selected_donation = my_donations[int(choice) - 1]

    # Ask for confirmation before deletion.
    print(f"\nSelected: {selected_donation['food_name']}")

    confirmation = input(
        "Are you sure you want to delete this donation? (yes/no): "
    ).strip().lower()

    if confirmation != "yes":
        print("\nDeletion cancelled.")
        return

    # Remove the selected donation.
    donations.remove(selected_donation)

    # Save the updated records.
    save_donations(donations)

    print("\nDonation deleted successfully!")




# View donation history belonging to the logged-in donor.
def view_donation_history(donor):

    print("\n========== DONATION HISTORY ==========")

    # Load all donation records.
    donations = load_donations()

    # Find this donor's donation records.
    my_donations = [
        donation for donation in donations
        if donation["donor_email"] == donor["email"]
    ]

    if not my_donations:
        print("\nNo donation history found.")
        return

    # Sort donations by registration date, newest first.
    my_donations.sort(
        key=lambda donation: donation["registration_date"],
        reverse=True
    )

    # Display donation history.
    for number, donation in enumerate(my_donations, start=1):

        print("\n" + "-" * 40)
        print(f"DONATION RECORD #{number}")
        print("-" * 40)

        print(f"Food Name: {donation['food_name']}")
        print(f"Category: {donation['food_category']}")
        print(f"Quantity: {donation['quantity']} portions")
        print(f"Registered On: {donation['registration_date']}")
        print(f"Collection Deadline: {donation['collection_deadline']}")
        print(f"Status: {donation['status']}")

    print("\n" + "=" * 40)
    print(f"Total Records: {len(my_donations)}")
    print("=" * 40)
