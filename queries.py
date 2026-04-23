QUERIES = {
    "daily_sales": """
        SELECT date, SUM(amount) as total_sales
        FROM sales
        GROUP BY date
        ORDER BY date DESC
        LIMIT 1;
    """,

    "top_products": """
        SELECT product_name, SUM(quantity) as total_sold
        FROM sales
        GROUP BY product_name
        ORDER BY total_sold DESC
        LIMIT 5;
    """,

    "new_users": """
        SELECT COUNT(*) as count
        FROM users;
    """
}