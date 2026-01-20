import os
from datetime import datetime
from collections import defaultdict

def generate_sales_report(transactions, enriched_transactions, output_file='output/sales_report.txt'):
    """
    Generates a comprehensive formatted text report with multiple sections.
    """

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # HEADER
    total_records = len(transactions)
    generation_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # OVERALL SUMMARY
    total_revenue = sum(float(t.get("UnitPrice", 0)) * int(t.get("Quantity", 0)) for t in transactions)
    total_transactions = len(transactions)
    avg_order_value = total_revenue / total_transactions if total_transactions else 0
    dates = [t.get("Date") for t in transactions if t.get("Date")]
    date_range = f"{min(dates)} to {max(dates)}" if dates else "N/A"

    # REGION-WISE PERFORMANCE
    region_stats = defaultdict(lambda: {"sales": 0, "count": 0})
    for t in transactions:
        region = t.get("Region", "Unknown")
        revenue = float(t.get("UnitPrice", 0)) * int(t.get("Quantity", 0))
        region_stats[region]["sales"] += revenue
        region_stats[region]["count"] += 1
    total_sales = sum(r["sales"] for r in region_stats.values())
    region_table = sorted(region_stats.items(), key=lambda x: x[1]["sales"], reverse=True)

    # TOP 5 PRODUCTS
    product_stats = defaultdict(lambda: {"qty": 0, "revenue": 0})
    for t in transactions:
        pname = t.get("ProductName", "Unknown")
        qty = int(t.get("Quantity", 0))
        revenue = float(t.get("UnitPrice", 0)) * qty
        product_stats[pname]["qty"] += qty
        product_stats[pname]["revenue"] += revenue
    top_products = sorted(product_stats.items(), key=lambda x: x[1]["revenue"], reverse=True)[:5]

    # TOP 5 CUSTOMERS
    customer_stats = defaultdict(lambda: {"spent": 0, "orders": 0})
    for t in transactions:
        cid = t.get("CustomerID", "Unknown")
        revenue = float(t.get("UnitPrice", 0)) * int(t.get("Quantity", 0))
        customer_stats[cid]["spent"] += revenue
        customer_stats[cid]["orders"] += 1
    top_customers = sorted(customer_stats.items(), key=lambda x: x[1]["spent"], reverse=True)[:5]

    # DAILY SALES TREND
    daily_stats = defaultdict(lambda: {"revenue": 0, "transactions": 0, "customers": set()})
    for t in transactions:
        date = t.get("Date", "Unknown")
        cid = t.get("CustomerID", "Unknown")
        revenue = float(t.get("UnitPrice", 0)) * int(t.get("Quantity", 0))
        daily_stats[date]["revenue"] += revenue
        daily_stats[date]["transactions"] += 1
        daily_stats[date]["customers"].add(cid)
    daily_table = sorted(daily_stats.items(), key=lambda x: x[0])

    # PRODUCT PERFORMANCE ANALYSIS
    best_day = max(daily_table, key=lambda x: x[1]["revenue"])[0] if daily_table else "N/A"
    low_products = [p for p, stats in product_stats.items() if stats["qty"] == 0]
    avg_txn_value_region = {r: (stats["sales"] / stats["count"] if stats["count"] else 0) for r, stats in region_stats.items()}

    # API ENRICHMENT SUMMARY
    enriched_count = sum(1 for t in enriched_transactions if t.get("API_Match"))
    enrichment_rate = (enriched_count / len(enriched_transactions) * 100) if enriched_transactions else 0
    failed_products = [t.get("ProductID") for t in enriched_transactions if not t.get("API_Match")]

    # WRITE REPORT
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("============================================\n")
        f.write("           SALES ANALYTICS REPORT\n")
        f.write(f"         Generated: {generation_time}\n")
        f.write(f"         Records Processed: {total_records}\n")
        f.write("============================================\n\n")

        f.write("OVERALL SUMMARY\n")
        f.write("--------------------------------------------\n")
        f.write(f"Total Revenue:        ₹{total_revenue:,.2f}\n")
        f.write(f"Total Transactions:   {total_transactions}\n")
        f.write(f"Average Order Value:  ₹{avg_order_value:,.2f}\n")
        f.write(f"Date Range:           {date_range}\n\n")

        f.write("REGION-WISE PERFORMANCE\n")
        f.write("--------------------------------------------\n")
        f.write("Region    Sales         % of Total  Transactions\n")
        for region, stats in region_table:
            pct = (stats["sales"] / total_sales * 100) if total_sales else 0
            f.write(f"{region:<10} ₹{stats['sales']:,.0f}   {pct:5.2f}%      {stats['count']}\n")
        f.write("\n")

        f.write("TOP 5 PRODUCTS\n")
        f.write("--------------------------------------------\n")
        f.write("Rank  Product Name           Quantity   Revenue\n")
        for i, (pname, stats) in enumerate(top_products, 1):
            f.write(f"{i:<5} {pname:<20} {stats['qty']:<9} ₹{stats['revenue']:,.0f}\n")
        f.write("\n")

        f.write("TOP 5 CUSTOMERS\n")
        f.write("--------------------------------------------\n")
        f.write("Rank  Customer ID   Total Spent   Orders\n")
        for i, (cid, stats) in enumerate(top_customers, 1):
            f.write(f"{i:<5} {cid:<12} ₹{stats['spent']:,.0f}   {stats['orders']}\n")
        f.write("\n")

        f.write("DAILY SALES TREND\n")
        f.write("--------------------------------------------\n")
        f.write("Date         Revenue      Transactions   Unique Customers\n")
        for date, stats in daily_table:
            f.write(f"{date:<12} ₹{stats['revenue']:,.0f}   {stats['transactions']:<12} {len(stats['customers'])}\n")
        f.write("\n")

        f.write("PRODUCT PERFORMANCE ANALYSIS\n")
        f.write("--------------------------------------------\n")
        f.write(f"Best Selling Day: {best_day}\n")
        f.write(f"Low Performing Products: {', '.join(low_products) if low_products else 'None'}\n")
        f.write("Average Transaction Value per Region:\n")
        for r, val in avg_txn_value_region.items():
            f.write(f"  {r}: ₹{val:,.2f}\n")
        f.write("\n")

        f.write("API ENRICHMENT SUMMARY\n")
        f.write("--------------------------------------------\n")
        f.write(f"Total Products Enriched: {enriched_count}\n")
        f.write(f"Success Rate: {enrichment_rate:.2f}%\n")
        f.write(f"Failed Products: {', '.join(failed_products) if failed_products else 'None'}\n")

    print(f"✅ Sales report generated at {output_file}")