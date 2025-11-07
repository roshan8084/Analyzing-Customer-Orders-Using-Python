




# 1. Store customer order

# Create a list of customer names
customer_names=["Roshan", "Rupesh", "Karan", "Sytam", "Rahul", "Ravi", "Naha", "Sita", "Rubi","Renu"]


# Store each customer's order details (customer name, product, price, category) as tuples inside a list
customer_order_detail=[("Roshan", "Samartphone", 700, "Electronics"),
                       ("Rupesh", "Jacket", 120, "Clothing"),
                        ("Karan", "T-shirt", 25, "Clothing"),
                        ("Sytam", "Jeans", 45, "Clothing"),
                        ("Rahul", "Laptop", 1200, "Electronics"), 
                        ("Ravi", "Blender", 80, "Home Essentials"),
                        ("Naha", "Microwave", 150, "Home Essentials"),
                        ("Sita", "Headphones", 90, "Electronics"),
                        ("Rubi", "Shirt", 40, "Clothing"),
                        ("Renu", "Vacuum Cleaner", 180, "Home Essentials"),
                        ("Roshan", "Shirt", 1700, "Clothing")]

# Print the customer order details
print("----- Customer Order Details -----")
for order in customer_order_detail:
    print(order)


# Use a dictionary where keys are customer names and values are lists of ordered products

'''
customer_orders_dict={
    "Roshan": [("Smartphone", 700, "Electronics")],
    "Rupesh": [("Jacket", 120, "Clothing")],
    "Karan": [("T-shirt", 25, "Clothing")],
    "Sytam": [("Jeans", 45, "Clothing")],
    "Rahul": [("Laptop", 1200, "Electronics")],
    "Ravi": [("Blender", 80, "Home Essentials")],
    "Naha": [("Microwave", 150, "Home Essentials")],
    "Sita": [("Headphones", 90, "Electronics")],
    "Rubi": [("Shirt", 40, "Clothing")],
    "Renu": [("Vacuum Cleaner", 180, "Home Essentials")]
}
'''


customer_order_dic={}
for name, product, price, category in customer_order_detail:
          customer_order_dic.setdefault(name,[]).append((product,price,category))


# Print the customer orders products
print("\n----- Customer Orders Products Details -----")
for name, orders in customer_order_dic.items():
    print(f"{name}: {orders}")




# 2. Classify products by category


# Use a dictionary where to map each product to its respective category

product_category_dic={}
for name, product, price, category in customer_order_detail:
          product_category_dic[product]=category



# Create a set of unique product categories


unique_categories=set(product_category_dic.values())


# Display all available product categories

print("\nAvailable Product Categories: ",unique_categories)




# 3. Analyze customer orders

# Use a loop to calculate the total amount each customer spends

customer_total_spent_amount={}
for name, orders in customer_order_dic.items():
          total_amount=sum([price for product, price, category in orders])
          customer_total_spent_amount[name]=total_amount


# If the total purchase value is above $100, classify the customer as a high-value buyer
# If it is below $50, classify them as a low-value buyer
customer_classification={}
for name, total in customer_total_spent_amount.items():
          if total>100:
                    customer_classification[name]="High-Value"
          elif 50<=total<=100:
                    customer_classification[name]="Medium-Value"
          else:
                    customer_classification[name]="Low-Value"





# 3. Generate business insights

# Calculate the total revenue per product category and store it in a dictionary

category_revenue={}
for name, orders in customer_order_dic.items():
          for product, price, category in orders:
                    category_revenue[category]=category_revenue.get(category,0)+price


# Extract unique products from all orders using a set
unique_products=set(product for name, product, price, category in customer_order_detail)


#  Use a list comprehension to find all customers who purchased electronics

electronics_customers=[name for name, orders in customer_order_dic.items() if any(category=="Electronics" for product, price, category in orders)]


# Identify the top three highest-spending customers using sorting

top_customers=sorted(customer_total_spent_amount.items(), key=lambda x: x[1], reverse=True)[:3]


# 5. Organize and display results

# Print a summary of each customer’s total spending and their classification
print("\nCustomer Spending and Classificaton:")
for name, total in customer_total_spent_amount.items():
          classification=customer_classification[name]
          print(f"Customer: {name}, Total Spent: ${total}, Classification: {classification}")

print("\nRevenue by Category:")
for category, revenue in category_revenue.items():
          print(f"Category: {category}, Total Revenue: ${revenue}")


print("\nTop 3 Highest-Spending Customers:")
for name, total in top_customers:
          print(f"Customer: {name}, Total Spent: ${total}")

# Use set operations to find customers who purchased from multiple categories
multi_category_customers=set()
for name, orders in customer_order_dic.items():
          categories=set(category for product, price, category in orders)
          if len(categories)>1:
                    multi_category_customers.add(name)

# Identify common customers who bought both electronics and clothing

electronics_and_clothing_customers=set()
for name, orders in customer_order_dic.items():
          categories=set(category for product, price, category in orders)
          if "Electronics" in categories and "Clothing" in categories:
                    electronics_and_clothing_customers.add(name)

print("\nCustomers who purchased from multiple categories:", multi_category_customers)
print("\nCustomers who bought both Electronics and Clothing:", electronics_and_clothing_customers)

# ----- Business Insights Summary -----
print("\n----- Business Insights -----\n")


print(f"Total Revenue: ${sum(category_revenue.values())}")
print(f"Most Profitaable Caategory: {max(category_revenue, key=category_revenue.get)}")
print(f"Most Frequently Purchased Product: {max(unique_products, key=lambda p: sum(1 for name, orders in customer_order_dic.items() for prod, price, cat in orders if prod==p))}")
print(f"Most Active Customer: {max(customer_total_spent_amount, key=customer_total_spent_amount.get)}")
print(f"Number of Unique Products Sold: {len(unique_products)}")
print(f"Most Popular Category Among Top Customers: {max(set(category for name, orders in customer_order_dic.items() if name in dict(top_customers).keys() for product, price, category in orders), key=lambda c: sum(1 for name, orders in customer_order_dic.items() if name in dict(top_customers).keys() for prod, price, cat in orders if cat==c))}")
print(f"Customers Who Purchased Electronics: {electronics_customers}")
print(f"Most Frequent Buyer: {max(customer_total_spent_amount, key=customer_total_spent_amount.get)}")
print(f"Average Spending per Customer: ${sum(customer_total_spent_amount.values())/len(customer_total_spent_amount)}")
print(f"Total Number of Customers: {len(customer_total_spent_amount)}")
print(f"Total Number of Orders: {len(customer_order_detail)}")
print(f"Number of High-Value Customers: {sum(1 for c in customer_classification.values() if c=='High-Value')}")
print(f"Number of Low-Value Customers: {sum(1 for c in customer_classification.values() if c=='Low-Value')}")
print(f"Number of Medium-Value Customers: {sum(1 for c in customer_classification.values() if c=='Medium-Value')}")
print(f"Customers Who Purchased from Multiple Categories: {multi_category_customers}")
print(f"Customers Who Bought Both Electronics and Clothing: {electronics_and_clothing_customers}")
print(f"Total Unique Product Categories: {len(unique_categories)}")
print(f"Highest Single Order Value: ${max(price for name, orders in customer_order_dic.items() for product, price, category in orders)}")
print(f"Lowest Single Order Value: ${min(price for name, orders in customer_order_dic.items() for product, price, category in orders)}")
print(f"Average Order Value: ${sum(price for name, orders in customer_order_dic.items() for product, price, category in orders)/len(customer_order_detail)}")
print(f"Total Number of Unique Customers: {len(customer_total_spent_amount)}")
print(f"Total Number of Unique Orders: {len(customer_order_detail)}")
print(f"Total Number of Unique Products: {len(unique_products)}")
print(f"Total Number of Unique Categories: {len(unique_categories)}")


print("\n----- End of Business Insights -----")

