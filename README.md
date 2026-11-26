# 🍽️ RescuePlate
### Food Donation & Redistribution System

**RescuePlate** is a Python-based console application designed to reduce food waste and help address food insecurity by connecting food donors with organizations and individuals who need food.

This project supports **United Nations Sustainable Development Goal 2: Zero Hunger**.

## 🎯 Problem Statement

Restaurants and food businesses often have surplus food that goes to waste, while vulnerable communities struggle to access sufficient food. RescuePlate provides a simple system to manage food donations, submit food requests, match available donations with recipient needs, and monitor distributions.

## ✨ Features

### Donor
- Donor registration and login
- Email verification
- Add, view, update, and delete food donations
- View donation history

### Recipient
- Recipient registration and login
- Submit food requests
- View, update, and cancel requests
- Browse available food donations
- Check food availability

### Admin
- View all donations and food requests
- View matching recommendations
- Approve or reject food requests
- Manage food distributions
- Confirm successful food collection

### Matching and Distribution
- Match food donations with recipient requests
- Consider food category, quantity, urgency, and collection deadline
- Update available donation quantities after approval
- Track distribution status

## 🛠️ Technologies Used

- Python 3
- JSON for data storage
- SMTP for email verification
- `python-dotenv` for environment configuration

## 📁 Project Structure

```text
RescuePlate/
├── main.py
├── modules/
│   ├── authentication.py
│   ├── donation.py
│   ├── recipient.py
│   ├── matching.py
│   ├── distribution.py
│   ├── analytics.py
│   ├── donor_dashboard.py
│   ├── recipient_dashboard.py
│   └── admin_dashboard.py
├── utils/
│   ├── storage.py
│   ├── validation.py
│   ├── email_service.py
│   └── otp_service.py
├── data/
│   ├── users.json
│   ├── donations.json
│   ├── food_requests.json
│   └── distributions.json
├── docs/
│   └── UML_DESIGN.md
├── reports/
├── requirements.txt
├── .env.example
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/RescuePlate.git
cd RescuePlate
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure email settings

Create a `.env` file in the project root using `.env.example` as a template.

Add your Gmail address and Gmail App Password:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

Never upload your actual `.env` file or email credentials to GitHub.

### 6. Run the application

```bash
python3 main.py
```

## 🧠 Computational Thinking

RescuePlate demonstrates computational thinking through:

- **Decomposition:** Dividing the system into donor, recipient, admin, matching, and distribution modules.
- **Pattern Recognition:** Identifying common food categories, quantities, deadlines, and recipient needs.
- **Abstraction:** Representing users, donations, requests, and distributions using structured data.
- **Algorithm Design:** Applying matching rules to recommend suitable food donations for recipient requests.

## ⚠️ Limitations

- The application uses JSON files instead of a database.
- It runs through a command-line interface rather than a graphical interface.
- Email verification requires the user to configure their own email credentials.
- The matching system uses predefined rules rather than artificial intelligence.
- The project is an academic prototype and is not intended for production deployment.

## 🌍 Sustainable Development Goal

RescuePlate contributes to **SDG 2: Zero Hunger** by helping improve food accessibility and supporting the redistribution of surplus food to people and organizations in need.

It also encourages responsible food management and helps reduce unnecessary food waste.

## 👨‍💻 Project Information

Developed as an academic project for the course:

**Sustainable Solutions Through Computational Thinking**

**Project:** RescuePlate  
**Language:** Python  
**SDG:** Goal 2 - Zero Hunger