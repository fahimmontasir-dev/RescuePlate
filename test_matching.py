
from modules.matching import find_matching_donations


# Sample food request.
test_request = {
    "food_category": "Cooked Meals",
    "quantity": 50,
    "urgency": "High"
}


# Run the matching algorithm.
results = find_matching_donations(test_request)


# Display matching results.
print("\n========== MATCHING RESULTS ==========")

if not results:
    print("\nNo suitable donations found.")

else:
    for number, donation in enumerate(results, start=1):

        print(f"\nMatch #{number}")
        print("-" * 35)

        print(f"Food: {donation['food_name']}")
        print(f"Category: {donation['food_category']}")
        print(f"Quantity: {donation['quantity']} portions")
        print(f"Pickup: {donation['pickup_location']}")
        print(f"Deadline: {donation['collection_deadline']}")
        print(f"Priority Score: {donation['score']}")

print("\n======================================")