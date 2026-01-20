import requests

def fetch_all_products():
    """
    Fetches all products from DummyJSON API.
    Returns: list of product dictionaries with selected fields.
    """
    url = "https://dummyjson.com/products?limit=100"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        products = data.get('products', [])

        # Extract required fields
        cleaned_products = [
    {
        'id': p.get('id'),
        'title': p.get('title'),
        'category': p.get('category'),
        'brand': p.get('brand', 'Unknown'),
        'price': p.get('price'),
        'rating': p.get('rating')
    }
    for p in products
]

        print(f"✅ Successfully fetched {len(cleaned_products)} products.")
        return cleaned_products

    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to fetch products: {e}")
        return []
import requests

def create_product_mapping(api_products):
    
 product_map = {}

 for p in api_products:
        if isinstance(p, dict) and 'id' in p:
            product_map[p['id']] = {
                'title': p.get('title', 'Unknown'),
                'category': p.get('category', 'Unknown'),
                'brand': p.get('brand', 'Unknown'),
                'rating': p.get('rating', 0.0)
            }
 return product_map

import requests

def fetch_all_products():
    """
    Fetches all products from DummyJSON API with limit=100.
    Returns a list of product dictionaries.
    """
    try:
        url = "https://dummyjson.com/products?limit=100"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        products = data.get("products", [])
        print(f"✅ Successfully fetched {len(products)} products.")
        return products
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to fetch products: {e}")
        return []

def create_product_mapping(api_products):
    
    product_map = {}

    for p in api_products:
        if not isinstance(p, dict):
            print("⚠️ Skipping non-dictionary product:", p)
            continue
        if 'id' not in p:
            print("⚠️ Skipping product with missing 'id':", p)
            continue

        pid = p['id']
        product_map[pid] = {
            'title': p.get('title', 'Unknown'),
            'category': p.get('category', 'Unknown'),
            'brand': p.get('brand', 'Unknown'),
            'rating': round(float(p.get('rating', 0.0)), 2)
        }

    print(f"✅ Created product mapping for {len(product_map)} products.")
    return product_map
def load_sales_data(filepath):
    """
    Loads sales data from a pipe-delimited text file.
    Returns a list of transaction dictionaries.
    """
    transactions = []

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            headers = f.readline().strip().split("|")
            for line in f:
                values = line.strip().split("|")
                txn = dict(zip(headers, values))
                transactions.append(txn)

        print(f"✅ Loaded {len(transactions)} transactions from {filepath}")
        return transactions

    except FileNotFoundError:
        print(f"❌ File not found: {filepath}")
        return []
    except Exception as e:
        print(f"❌ Error loading file: {e}")
        return []