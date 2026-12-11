import streamlit as st
import pandas as pd
from sqlalchemy import text
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from database_connection import engine
with engine.begin() as connection:
    connection.execute(text("""
        CREATE TABLE IF NOT EXISTS new_orders (
            order_id SERIAL PRIMARY KEY,
            customer_id VARCHAR(100),
            shipping_address TEXT,
            product_id VARCHAR(100),
            price NUMERIC(10,2),
            quantity INTEGER,
            total_amount NUMERIC(10,2),
            payment_type VARCHAR(50),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """))

st.set_page_config(
    page_title="Smart Logistics Analytics",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 Smart Logistics & Delivery Analytics System")
st.markdown(
    "### Advanced Business Intelligence Dashboard"
)

st.caption(
    "Monitor sales, orders, customers, and delivery performance in real time."
)
st.sidebar.title("🚚 Smart Logistics")
st.sidebar.caption("Analytics & Management System")

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Add New Order"]
)
if page == "Add New Order":
    st.title("Add New Order")
    st.write("Enter the new order details below.")

    with st.form("new_order_form"):

        customer_id = st.text_input("Customer ID")
        shipping_address = st.text_input("Shipping Address")
        product_id = st.text_input("Product ID")
        payment_type = st.selectbox(
    "Payment Method",
    ["credit_card", "debit_card", "boleto", "voucher"]
)

        price = st.number_input(
            "Product Price",
            min_value=0.0,
            step=1.0
        )

        quantity = st.number_input(
            "Quantity",
            min_value=1,
            step=1
        )

        submitted = st.form_submit_button("Add Order")

        if submitted:
            if not customer_id.strip() or not product_id.strip():
                st.error("Please enter Customer ID and Product ID.")

            else:
                try:
                    with engine.begin() as connection:
                        connection.execute(
                            text("""
                                CREATE TABLE IF NOT EXISTS new_orders (
                                    order_id SERIAL PRIMARY KEY,
                                    customer_id VARCHAR(100),
                                    shipping_address TEXT,
                                    product_id VARCHAR(100),
                                    price NUMERIC(10,2),
                                    quantity INTEGER,
                                    total_amount NUMERIC(10,2),
                                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                                )
                            """)
                        )
                        connection.execute(text("""
                            ALTER TABLE new_orders
                            ADD COLUMN IF NOT EXISTS payment_type VARCHAR(50)
                        """))

                        connection.execute(text("""
                            ALTER TABLE new_orders
                            ADD COLUMN IF NOT EXISTS shipping_address TEXT
                        """))

                        connection.execute(
                            text("""
                                INSERT INTO new_orders
(customer_id, shipping_address, product_id, price, quantity, total_amount, payment_type)
VALUES
(:customer_id, :shipping_address, :product_id, :price, :quantity, :total_amount, :payment_type)
                            """),
                            {
                                "payment_type": payment_type,
                                "customer_id": customer_id,
                                "shipping_address": shipping_address,
                                "product_id": product_id,
                                "price": price,
                                "quantity": quantity,
                                "total_amount": price * quantity
                            }
                        )

                    st.success("New order saved successfully!")

                except Exception as error:
                    st.error(f"Error saving order: {error}")
                    st.divider()
    st.subheader("Recent Orders")

    with engine.connect() as connection:
        orders_data = pd.read_sql(
            text("""
                SELECT

                    order_id,
                    customer_id,
                    shipping_address,
                    product_id,
                    payment_type,
                    price,
                    quantity,
                    total_amount,
                    created_at
                FROM new_orders
                ORDER BY order_id DESC
            """),
            connection
        )

    st.dataframe(
        orders_data,
        use_container_width=True,
        hide_index=True
    )


    st.stop()

try:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    st.success("Database Connected Successfully!")
    with engine.connect() as connection:

        result = connection.execute(text("""
           WITH totals AS (
    SELECT
        (
            (SELECT COUNT(DISTINCT order_id)
             FROM integrated_sales_data)
            +
            (SELECT COUNT(*)
             FROM new_orders)
        ) AS total_orders,

        (
            (SELECT COALESCE(SUM(price), 0)
             FROM integrated_sales_data)
            +
            (SELECT COALESCE(SUM(total_amount), 0)
             FROM new_orders)
        ) AS total_sales
)

SELECT
    total_orders,
    ROUND(total_sales::numeric, 2) AS total_sales,

    ROUND(
        total_sales::numeric / NULLIF(total_orders, 0),
        2
    ) AS average_order_value,

    (
        SELECT ROUND(AVG(review_score)::numeric, 2)
        FROM integrated_sales_data
    ) AS average_rating

FROM totals
        """))

        data = result.fetchone()

    st.markdown("## Business Performance")
    st.caption("Key performance indicators across your business")
    st.write("")
    

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Orders", f"{data[0]:,}", border=True)
    col2.metric("Total Sales", f"{data[1]:,.2f}", border=True)
    col3.metric("Average Order Value", f"{data[2]:,.2f}", border=True)
    col4.metric("Average Customer Rating", f"{data[3]:.2f} / 5", border=True)

    st.divider()
    st.subheader("Monthly Sales Trend")
    st.caption("Track monthly revenue and monitor sales growth over time.")
    st.write("")

    with engine.connect() as connection:
        monthly_data = pd.read_sql(
            text("""
                SELECT
    month,
    SUM(sales) AS sales
FROM (
    SELECT
        DATE_TRUNC(
            'month',
            order_purchase_timestamp::timestamp
        ) AS month,
        SUM(price) AS sales
    FROM integrated_sales_data
    GROUP BY month

    UNION ALL

    SELECT
        DATE_TRUNC('month', created_at) AS month,
        SUM(total_amount) AS sales
    FROM new_orders
    GROUP BY month
) AS combined_sales
GROUP BY month
ORDER BY month
                   
            """),
            connection
        )

    st.line_chart(
        monthly_data,
        x="month",
        y="sales",
        use_container_width=True
    )
    st.divider()
    st.subheader("New Orders Monthly Trend")
    st.caption("Track sales from newly added orders over the last 12 months.")

    with engine.connect() as connection:
        new_monthly_data = pd.read_sql(
            text("""
                SELECT
                    DATE_TRUNC('month', created_at) AS month,
                    SUM(total_amount) AS sales
                FROM new_orders
                WHERE created_at >= CURRENT_DATE - INTERVAL '12 months'
                GROUP BY month
                ORDER BY month
            """),
            connection
        )

    if not new_monthly_data.empty:
        st.bar_chart(
            new_monthly_data,
            x="month",
            y="sales",
            use_container_width=True
        )
    else:
        st.info("No new orders available in the last 12 months.")
    st.divider()
    st.subheader("Sales by State")
    st.caption("Compare total sales performance across different customer states.")
    st.write("")

    with engine.connect() as connection:
        state_data = pd.read_sql(
            text("""
                SELECT
    UPPER(customer_state) AS state,
    SUM(price) AS sales
FROM integrated_sales_data
WHERE customer_state IS NOT NULL
GROUP BY UPPER(customer_state)
ORDER BY sales DESC
            """),
            connection
        )
    st.bar_chart(
        state_data,
        x="state",
        y="sales",
        use_container_width=True
    )
    st.divider()
    st.subheader("Top 10 Products by Sales")
    st.caption("Identify the top 10 products generating the highest revenue.")
    st.write("")

    with engine.connect() as connection:
        products_data = pd.read_sql(
            text("""
                SELECT
    product_id,
    SUM(sales) AS sales
FROM (
    SELECT
        product_id,
        SUM(price) AS sales
    FROM integrated_sales_data
    WHERE product_id IS NOT NULL
    GROUP BY product_id

    UNION ALL

    SELECT
        product_id,
        SUM(total_amount) AS sales
    FROM new_orders
    WHERE product_id IS NOT NULL
    GROUP BY product_id
) AS combined_products
GROUP BY product_id
ORDER BY sales DESC
LIMIT 10
            """),
            connection
        )

    st.bar_chart(
        products_data,
        x="product_id",
        y="sales",
        use_container_width=True
    )
    st.divider()
    st.subheader("Payment Methods Analysis")
    st.caption("Analyze payment distribution and total transactions by payment method.")
    st.write("")
    with engine.begin() as connection:
     connection.execute(text("""
        ALTER TABLE new_orders
        ADD COLUMN IF NOT EXISTS payment_type VARCHAR(50)
    """))

    with engine.connect() as connection:
        payment_data = pd.read_sql(
            text("""
                SELECT
    payment_type,
    SUM(transactions) AS transactions,
    SUM(total_payment) AS total_payment
FROM (
    SELECT
        payment_type,
        COUNT(*) AS transactions,
        SUM(payment_value) AS total_payment
    FROM payments
    GROUP BY payment_type

    UNION ALL

    SELECT
        payment_type,
        COUNT(*) AS transactions,
        SUM(total_amount) AS total_payment
    FROM new_orders
    GROUP BY payment_type
) AS combined_payments
GROUP BY payment_type
ORDER BY total_payment DESC
            """),
            connection
        )

    st.bar_chart(
        payment_data,
        x="payment_type",
        y="total_payment",
        use_container_width=True
    )
    st.divider()
    st.subheader("Delivery Performance")
    st.caption("Monitor the average time required to deliver customer orders.")
    st.write("")

    with engine.connect() as connection:
        delivery_data = pd.read_sql(
            text("""
                SELECT
                    ROUND(
                        AVG(
                            EXTRACT(
                                EPOCH FROM (
                                    order_delivered_customer_date::timestamp
                                    - order_purchase_timestamp::timestamp
                                )
                            ) / 86400
                        )::numeric,
                        2
                    ) AS average_delivery_days
                FROM integrated_sales_data
                WHERE order_delivered_customer_date IS NOT NULL
                  AND order_purchase_timestamp IS NOT NULL
            """),
            connection
        )

    st.metric(
        "Average Delivery Time",
        f"{delivery_data.iloc[0]['average_delivery_days']} Days"
    )
    st.divider()
    st.subheader("Orders by Status")
    st.caption("Track the number of orders across different order statuses.")
    st.write("")

    with engine.connect() as connection:
        status_data = pd.read_sql(
            text("""
                SELECT
    order_status,
    COUNT(DISTINCT order_id) AS total_orders
FROM integrated_sales_data
GROUP BY order_status

UNION ALL

SELECT
    'new' AS order_status,
    COUNT(*) AS total_orders
FROM new_orders
HAVING COUNT(*) > 0

ORDER BY total_orders DESC
            """),
            connection
        )

    st.bar_chart(
        status_data,
        x="order_status",
        y="total_orders",
        use_container_width=True
    )
    st.divider()
    st.subheader("Customer Reviews Analysis")
    st.caption("Understand customer satisfaction through review score distribution.")
    st.write("")

    with engine.connect() as connection:
        reviews_data = pd.read_sql(
            text("""
                SELECT
                    review_score,
                    COUNT(DISTINCT review_id) AS total_reviews
                FROM reviews
                GROUP BY review_score
                ORDER BY review_score
            """),
            connection
        )

    st.bar_chart(
        reviews_data,
        x="review_score",
        y="total_reviews",
        use_container_width=True
    )


except Exception as error:
    st.error(f"Database Connection Failed: {error}")