# Lab 11 - Customer Dictionary & Lookup
# Author: Ronith Pottigari
#
# Reflection 1: When would I use .get() vs. bracket notation?
# I would use .get() when a key might be missing, like an optional field such as
# a phone number or email, so the program keeps running with a default value.
# I would use bracket notation when the key must exist, like a customer ID, so
# that a missing key crashes loudly and I notice the bad data. My rule of thumb:
# optional data uses .get(), required data uses brackets.
#
# Reflection 2: What does the Exercise 8 summary pattern remind me of from Excel?
# It reminds me of a pivot table or a SUMIF formula that totals sales by region.
# The Python version is more useful for large datasets because it can handle
# millions of rows without slowing down or crashing, and the same script can be
# rerun on new data every week instead of rebuilding the pivot table by hand.

# ---------- Exercise 1: One customer ----------
print("--- Exercise 1 ---")
customer = {
    "name": "Alice",
    "email": "alice@example.com",
    "tier": "gold",
    "ytd_spend": 1250.00,
}
print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])
print(customer)

# ---------- Exercise 2: Update and add ----------
print("\n--- Exercise 2 ---")
customer["phone"] = "813-555-0123"
print("Added phone:", customer)
customer["tier"] = "platinum"
print("Updated tier:", customer)
del customer["email"]
print("Deleted email:", customer)

# ---------- Exercise 3: Safe lookup ----------
print("\n--- Exercise 3 ---")
print(customer.get("email", "no email on file"))
try:
    print(customer["email"])
except KeyError as e:
    print("KeyError caught: the key", e, "does not exist")

# ---------- Exercise 4: Iterate ----------
print("\n--- Exercise 4 ---")
for key, value in customer.items():
    print(f"{key}: {value}")

print("Without .items():")
for key in customer:
    print(key)
# Looping without .items() only gives the keys. To get the values that way you
# would have to look each one up with customer[key]. Using .items() gives both
# the key and the value at the same time.

# ---------- Exercise 5: Lookup table ----------
print("\n--- Exercise 5 ---")
tier_discounts = {"bronze": 0, "silver": .05, "gold": .10, "platinum": .15}
tier = customer["tier"]
rate = tier_discounts.get(tier, 0)
purchase = 200
final_price = purchase * (1 - rate)
print("Tier:", tier)
print(f"Discount rate: {rate:.0%}")
print(f"Final price: ${final_price:.2f}")

# ---------- Exercise 6: List of dicts ----------
print("\n--- Exercise 6 ---")
customers = [
    {"name": "Alice", "tier": "platinum", "ytd_spend": 1250.00},
    {"name": "Ben", "tier": "silver", "ytd_spend": 430.00},
    {"name": "Carla", "tier": "bronze", "ytd_spend": 90.00},
]
for c in customers:
    discount = 300 * tier_discounts.get(c["tier"], 0)
    print(f"{c['name']} | tier: {c['tier']} | discount on $300: ${discount:.2f}")

# ---------- Exercise 7: Nested catalog ----------
print("\n--- Exercise 7 ---")
catalog = {
    "Widget A": {"price": 9.99, "stock": 150},
    "Gadget C": {"price": 49.99, "stock": 8},
}
for product, info in catalog.items():
    if info["stock"] < 20:
        print(f"LOW STOCK: {product} only has {info['stock']} left")

# ---------- Exercise 8: Sales by region ----------
print("\n--- Exercise 8 ---")
transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200},
]
summary = {}
for t in transactions:
    region = t["region"]
    summary[region] = summary.get(region, 0) + t["amount"]

for region in sorted(summary):
    print(f"{region}: {summary[region]}")
