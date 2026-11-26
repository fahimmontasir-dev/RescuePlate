

from utils.email_service import send_email


receiver = input("Enter Bella's email address: ").strip()


html_body = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
</head>

<body style="
    margin: 0;
    padding: 40px 15px;
    background-color: #f1f5f9;
    font-family: Arial, sans-serif;
">

    <div style="
        max-width: 550px;
        margin: auto;
        background-color: white;
        border-radius: 16px;
        overflow: hidden;
        box-shadow: 0 5px 20px rgba(0,0,0,0.08);
    ">

        <!-- Header -->
        <div style="
            background-color: #166534;
            padding: 35px 20px;
            text-align: center;
            color: white;
        ">

            <h1 style="margin: 0; font-size: 27px;">
                Good Morning, Bella Richardson! ☀️
            </h1>

            <p style="
                margin-bottom: 0;
                color: #dcfce7;
                font-size: 14px;
            ">
                A little sunshine for your inbox.
            </p>

        </div>


        <!-- Main Message -->
        <div style="
            padding: 35px 30px;
            color: #334155;
        ">

            <h2 style="color: #166534;">
                Hope your day starts beautifully!
            </h2>

            <p style="line-height: 1.8;">
                Good morning, Bella!
                May your day be filled with happiness,
                beautiful moments, and plenty of reasons
                to smile.
            </p>

            <p style="line-height: 1.8;">
                Remember that every new morning is
                another opportunity to do something
                wonderful.
            </p>


            <!-- Highlight Box -->
            <div style="
                background-color: #f0fdf4;
                border-left: 4px solid #16a34a;
                padding: 18px;
                margin: 25px 0;
                border-radius: 5px;
            ">

                <p style="
                    margin: 0;
                    color: #166534;
                    font-size: 16px;
                    font-weight: bold;
                ">
                    Keep smiling. The world needs
                    a little more of your sunshine. 💚
                </p>

            </div>


            <p style="line-height: 1.8;">
                Have a wonderful day ahead!
            </p>

            <p style="margin-bottom: 0; line-height: 1.8;">
                Warm wishes,<br>
                <strong>Aaron 😘</strong>
            </p>

        </div>


        <!-- Footer -->
        <div style="
            background-color: #f8fafc;
            padding: 20px;
            text-align: center;
            color: #94a3b8;
            font-size: 12px;
        ">

            RescuePlate | Food Donation & Redistribution

            <br><br>

            Fighting food waste, supporting communities.

        </div>

    </div>

</body>
</html>
"""


plain_text = """
Good Morning, Bella Richardson!

Hope your day starts beautifully.

May your day be filled with happiness,
beautiful moments, and plenty of reasons to smile.

Have a wonderful day ahead!

Warm wishes,
Aaron 😘
"""


send_email(
    receiver,
    "☀️ Good Morning, Bella Richardson!",
    plain_text,
    html_body
)
