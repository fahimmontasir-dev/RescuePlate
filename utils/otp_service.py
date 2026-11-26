
import secrets
import time

from utils.email_service import send_email


# Generate a secure six-digit OTP.
def generate_otp():

    return str(secrets.randbelow(900000) + 100000)


# Send the OTP to the user's email.
def send_verification_email(receiver, otp):

    subject = "RescuePlate - Email Verification"

    plain_text = f"""
Welcome to RescuePlate!

Your email verification code is: {otp}

This code expires in 5 minutes.

If you did not request this code, please ignore this email.
"""

    html_body = f"""
    <!DOCTYPE html>
    <html>
    <body style="
        margin: 0;
        padding: 35px 15px;
        background-color: #f1f5f9;
        font-family: Arial, sans-serif;
    ">

        <div style="
            max-width: 500px;
            margin: auto;
            background-color: white;
            border-radius: 14px;
            overflow: hidden;
        ">

            <div style="
                background-color: #166534;
                padding: 25px;
                text-align: center;
                color: white;
            ">
                <h1>RescuePlate</h1>
                <p>Food Donation & Redistribution</p>
            </div>

            <div style="padding: 30px; text-align: center;">

                <h2 style="color: #166534;">
                    Verify Your Email
                </h2>

                <p style="color: #475569; line-height: 1.6;">
                    Thank you for joining RescuePlate!
                    Enter the verification code below
                    to complete your registration.
                </p>

                <div style="
                    background-color: #f0fdf4;
                    padding: 20px;
                    margin: 25px 0;
                    border-radius: 10px;
                ">

                    <h1 style="
                        color: #166534;
                        font-size: 36px;
                        letter-spacing: 8px;
                        margin: 0;
                    ">
                        {otp}
                    </h1>

                </div>

                <p style="color: #64748b;">
                    This code expires in <strong>5 minutes</strong>.
                </p>

                <p style="color: #64748b; font-size: 13px;">
                    If you did not request this code,
                    you can safely ignore this email.
                </p>

            </div>

            <div style="
                background-color: #f8fafc;
                padding: 18px;
                text-align: center;
                color: #94a3b8;
                font-size: 12px;
            ">
                RescuePlate | Fighting food waste,
                supporting communities.
            </div>

        </div>

    </body>
    </html>
    """

    return send_email(
        receiver,
        subject,
        plain_text,
        html_body
    )


# Check whether the entered OTP is correct and not expired.
def verify_otp(entered_otp, correct_otp, expiry_time):

    if time.time() > expiry_time:
        print("\nVerification code has expired.")
        return False

    if entered_otp != correct_otp:
        print("\nIncorrect verification code.")
        return False

    return True
