from flask import Flask, render_template
import psycopg2
import pandas as pd

app = Flask(__name__)


# -----------------------
# DATABASE CONNECTION
# -----------------------

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="retail_analytics",
        user="postgres",
        password="123456"
    )


# -----------------------
# GLOBAL KPI METRICS
# -----------------------

def get_kpis():
    conn = get_connection()

    query = """
    SELECT
        SUM(total_amount) AS total_revenue,
        COUNT(*) AS total_orders,
        COUNT(DISTINCT customer_id) AS customers,
        SUM(total_amount) / COUNT(*) AS avg_order
    FROM transactions
    """

    df = pd.read_sql(query, conn)
    conn.close()

    return {
        "total_revenue": round(df["total_revenue"][0],2),
        "total_orders": int(df["total_orders"][0]),
        "customers": int(df["customers"][0]),
        "avg_order": round(df["avg_order"][0],2)
    }


# -----------------------
# MONTHLY REVENUE
# -----------------------

def monthly_revenue_data():
    conn = get_connection()

    query = """
    SELECT DATE_TRUNC('month', invoice_date) AS month,
           SUM(total_amount) AS revenue
    FROM transactions
    GROUP BY month
    ORDER BY month
    """

    df = pd.read_sql(query, conn)
    conn.close()

    labels = df["month"].astype(str).tolist()
    values = df["revenue"].tolist()

    return labels, values


# -----------------------
# TOP PRODUCTS
# -----------------------

def top_products_data():
    conn = get_connection()

    query = """
    SELECT product_id,
           SUM(total_amount) as revenue
    FROM transactions
    GROUP BY product_id
    ORDER BY revenue DESC
    LIMIT 10
    """

    df = pd.read_sql(query, conn)
    conn.close()

    labels = df["product_id"].tolist()
    values = df["revenue"].tolist()

    return labels, values


# -----------------------
# CUSTOMER LIFETIME VALUE
# -----------------------

def clv_data():
    conn = get_connection()

    query = """
    SELECT customer_id,
           SUM(total_amount) as clv
    FROM transactions
    GROUP BY customer_id
    ORDER BY clv DESC
    LIMIT 10
    """

    df = pd.read_sql(query, conn)
    conn.close()

    labels = df["customer_id"].astype(str).tolist()
    values = df["clv"].tolist()

    return labels, values


# -----------------------
# PRODUCT SALES DISTRIBUTION
# -----------------------

def product_distribution_data():
    conn = get_connection()

    query = """
    SELECT product_id,
           SUM(total_amount) AS revenue
    FROM transactions
    GROUP BY product_id
    ORDER BY revenue DESC
    LIMIT 6
    """

    df = pd.read_sql(query, conn)
    conn.close()

    labels = df["product_id"].tolist()
    values = df["revenue"].tolist()

    return labels, values


# -----------------------
# REVENUE BY CUSTOMER
# -----------------------

def revenue_by_customer_data():
    conn = get_connection()

    query = """
    SELECT customer_id,
           SUM(total_amount) AS revenue
    FROM transactions
    GROUP BY customer_id
    ORDER BY revenue DESC
    LIMIT 10
    """

    df = pd.read_sql(query, conn)
    conn.close()

    labels = df["customer_id"].astype(str).tolist()
    values = df["revenue"].tolist()

    return labels, values


# -----------------------
# MONTHLY ORDER COUNT
# -----------------------

def monthly_orders_data():
    conn = get_connection()

    query = """
    SELECT DATE_TRUNC('month', invoice_date) AS month,
           COUNT(*) AS orders
    FROM transactions
    GROUP BY month
    ORDER BY month
    """

    df = pd.read_sql(query, conn)
    conn.close()

    labels = df["month"].astype(str).tolist()
    values = df["orders"].tolist()

    return labels, values


# -----------------------
# ROUTES
# -----------------------

@app.route("/")
def welcome():
    return render_template("welcome.html")


@app.route("/dashboards")
def dashboards():
    return render_template("choose_dashboards.html")


@app.route("/monthly_revenue")
def monthly_revenue():
    labels, values = monthly_revenue_data()
    kpis = get_kpis()

    return render_template(
        "monthly_revenue.html",
        labels=labels,
        values=values,
        **kpis
    )


@app.route("/top_products")
def top_products():
    labels, values = top_products_data()
    kpis = get_kpis()

    return render_template(
        "top_products.html",
        labels=labels,
        values=values,
        **kpis
    )


@app.route("/clv")
def clv():
    labels, values = clv_data()
    kpis = get_kpis()

    return render_template(
        "clv.html",
        labels=labels,
        values=values,
        **kpis
    )


@app.route("/product_distribution")
def product_distribution():
    labels, values = product_distribution_data()
    kpis = get_kpis()

    return render_template(
        "product_distribution.html",
        labels=labels,
        values=values,
        **kpis
    )


@app.route("/revenue_by_customers")
def revenue_by_customers():
    labels, values = revenue_by_customer_data()
    kpis = get_kpis()

    return render_template(
        "revenue_by_customers.html",
        labels=labels,
        values=values,
        **kpis
    )


@app.route("/monthly_orders")
def monthly_orders():
    labels, values = monthly_orders_data()
    kpis = get_kpis()

    return render_template(
        "monthly_orders.html",
        labels=labels,
        values=values,
        **kpis
    )


# -----------------------
# RUN APP
# -----------------------

if __name__ == "__main__":
    app.run(debug=True)