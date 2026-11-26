
import json

from pathlib import Path
from datetime import datetime


# Locate the donations data file.
BASE_DIR = Path(__file__).resolve().parent.parent
DONATIONS_FILE = BASE_DIR / "data" / "donations.json"


# Load available donations.
def load_donations():

    with open(DONATIONS_FILE, "r") as file:
        return json.load(file)


# Find and rank suitable donations for a food request.
def find_matching_donations(food_request):

    donations = load_donations()

    matching_donations = []

    current_time = datetime.now()

    for donation in donations:

        # Only consider available donations.
        if donation["status"] != "available":
            continue

        # Check whether the food category matches.
        if donation["food_category"] != food_request["food_category"]:
            continue

        # Check whether enough portions are available.
        if donation["quantity"] < food_request["quantity"]:
            continue

        # Check whether the collection deadline has passed.
        try:
            deadline = datetime.strptime(
                donation["collection_deadline"],
                "%Y-%m-%d %H:%M"
            )
        except ValueError:
            continue

        if deadline <= current_time:
            continue

        # Calculate priority score.
        score = 0

        # Higher recipient urgency receives more priority.
        urgency_scores = {
            "Low": 1,
            "Medium": 2,
            "High": 3
        }

        score += urgency_scores.get(food_request["urgency"], 1) * 10

        # Donations with earlier collection deadlines receive higher priority.
        remaining_hours = (
            deadline - current_time
        ).total_seconds() / 3600

        if remaining_hours <= 24:
            score += 30
        elif remaining_hours <= 48:
            score += 20
        else:
            score += 10

        # Store the donation and its matching score.
        matching_donations.append({
            "donation_id": donation["donation_id"],
            "food_name": donation["food_name"],
            "food_category": donation["food_category"],
            "quantity": donation["quantity"],
            "collection_deadline": donation["collection_deadline"],
            "pickup_location": donation["pickup_location"],
            "donor_email": donation["donor_email"],
            "score": score
        })

    # Highest-scoring donations appear first.
    matching_donations.sort(
        key=lambda donation: donation["score"],
        reverse=True
    )

    return matching_donations
