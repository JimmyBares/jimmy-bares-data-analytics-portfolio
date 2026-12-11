"""Dictionary updates and descriptive summaries from a practice exercise."""

inventory = {
    "laptop": 800.0,
    "mouse": 15.5,
    "monitor": 220.0,
    "webcam": 45.0,
}

inventory["mouse"] = 17.0
inventory.pop("webcam")
inventory["keyboard"] = 35.0

total_value = sum(inventory.values())
highest_price = max(inventory.values())
missing_item = inventory.get("tablet", "not stocked")

print(f"Products: {len(inventory)}")
print(f"Total listed prices: ${total_value:.2f}")
print(f"Highest listed price: ${highest_price:.2f}")
print(f"Tablet lookup: {missing_item}")
