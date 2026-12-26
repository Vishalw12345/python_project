# List of customer names
customer_names = ["Hemant", "Sachin", "Kunal", "David", "Emma", "Hitesh"]

# Each order is a tuple: (customer, product, price, category)
orders = [
    ("Hemant", "Laptop", 899.00, "Electronics"),
    ("Hemant", "Jeans", 60.00, "Clothing"),
    ("Hemant", "Headphones", 79.99, "Electronics"),
    ("Sachin", "Coffee Maker", 69.99, "Home Essentials"),
    ("Sachin", "T-shirt", 25.00, "Clothing"),
    ("Kunal", "Smartphone", 699.00, "Electronics"),
    ("Kunal", "Running Shoes", 80.00, "Clothing"),
    ("David", "Desk Lamp", 45.00, "Home Essentials"),
    ("Emma", "Laptop", 899.00, "Electronics"),
    ("Emma", "Hoodie", 55.00, "Clothing"),
    ("Hitesh", "Vacuum Cleaner", 199.00, "Home Essentials"),
    ("Hitesh", "Smartphone", 699.00, "Electronics"),
    ("Hitesh", "Coffee Mug", 15.00, "Home Essentials"),
]

# Dictionary that connects each product to its category
product_categories = {
    "Laptop": "Electronics",
    "Headphones": "Electronics",
    "Smartphone": "Electronics",
    "Jeans": "Clothing",
    "T-shirt": "Clothing",
    "Running Shoes": "Clothing",
    "Hoodie": "Clothing",
    "Coffee Maker": "Home Essentials",
    "Desk Lamp": "Home Essentials",
    "Vacuum Cleaner": "Home Essentials",
    "Coffee Mug": "Home Essentials",
}

# A set keeps only one copy of each category.
categories = set(product_categories.values())

# Dictionaries for storing information about customers and products
products_by_customer = {}
spending_by_customer = {}
categories_by_customer = {}
revenue_by_category = {}
product_counts = {}
unique_products = set()

for customer in customer_names:
    products_by_customer[customer] = []
    spending_by_customer[customer] = 0
    categories_by_customer[customer] = set()

for category in categories:
    revenue_by_category[category] = 0

# Go through every order and update the dictionaries.
for customer, product, price, category in orders:
    products_by_customer.setdefault(customer, []).append(product)
    spending_by_customer[customer] = spending_by_customer.get(customer, 0) + price
    categories_by_customer[customer].add(category)
    revenue_by_category[category] = revenue_by_category.get(category, 0) + price
    product_counts[product] = product_counts.get(product, 0) + 1
    unique_products.add(product)

# Decide which spending group each customer belongs to.
customer_classification = {}

for customer in customer_names:
    total = spending_by_customer[customer]

    if total > 100:
        customer_classification[customer] = "High-value buyer"
    elif total >= 50:
        customer_classification[customer] = "Moderate buyer"
    else:
        customer_classification[customer] = "Low-value buyer"

# List comprehension: find customers who bought electronics.
electronics_customers = [
    customer
    for customer in customer_names
    if "Electronics" in categories_by_customer[customer]
]

# Find customers who bought from more than one category.
multiple_category_customers = set()

for customer in customer_names:
    if len(categories_by_customer[customer]) > 1:
        multiple_category_customers.add(customer)

# Find customers who bought clothing, then compare the two sets.
clothing_customers = set()

for customer in customer_names:
    if "Clothing" in categories_by_customer[customer]:
        clothing_customers.add(customer)

electronics_and_clothing_customers = set(electronics_customers) & clothing_customers

# Sort spending amounts from highest to lowest.
customer_spending_list = []

for customer in spending_by_customer:
    amount = spending_by_customer[customer]
    customer_spending_list.append((amount, customer))

customer_spending_list.sort(reverse=True)
top_three_customers = customer_spending_list[:3]

# Print the report.
print("CUSTOMER ORDER ANALYSIS")
print("=======================")

print("\nAvailable product categories:")
for category in sorted(categories):
    print("-", category)

print("\nCustomer spending and classification:")
for customer in customer_names:
    total = spending_by_customer[customer]
    classification = customer_classification[customer]
    print(customer, "- $" + format(total, ".2f"), "-", classification)

print("\nRevenue by product category:")
for category in sorted(revenue_by_category):
    revenue = revenue_by_category[category]
    print(category, "- $" + format(revenue, ".2f"))

print("\nUnique products purchased:")
for product in sorted(unique_products):
    print("-", product)

print("\nProduct purchase counts:")
for product in sorted(product_counts):
    count = product_counts[product]
    print(product, "-", count, "order(s)")

print("\nCustomers who purchased electronics:")
for customer in electronics_customers:
    print("-", customer)

print("\nTop three customers by spending:")
place = 1

for amount, customer in top_three_customers:
    print(place, customer, "- $" + format(amount, ".2f"))
    place = place + 1

print("\nCustomers who purchased from multiple categories:")
for customer in sorted(multiple_category_customers):
    print("-", customer)

print("\nCustomers who purchased both electronics and clothing:")
for customer in sorted(electronics_and_clothing_customers):
    print("-", customer)

# Find the category with the most revenue using a loop.
best_category = ""
highest_category_revenue = 0

for category in revenue_by_category:
    if revenue_by_category[category] > highest_category_revenue:
        best_category = category
        highest_category_revenue = revenue_by_category[category]

# Find the most frequently purchased product using a loop.
most_purchased_product = ""
highest_product_count = 0

for product in product_counts:
    if product_counts[product] > highest_product_count:
        most_purchased_product = product
        highest_product_count = product_counts[product]

print("\nBusiness insights:")
print(
    "- The category with the most revenue is",
    best_category,
    "with $" + format(highest_category_revenue, ".2f"),
)
print(
    "- The most purchased product is",
    most_purchased_product,
    "with",
    highest_product_count,
    "orders.",
)
print("- High-value customers:")

for customer in customer_names:
    if customer_classification[customer] == "High-value buyer":
        print("-", customer)
