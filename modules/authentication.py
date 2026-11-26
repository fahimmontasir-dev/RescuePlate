
import json
import os
import hashlib
import secrets
import smtplib
import time

from pathlib import Path
from email.message import EmailMessage
from utils.validation import validate_malaysian_phone
from utils.otp_service import (
    generate_otp,
    send_verification_email,
    verify_otp
)
from modules.donor_dashboard import display_donor_dashboard
from modules.recipient_dashboard import display_recipient_dashboard
from modules.admin_dashboard import display_admin_dashboard


# Locate the users data file.
BASE_DIR = Path(__file__).resolve().parent.parent
USERS_FILE = BASE_DIR / "data" / "users.json"


# Load registered users from JSON
def load_users():
    with open(USERS_FILE, "r") as file:
        users = json.load(file)

    return users


# Save registered users to JSON
def save_users(users):
    with open(USERS_FILE, "w") as file:
        json.dump(users, file, indent=4)


# Demo administrator credentials.
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


def admin_login():

    print("\n========== ADMIN LOGIN ==========")

    username = input("Admin Username: ").strip()
    password = input("Admin Password: ").strip()

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:

        print("\nAdmin login successful!")
        display_admin_dashboard()

    else:
        print("\nInvalid admin username or password.")



# Display the donor login page
def donor_login():

    while True:
        print("\n" + "=" * 40)
        print("              DONOR LOGIN")
        print("=" * 40)

        print("\n1. Login")
        print("2. Create a Donor Account")
        print("3. Back to Main Menu")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            login_donor()

        elif choice == "2":
            register_donor()

        elif choice == "3":
            return

        else:
            print("\nInvalid choice. Please try again.")

        input("\nPress Enter to continue...")



# Authenticate donor account.
def login_donor():

    print("\n========== DONOR LOGIN ==========")

    email = input("Email address: ").strip().lower()
    password = input("Password: ")

    # Load registered users.
    users = load_users()

    # Find the donor account.
    donor = None

    for user in users:
        if user["email"] == email and user["account_type"] == "donor":
            donor = user
            break

    # Reject unknown accounts.
    if donor is None:
        print("\nInvalid email or password.")
        return

    # Check email verification.
    if not donor["is_verified"]:
        print("\nPlease verify your email before logging in.")
        return

    # Hash the entered password using the original salt.
    entered_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        donor["password_salt"].encode("utf-8"),
        310000
    ).hex()

    # Compare the password hashes.
    if entered_hash != donor["password_hash"]:
        print("\nInvalid email or password.")
        return

    print("\nLogin successful!")
    display_donor_dashboard(donor)



# Hash a password securely before saving it.
def hash_password(password):
    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        310000
    ).hex()

    return salt, password_hash



# Register a new donor account.
def register_donor():

    print("\n========== DONOR REGISTRATION ==========")

    name = input("Donor / Restaurant Name: ").strip()
    email = input("Email Address: ").strip().lower()
    phone = input("Phone Number: ").strip()

    # Check required information.
    if not name or not email or not phone:
        print("\nAll fields are required.")
        return

    # Validate email format.
    if "@" not in email or "." not in email:
        print("\nPlease enter a valid email address.")
        return

    # Validate Malaysian phone number.
    if not validate_malaysian_phone(phone):
        print("\nPlease enter a valid Malaysian mobile number.")
        return

    # Check whether the email is already registered.
    users = load_users()

    for user in users:
        if user["email"] == email:
            print("\nThis email is already registered.")
            return

    # Collect and validate password.
    password = input("Create Password (minimum 6 characters): ")
    confirm_password = input("Confirm Password: ")

    if len(password) < 6:
        print("\nPassword must contain at least 6 characters.")
        return

    if password != confirm_password:
        print("\nPasswords do not match.")
        return

    # Generate and send email verification code.
    otp = generate_otp()

    email_sent = send_verification_email(email, otp)

    if not email_sent:
        print("\nRegistration cancelled. Verification email could not be sent.")
        return

    # Set OTP expiry time to 5 minutes.
    expiry_time = time.time() + 300

    print("\nA verification code has been sent to your email.")
    print("Please check your inbox.")

    # Allow up to 5 verification attempts.
    verified = False

    for attempt in range(5):

        entered_otp = input("\nEnter your 6-digit verification code: ").strip()

        if verify_otp(entered_otp, otp, expiry_time):
            verified = True
            break

        remaining = 4 - attempt

        if remaining > 0:
            print(f"Attempts remaining: {remaining}")

    if not verified:
        print("\nEmail verification failed. Please register again.")
        return

    # Hash the password after successful verification.
    salt, password_hash = hash_password(password)

    # Create the verified donor account.
    new_donor = {
        "name": name,
        "email": email,
        "phone": phone,
        "account_type": "donor",
        "password": password,
        "password_salt": salt,
        "password_hash": password_hash,
        "is_verified": True
    }

    # Save the verified account.
    users.append(new_donor)
    save_users(users)

    print("\n" + "=" * 40)
    print("DONOR REGISTRATION SUCCESSFUL!")
    print("=" * 40)
    print(f"Welcome to RescuePlate, {name}!")
    print("Your email has been verified.")
    print("Your donor account is now active.")



# Display the recipient login menu.
def recipient_login():

    while True:

        print("\n" + "=" * 40)
        print("           RECIPIENT LOGIN")
        print("=" * 40)

        print("\n1. Login")
        print("2. Create a Recipient Account")
        print("3. Back to Main Menu")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            login_recipient()

        elif choice == "2":
            register_recipient()

        elif choice == "3":
            return

        else:
            print("\nInvalid choice. Please try again.")

        input("\nPress Enter to continue...")


# Authenticate recipient account.
def register_recipient():

    print("\n========== RECIPIENT REGISTRATION ==========")

    name = input("Recipient / Organisation Name: ").strip()
    email = input("Email Address: ").strip().lower()
    phone = input("Phone Number: ").strip()

    if not name or not email or not phone:
        print("\nAll fields are required.")
        return

    if "@" not in email or "." not in email:
        print("\nPlease enter a valid email address.")
        return

    if not validate_malaysian_phone(phone):
        print("\nPlease enter a valid Malaysian phone number.")
        return

    # Select recipient type.
    recipient_types = [
        "Food Bank",
        "Community Centre",
        "Charity / NGO",
        "Individual / Family",
        "Other"
    ]

    print("\nRecipient Type:")
    for number, recipient_type in enumerate(recipient_types, start=1):
        print(f"{number}. {recipient_type}")

    choice = input("\nSelect recipient type (1-5): ").strip()

    if not choice.isdigit() or not 1 <= int(choice) <= 5:
        print("\nInvalid recipient type.")
        return

    recipient_type = recipient_types[int(choice) - 1]

    # Check whether the email is already registered.
    users = load_users()

    for user in users:
        if user["email"] == email:
            print("\nThis email is already registered.")
            return

    # Create password.
    password = input("\nCreate Password (minimum 6 characters): ")

    if len(password) < 6:
        print("\nPassword must contain at least 6 characters.")
        return

    confirm_password = input("Confirm Password: ")

    if password != confirm_password:
        print("\nPasswords do not match.")
        return

    # Send email verification code.
    otp = generate_otp()

    if not send_verification_email(email, otp):
        print("\nUnable to send verification email.")
        return

    expiry_time = time.time() + 300

    print("\nA verification code has been sent to your email.")
    print("The code expires in 5 minutes.")

    verified = False

    for attempt in range(5):
        entered_otp = input("\nEnter verification code: ").strip()

        if verify_otp(entered_otp, otp, expiry_time):
            verified = True
            break

        print(f"Attempts remaining: {4 - attempt}")

    if not verified:
        print("\nEmail verification failed.")
        return

    # Securely hash the password.
    salt, password_hash = hash_password(password)

    new_recipient = {
        "name": name,
        "email": email,
        "phone": phone,
        "account_type": "recipient",
        "recipient_type": recipient_type,
        "password": password,
        "password_salt": salt,
        "password_hash": password_hash,
        "is_verified": True
    }

    users.append(new_recipient)
    save_users(users)

    print("\n" + "=" * 40)
    print("RECIPIENT ACCOUNT CREATED SUCCESSFULLY!")
    print("=" * 40)
    print(f"Name: {name}")
    print(f"Email: {email}")
    print(f"Recipient Type: {recipient_type}")
    print("Email Status: Verified")



def login_recipient():

    print("\n========== RECIPIENT LOGIN ==========")

    email = input("Email Address: ").strip().lower()
    password = input("Password: ")

    users = load_users()
    recipient = None

    # Find the recipient account.
    for user in users:

        if (
            user["email"] == email
            and user["account_type"] == "recipient"
        ):
            recipient = user
            break

    if recipient is None:
        print("\nInvalid email or password.")
        return

    # Check email verification.
    if not recipient["is_verified"]:
        print("\nPlease verify your email before logging in.")
        return

    # Verify the password.
    entered_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        recipient["password_salt"].encode("utf-8"),
        310000
    ).hex()

    if entered_hash != recipient["password_hash"]:
        print("\nInvalid email or password.")
        return

    print("\nLogin successful!")

    display_recipient_dashboard(recipient)



