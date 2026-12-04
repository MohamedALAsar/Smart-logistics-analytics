import pandas as pd
import os

DATA_PATH = "data/processed"

# Load cleaned datasets
orders = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_orders.csv")
)

customers = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_customers.csv")
)

print("Orders:", orders.shape)
print("Customers:", customers.shape)

# Merge orders with customers
merged_data = pd.merge(
    orders,
    customers,
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# Display results
print("\nIntegrated Dataset:")
print("Rows:", merged_data.shape[0])
print("Columns:", merged_data.shape[1])

print("\nMissing Values:")
print(merged_data.isnull().sum())

# Save integrated dataset
merged_data.to_csv(
    os.path.join(DATA_PATH, "integrated_orders_customers.csv"),
    index=False
)

print("\nOrders and Customers Integrated Successfully!")
# Load cleaned order items
order_items = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_order_items.csv")
)

# Merge with integrated orders and customers
final_data = pd.merge(
    merged_data,
    order_items,
    on="order_id",
    how="left",
    validate="one_to_many"
)

print("\nOrders + Customers + Order Items:")
print("Rows:", final_data.shape[0])
print("Columns:", final_data.shape[1])

# Save integrated dataset
final_data.to_csv(
    os.path.join(DATA_PATH, "integrated_orders_customers_items.csv"),
    index=False
)

print("\nOrder Items Integrated Successfully!")
# Load cleaned products
products = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_products.csv")
)

# Merge products with integrated data
final_data = pd.merge(
    final_data,
    products,
    on="product_id",
    how="left",
    validate="many_to_one"
)

print("\nAfter Integrating Products:")
print("Rows:", final_data.shape[0])
print("Columns:", final_data.shape[1])

# Save updated dataset
final_data.to_csv(
    os.path.join(DATA_PATH, "integrated_orders_customers_items_products.csv"),
    index=False
)

print("\nProducts Integrated Successfully!")
# Load cleaned sellers
sellers = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_sellers.csv")
)

# Merge sellers with integrated data
final_data = pd.merge(
    final_data,
    sellers,
    on="seller_id",
    how="left",
    validate="many_to_one"
)

print("\nAfter Integrating Sellers:")
print("Rows:", final_data.shape[0])
print("Columns:", final_data.shape[1])

# Save updated dataset
final_data.to_csv(
    os.path.join(DATA_PATH, "integrated_sales_data.csv"),
    index=False
)

print("\nSellers Integrated Successfully!")
# Load cleaned payments
payments = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_payments.csv")
)

# Aggregate payments by order
payments_agg = payments.groupby("order_id").agg(
    payment_value=("payment_value", "sum"),
    payment_installments=("payment_installments", "max"),
    payment_count=("payment_sequential", "count")
).reset_index()

# Merge aggregated payments
final_data = pd.merge(
    final_data,
    payments_agg,
    on="order_id",
    how="left",
    validate="many_to_one"
)

print("\nAfter Integrating Payments:")
print("Rows:", final_data.shape[0])
print("Columns:", final_data.shape[1])

final_data.to_csv(
    os.path.join(DATA_PATH, "integrated_sales_data.csv"),
    index=False
)

print("\nPayments Integrated Successfully!")
# Load cleaned reviews
reviews = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_reviews.csv")
)

# Aggregate reviews by order
reviews_agg = reviews.groupby("order_id").agg(
    review_score=("review_score", "mean"),
    review_count=("review_id", "count")
).reset_index()

# Merge reviews
final_data = pd.merge(
    final_data,
    reviews_agg,
    on="order_id",
    how="left",
    validate="many_to_one"
)

print("\nAfter Integrating Reviews:")
print("Rows:", final_data.shape[0])
print("Columns:", final_data.shape[1])

final_data.to_csv(
    os.path.join(DATA_PATH, "integrated_sales_data.csv"),
    index=False
)

print("\nReviews Integrated Successfully!")
# Load cleaned geolocation
geolocation = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_geolocation.csv")
)

# Aggregate coordinates by zip code
geo_agg = geolocation.groupby(
    "geolocation_zip_code_prefix"
).agg(
    latitude=("geolocation_lat", "mean"),
    longitude=("geolocation_lng", "mean")
).reset_index()

# Merge customer locations
final_data = pd.merge(
    final_data,
    geo_agg,
    left_on="customer_zip_code_prefix",
    right_on="geolocation_zip_code_prefix",
    how="left",
    validate="many_to_one"
)

# Save final integrated dataset
final_data.to_csv(
    os.path.join(DATA_PATH, "integrated_sales_data.csv"),
    index=False
)

print("\nFinal Dataset:")
print("Rows:", final_data.shape[0])
print("Columns:", final_data.shape[1])

print("\nGeolocation Integrated Successfully!")
print("\nDATA INTEGRATION COMPLETED SUCCESSFULLY!")