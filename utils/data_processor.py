def calculate_total_revenue(transactions):
    """
    Calculates total revenue from all transactions.
    Returns: float (total revenue)
    """
    total = 0.0
    for tx in transactions:
        try:
            amount = tx['Quantity'] * tx['UnitPrice']
            total += amount
        except (KeyError, TypeError):
            continue  # skip malformed transactions
    return round(total, 2)

def region_wise_sales(transactions):
    """
    Analyzes sales by region.
    Returns: dictionary with region statistics sorted by total_sales descending.
    """
    from collections import defaultdict

    region_stats = defaultdict(lambda: {'total_sales': 0.0, 'transaction_count': 0})

    total_revenue = 0.0

    # Step 1: Aggregate sales and counts
    for tx in transactions:
        try:
            amount = tx['Quantity'] * tx['UnitPrice']
            region = tx['Region']
            region_stats[region]['total_sales'] += amount
            region_stats[region]['transaction_count'] += 1
            total_revenue += amount
        except (KeyError, TypeError):
            continue

    # Step 2: Calculate percentages
    for region in region_stats:
        sales = region_stats[region]['total_sales']
        region_stats[region]['percentage'] = round((sales / total_revenue) * 100, 2)

    # Step 3: Sort by total_sales descending
    sorted_stats = dict(sorted(region_stats.items(), key=lambda x: x[1]['total_sales'], reverse=True))

    return sorted_stats

def top_selling_products(transactions, n=5):
    """
    Finds top n products by total quantity sold.
    Returns: list of tuples (ProductName, TotalQuantity, TotalRevenue)
    """
    from collections import defaultdict

    product_stats = defaultdict(lambda: {'quantity': 0, 'revenue': 0.0})

    # Step 1: Aggregate quantity and revenue by ProductName
    for tx in transactions:
        try:
            name = tx['ProductName']
            qty = tx['Quantity']
            price = tx['UnitPrice']
            product_stats[name]['quantity'] += qty
            product_stats[name]['revenue'] += qty * price
        except (KeyError, TypeError):
            continue

    # Step 2: Convert to list of tuples
    product_list = [
        (name, stats['quantity'], round(stats['revenue'], 2))
        for name, stats in product_stats.items()
    ]

    # Step 3: Sort by quantity descending
    product_list.sort(key=lambda x: x[1], reverse=True)

    # Step 4: Return top n
    return product_list[:n]

def customer_analysis(transactions):
    """
    Analyzes customer purchase patterns.
    Returns: dictionary of customer statistics sorted by total_spent descending.
    """
    from collections import defaultdict

    customer_stats = defaultdict(lambda: {
        'total_spent': 0.0,
        'purchase_count': 0,
        'products_bought': set()
    })

    # Step 1: Aggregate stats per customer
    for tx in transactions:
        try:
            cid = tx['CustomerID']
            amount = tx['Quantity'] * tx['UnitPrice']
            product = tx['ProductName']

            customer_stats[cid]['total_spent'] += amount
            customer_stats[cid]['purchase_count'] += 1
            customer_stats[cid]['products_bought'].add(product)
        except (KeyError, TypeError):
            continue

    # Step 2: Finalize stats and compute average order value
    finalized_stats = {}
    for cid, stats in customer_stats.items():
        total = stats['total_spent']
        count = stats['purchase_count']
        avg_order = round(total / count, 2) if count > 0 else 0.0
        finalized_stats[cid] = {
            'total_spent': round(total, 2),
            'purchase_count': count,
            'avg_order_value': avg_order,
            'products_bought': sorted(list(stats['products_bought']))
        }

    # Step 3: Sort by total_spent descending
    sorted_stats = dict(sorted(finalized_stats.items(), key=lambda x: x[1]['total_spent'], reverse=True))

    return sorted_stats
def daily_sales_trend(transactions):
    """
    Analyzes sales trends by date.
    Returns: dictionary sorted by date.
    """
    from collections import defaultdict

    date_stats = defaultdict(lambda: {
        'revenue': 0.0,
        'transaction_count': 0,
        'unique_customers': set()
    })

    # Step 1: Aggregate stats per date
    for tx in transactions:
        try:
            date = tx['Date']
            amount = tx['Quantity'] * tx['UnitPrice']
            customer = tx['CustomerID']

            date_stats[date]['revenue'] += amount
            date_stats[date]['transaction_count'] += 1
            date_stats[date]['unique_customers'].add(customer)
        except (KeyError, TypeError):
            continue

    # Step 2: Finalize stats
    finalized_stats = {}
    for date, stats in date_stats.items():
        finalized_stats[date] = {
            'revenue': round(stats['revenue'], 2),
            'transaction_count': stats['transaction_count'],
            'unique_customers': len(stats['unique_customers'])
        }

    # Step 3: Sort by date
    sorted_stats = dict(sorted(finalized_stats.items()))

    return sorted_stats
def find_peak_sales_day(transactions):
    """
    Identifies the date with highest revenue.
    Returns: tuple (date, revenue, transaction_count)
    """
    from collections import defaultdict

    date_stats = defaultdict(lambda: {'revenue': 0.0, 'transaction_count': 0})

    # Step 1: Aggregate revenue and count per date
    for tx in transactions:
        try:
            date = tx['Date']
            amount = tx['Quantity'] * tx['UnitPrice']
            date_stats[date]['revenue'] += amount
            date_stats[date]['transaction_count'] += 1
        except (KeyError, TypeError):
            continue

    # Step 2: Find peak date
    peak_date = max(date_stats.items(), key=lambda x: x[1]['revenue'])

    date = peak_date[0]
    revenue = round(peak_date[1]['revenue'], 2)
    count = peak_date[1]['transaction_count']

    return (date, revenue, count)

def low_performing_products(transactions, threshold=10):
    """
    Identifies products with low sales.
    Returns: list of tuples (ProductName, TotalQuantity, TotalRevenue)
    """
    from collections import defaultdict

    product_stats = defaultdict(lambda: {'quantity': 0, 'revenue': 0.0})

    # Step 1: Aggregate quantity and revenue
    for tx in transactions:
        try:
            name = tx['ProductName']
            qty = tx['Quantity']
            price = tx['UnitPrice']
            product_stats[name]['quantity'] += qty
            product_stats[name]['revenue'] += qty * price
        except (KeyError, TypeError):
            continue

    # Step 2: Filter low performers
    low_products = [
        (name, stats['quantity'], round(stats['revenue'], 2))
        for name, stats in product_stats.items()
        if stats['quantity'] < threshold
    ]

    # Step 3: Sort by quantity ascending
    low_products.sort(key=lambda x: x[1])

    return low_products

def enrich_sales_data(transactions, product_map):
    """
    Enriches each transaction with product info from the product_map.
    Adds fields: title, category, brand, rating
    """
    enriched = []

    for tx in transactions:
        pid = tx.get("ProductID", "").replace("P", "")
        if not pid.isdigit():
            continue

        pid_int = int(pid)
        product = product_map.get(pid_int)

        if product:
            tx["ProductTitle"] = product.get("title", "Unknown")
            tx["ProductCategory"] = product.get("category", "Unknown")
            tx["ProductBrand"] = product.get("brand", "Unknown")
            tx["ProductRating"] = product.get("rating", 0.0)
        else:
            tx["ProductTitle"] = "Unknown"
            tx["ProductCategory"] = "Unknown"
            tx["ProductBrand"] = "Unknown"
            tx["ProductRating"] = 0.0

        enriched.append(tx)

    print(f"✅ Enriched {len(enriched)} transactions with product info.")
    return enriched