# Processes a dataset using only functional patterns

# The Data:

products = [
    {"name": "Laptop", "price": 999.99, "category": "electronics", "in_stock": True},
    {"name": "Python Book", "price": 39.99, "category": "books", "in_stock": True},
    {"name": "Headphones", "price": 149.99, "category": "electronics", "in_stock": False},
    {"name": "Desk Lamp", "price": 29.99, "category": "home", "in_stock": True},
    {"name": "AI Textbook", "price": 89.99, "category": "books", "in_stock": True},
    {"name": "Monitor", "price": 349.99, "category": "electronics", "in_stock": True},
    {"name": "Notebook", "price": 4.99, "category": "office", "in_stock": True},
    {"name": "Keyboard", "price": 79.99, "category": "electronics", "in_stock": False},
]

# Deploy list comprehensions MAP, FILTER, and/or LAMBDA:

# 1. Get all in-stock products with FILTER:
is_in_stock = list(filter(lambda item: item["in_stock"], products))

#print(is_in_stock)

# 2. Add a "discounted_price" field that’s 10% off the original (map - create new dicts, don’t mutate) - MAP:
def add_discount(products):
    return {**products, "discounted_price": round(products["price"] * 1.1, 2)}

update_with_discount = list(map(add_discount, products))
# print(update_with_discount)

# 3. Get only electronics under $200 (filter with two conditions):
# def under_200_tech(products):
under_200_tech = list(filter( lambda p: p["category"] == "electronics" and p["price"] < 200, products))

# print(under_200_tech)

# 4. Sort all products by price, lowest first (use sorted with a key lambda)
sorted_low = sorted(products, key=lambda p: p["price"])
# print(sorted_low)

# 5. Calculate the total value of all in-stock products (reduce or sum with comprehension)
from functools import reduce

total_value = reduce(lambda acc, p: acc + p["price"] if p["in_stock"] else acc, products, 0)
print(f"${total_value}")

# 6. Group products by category, return a dictionary like {"electronics": [...], "books": [...], ...}
group_by_category = { cat: [p for p in products if p["category"] == cat] for cat in {p['category'] for p in products}}