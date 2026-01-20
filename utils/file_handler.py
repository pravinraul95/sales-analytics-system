def read_sales_data(filename):
    """
    Reads sales data from file handling encoding issues

    Returns: list of raw lines (strings)
    """

    encodings = ['utf-8', 'latin-1', 'cp1252']
    for enc in encodings:
        try:
            with open(filename, encoding=enc) as f:
                lines = f.readlines()
            break  # stop if successful
        except UnicodeDecodeError:
            continue
        except FileNotFoundError:
            print("Error: File not found.")
            return []

    # Skip header and remove empty lines
    cleaned_lines = [line.strip() for line in lines[1:] if line.strip()]
    return cleaned_lines
from utils.file_handler import read_sales_data

# Call the function and store the result
data = read_sales_data("sales_data.txt")

# Now you can use 'data'
print(data[:5])
print("Total lines read:", len(data))

def parse_transactions(raw_lines):
    """
    Parses raw transaction lines into cleaned dictionaries.

    Returns: list of dictionaries with parsed and validated fields
    """

    parsed_data = []

    for line in raw_lines:
        fields = line.strip().split("|")

        # Skip rows with incorrect number of fields
        if len(fields) != 8:
            continue

        try:
            transaction = {
                'TransactionID': fields[0],
                'Date': fields[1],
                'ProductID': fields[2],
                'ProductName': fields[3].replace(",", ""),  # remove commas
                'Quantity': int(fields[4]),
                'UnitPrice': float(fields[5].replace(",", "")),  # remove commas then convert
                'CustomerID': fields[6],
                'Region': fields[7]
            }
            parsed_data.append(transaction)

        except ValueError:
            # Skip rows with conversion errors
            continue

    return parsed_data

def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    """
    Validates transactions and applies optional filters.
    Returns: (valid_filtered_transactions, invalid_count, filter_summary)
    """

    required_fields = [
        'TransactionID', 'Date', 'ProductID', 'ProductName',
        'Quantity', 'UnitPrice', 'CustomerID', 'Region'
    ]

    valid_transactions = []
    invalid_count = 0

    # Step 1: Validate transactions
    for tx in transactions:
        if not all(field in tx for field in required_fields):
            invalid_count += 1
            continue
        if not (tx['TransactionID'].startswith('T') and
                tx['ProductID'].startswith('P') and
                tx['CustomerID'].startswith('C')):
            invalid_count += 1
            continue
        if tx['Quantity'] <= 0 or tx['UnitPrice'] <= 0:
            invalid_count += 1
            continue

        valid_transactions.append(tx)

    total_input = len(transactions)
    filtered_by_region = 0
    filtered_by_amount = 0

    # Step 2: Display available regions and amount range
    regions = sorted(set(tx['Region'] for tx in valid_transactions))
    amounts = [tx['Quantity'] * tx['UnitPrice'] for tx in valid_transactions]
    print(f"Available regions: {regions}")
    print(f"Transaction amount range: Min = {min(amounts):.2f}, Max = {max(amounts):.2f}")

    # Step 3: Apply region filter
    if region:
        before = len(valid_transactions)
        valid_transactions = [tx for tx in valid_transactions if tx['Region'] == region]
        filtered_by_region = before - len(valid_transactions)
        print(f"Records after region filter: {len(valid_transactions)}")

    # Step 4: Apply amount filters
    if min_amount is not None:
        before = len(valid_transactions)
        valid_transactions = [tx for tx in valid_transactions if tx['Quantity'] * tx['UnitPrice'] >= min_amount]
        filtered_by_amount += before - len(valid_transactions)

    if max_amount is not None:
        before = len(valid_transactions)
        valid_transactions = [tx for tx in valid_transactions if tx['Quantity'] * tx['UnitPrice'] <= max_amount]
        filtered_by_amount += before - len(valid_transactions)

    print(f"Records after amount filter: {len(valid_transactions)}")

    # Step 5: Build summary
    summary = {
        'total_input': total_input,
        'invalid': invalid_count,
        'filtered_by_region': filtered_by_region,
        'filtered_by_amount': filtered_by_amount,
        'final_count': len(valid_transactions)
    }

    return valid_transactions, invalid_count, summary
def save_enriched_data(transactions, filename="data/enriched_sales_data.txt"):
    """
    Saves enriched transactions to a pipe-delimited text file.
    """
    import os
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    if not transactions:
        print("⚠️ No transactions to save.")
        return

    headers = list(transactions[0].keys())

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("|".join(headers) + "\n")
            for tx in transactions:
                row = [str(tx.get(h, "")) for h in headers]
                f.write("|".join(row) + "\n")

        print(f"✅ Enriched data saved to {filename}")

    except Exception as e:
        print(f"❌ Error saving enriched data: {e}")