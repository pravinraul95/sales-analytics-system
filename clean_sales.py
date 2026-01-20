
import pandas as pd

# Step 1: Count total records (including invalid ones)
with open("sales_data.txt", encoding="ISO-8859-1") as f:
    total_records = sum(1 for i, line in enumerate(f) if i > 0 and line.strip())


# Step 2: Load data
df = pd.read_csv("sales_data.txt",
                 delimiter="|",
                 encoding="ISO-8859-1",
                 on_bad_lines="skip")

# Step 3: Apply cleansing rules
df = df.dropna(subset=['CustomerID', 'Region'])
df = df[df['TransactionID'].astype(str).str.startswith('T')]

df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df = df[df['Quantity'] > 0]

df['UnitPrice'] = df['UnitPrice'].astype(str).str.replace(',', '')
df['UnitPrice'] = pd.to_numeric(df['UnitPrice'], errors='coerce')
df = df[df['UnitPrice'] > 0]

df['ProductName'] = df['ProductName'].str.replace(',', '')

# Step 4: Count valid and invalid records
valid_records = len(df)
invalid_records = total_records - valid_records

# Step 5: Print validation output
print(f"Total records parsed: {total_records}")
print(f"Invalid records removed: {invalid_records}")
print(f"Valid records after cleaning: {valid_records}")

from utils.file_handler import read_sales_data, parse_transactions
raw_lines = read_sales_data("sales_data.txt")
parsed = parse_transactions(raw_lines)

print(parsed[:3])
print("Parsed transactions:", len(parsed))  

from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter

raw_lines = read_sales_data("sales_data.txt")
parsed = parse_transactions(raw_lines)

valid_filtered, invalid_count, summary = validate_and_filter(parsed, region="South", min_amount=500, max_amount=5000)

print(valid_filtered[:3])  # preview filtered records
print("Validation Summary:", summary)

from utils.data_processor import calculate_total_revenue
total_revenue = calculate_total_revenue(valid_filtered)
print("Total Revenue:", total_revenue)

from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter
from utils.data_processor import region_wise_sales, calculate_total_revenue

# Step 1: Read and parse
raw_lines = read_sales_data("sales_data.txt")
parsed = parse_transactions(raw_lines)

# Step 2: Validate and filter (no region filter so we get all regions)
valid_filtered, invalid_count, summary = validate_and_filter(parsed, min_amount=500, max_amount=5000)

# Step 3: Print validation summary
print("Validation Summary:", summary)

# Step 4: Calculate total revenue
total_revenue = calculate_total_revenue(valid_filtered)
print("Total Revenue:", total_revenue)

# Step 5: Region-wise sales analysis
region_stats = region_wise_sales(valid_filtered)

# Step 6: Print region-wise stats in required format
for region, stats in region_stats.items():
    print(f"{region}: {{")
    print(f"  'total_sales': {stats['total_sales']},")
    print(f"  'transaction_count': {stats['transaction_count']},")
    print(f"  'percentage': {stats['percentage']}")
    print("}")

    from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter
from utils.data_processor import top_selling_products

# Step 1: Read and parse
raw_lines = read_sales_data("sales_data.txt")
parsed = parse_transactions(raw_lines)

# Step 2: Validate and filter (no region filter so we get all products)
valid_filtered, invalid_count, summary = validate_and_filter(parsed, min_amount=500, max_amount=5000)

# Step 3: Print validation summary
print("Validation Summary:", summary)

# Step 4: Top selling products
top_products = top_selling_products(valid_filtered, n=5)

# Step 5: Print results in required format
print("Top Selling Products:")
for name, qty, revenue in top_products:
    print(f"('{name}', {qty}, {revenue})")

    from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter
from utils.data_processor import customer_analysis

# Step 1: Read and parse
raw_lines = read_sales_data("sales_data.txt")
parsed = parse_transactions(raw_lines)

# Step 2: Validate and filter (no region filter so we get all customers)
valid_filtered, invalid_count, summary = validate_and_filter(parsed, min_amount=500, max_amount=5000)

# Step 3: Print validation summary
print("Validation Summary:", summary)

# Step 4: Customer purchase analysis
customer_stats = customer_analysis(valid_filtered)

# Step 5: Print results in required format
print("Customer Purchase Analysis:")
for cid, stats in customer_stats.items():
    print(f"{cid}: {{")
    print(f"  'total_spent': {stats['total_spent']},")
    print(f"  'purchase_count': {stats['purchase_count']},")
    print(f"  'avg_order_value': {stats['avg_order_value']},")
    print(f"  'products_bought': {stats['products_bought']}")
    print("}")
    from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter
from utils.data_processor import daily_sales_trend

# Step 1: Read and parse
raw_lines = read_sales_data("sales_data.txt")
parsed = parse_transactions(raw_lines)

# Step 2: Validate and filter (no region filter so we get all dates)
valid_filtered, invalid_count, summary = validate_and_filter(parsed, min_amount=500, max_amount=5000)

# Step 3: Print validation summary
print("Validation Summary:", summary)

# Step 4: Daily sales trend analysis
daily_stats = daily_sales_trend(valid_filtered)

# Step 5: Print results in required format
print("Daily Sales Trend:")
for date, stats in daily_stats.items():
    print(f"'{date}': {{")
    print(f"  'revenue': {stats['revenue']},")
    print(f"  'transaction_count': {stats['transaction_count']},")
    print(f"  'unique_customers': {stats['unique_customers']}")
    print("}")

    from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter
from utils.data_processor import find_peak_sales_day

# Step 1: Read and parse
raw_lines = read_sales_data("sales_data.txt")
parsed = parse_transactions(raw_lines)

# Step 2: Validate and filter (no region filter so we get all dates)
valid_filtered, invalid_count, summary = validate_and_filter(parsed, min_amount=500, max_amount=5000)

# Step 3: Print validation summary
print("Validation Summary:", summary)

# Step 4: Find peak sales day
peak_day = find_peak_sales_day(valid_filtered)

# Step 5: Print result in required format
print("Peak Sales Day:")
print(peak_day)  # Example: ('2024-12-15', 185000.0, 12)

from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter
from utils.data_processor import low_performing_products

# Step 1: Read and parse
raw_lines = read_sales_data("sales_data.txt")
parsed = parse_transactions(raw_lines)

# Step 2: Validate and filter (no region filter so we get all products)
valid_filtered, invalid_count, summary = validate_and_filter(parsed, min_amount=500, max_amount=5000)

# Step 3: Print validation summary
print("Validation Summary:", summary)

# Step 4: Identify low performing products
low_products = low_performing_products(valid_filtered, threshold=10)

# Step 5: Print results in required format
print("Low Performing Products:")
for name, qty, revenue in low_products:
    print(f"('{name}', {qty}, {revenue})")

from utils.api_handler import fetch_all_products

# Step 1: Fetch products from DummyJSON API
products = fetch_all_products()

# Step 2: Print status and preview output
if products:
    print("✅ Product fetch successful.")
    print("Sample Products:")
    for p in products[:5]:  # Show first 5 for preview
        print(p)
else:
    print("❌ Product fetch failed. Returned empty list.")

from utils.api_handler import fetch_all_products, create_product_mapping

# Step 1: Fetch products from DummyJSON API
products = fetch_all_products()

# Step 2: Create product mapping
product_map = create_product_mapping (products)

# Step 3: Print status and preview mapping

from utils.api_handler import fetch_all_products, create_product_mapping

# Step 1: Fetch products from DummyJSON API
products = fetch_all_products()

# Step 2: Create product mapping
product_map = create_product_mapping(products)

# Step 3: Print status and preview mapping
if product_map:
    print("✅ Product mapping created successfully.")
    print("Product Mapping Preview:")
    for pid in list(product_map.keys())[:5]:  # Show first 5 products
        print(pid, ":", product_map[pid])
else:
    print("❌ Product mapping failed. Returned empty dictionary.")

from utils.api_handler import fetch_all_products, create_product_mapping
from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter

# Step 1: Read raw sales lines
raw_lines = read_sales_data("sales_data.txt")

# Step 2: Parse into structured transactions
parsed_transactions = parse_transactions(raw_lines)

# Step 3: Validate transactions
transactions, invalid_count, summary = validate_and_filter(parsed_transactions)

# Step 4: Fetch products from DummyJSON API
products = fetch_all_products()

# Step 5: Create product mapping
product_map = create_product_mapping(products)

# Step 6: Preview product mapping
if product_map:
    print("✅ Product mapping created successfully.")
    print("Product Mapping Preview:")
    for pid in list(product_map.keys())[:5]:
        print(pid, ":", product_map[pid])
else:
    print("❌ Product mapping failed. Returned empty dictionary.")

from utils.report_generator import generate_sales_report
from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter

# Step 1: Load and validate original transactions
raw_lines = read_sales_data("sales_data.txt")
parsed = parse_transactions(raw_lines)
transactions, invalid_count, summary = validate_and_filter(parsed)

# Step 2: Load enriched transactions from file
from utils.file_handler import read_sales_data as read_enriched
enriched_lines = read_enriched("data/enriched_sales_data.txt")
enriched_transactions = parse_transactions(enriched_lines)

# Step 3: Generate report
generate_sales_report(transactions, enriched_transactions, output_file="output/sales_report.txt")