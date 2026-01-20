from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter, save_enriched_data
from utils.api_handler import fetch_all_products, create_product_mapping
from utils.data_processor import enrich_sales_data
from utils.report_generator import generate_sales_report

def main():
    """
    Main execution function for Assignment 3
    """

    print("===========================================")
    print("     Welcome to Sales Analytics System     ")
    print("===========================================")

    try:
        # Step 1: Read and parse sales data
        raw_lines = read_sales_data("sales_data.txt")
        parsed = parse_transactions(raw_lines)

        # Step 2: Ask user if they want to filter
        print("\nWould you like to apply filters? (y/n): ", end="")
        choice = input().strip().lower()

        region = None
        min_amount = None
        max_amount = None

        if choice == "y":
            print("Enter region to filter (or leave blank): ", end="")
            region = input().strip()
            print("Enter minimum amount (or leave blank): ", end="")
            min_amt_input = input().strip()
            min_amount = float(min_amt_input) if min_amt_input else None
            print("Enter maximum amount (or leave blank): ", end="")
            max_amt_input = input().strip()
            max_amount = float(max_amt_input) if max_amt_input else None

        # Step 3: Validate and filter transactions
        transactions, invalid_count, summary = validate_and_filter(parsed, region, min_amount, max_amount)

        print("\n✅ Validation Summary:")
        for k, v in summary.items():
            print(f"{k.replace('_', ' ').title()}: {v}")

        # Step 4: Fetch product data from API
        products = fetch_all_products()
        product_map = create_product_mapping(products)

        # Step 5: Enrich transactions
        enriched_transactions = enrich_sales_data(transactions, product_map)

        # Step 6: Save enriched data
        save_enriched_data(enriched_transactions)

        # Step 7: Generate report
        generate_sales_report(transactions, enriched_transactions, output_file="output/sales_report.txt")

        # Step 8: Final success message
        print("\n🎉 All tasks completed successfully!")
        print("📁 Enriched data saved to: data/enriched_sales_data.txt")
        print("📄 Report saved to: output/sales_report.txt")

    except Exception as e:
        print("\n❌ An error occurred during execution.")
        print("Details:", str(e))

if __name__ == "__main__":
    main()