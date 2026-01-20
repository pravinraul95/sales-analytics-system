# Sales Analytics System

This project is part of Assignment 3 for the Bitsom AI Course. It builds a modular, auditable pipeline to analyze sales transactions, enrich them with product data from an external API, and generate a comprehensive report.
---
Folder Structure
sales-analytics-system/
  ├── README.md
  ├── main.py
  ├── utils/
  │   ├── file_handler.py
  │   ├── data_processor.py
  │   └── api_handler.py
  ├── data/
  │   └── sales_data.txt (provided)
  ├── output/
  └── requirements.txt
---
## ⚙️ Setup Instructions

1. Clone the repository:

```bash
git clone https://github.com/your-username/sales-analytics-system
cd sales-analytics-system

2. Instal dependcies:

pip install -r requirements.txt

3. Run the main pipeline:

python main.py

You’ll be prompted to apply filters (region, amount). The script will:
- Load and validate sales data
- Enrich transactions with product info from DummyJSON API
- Save enriched data
- Generate a detailed report

Author 
Pravin Raul
Student ID: BITSoM_BA_25071900
Course: Bitsom AI Course — Assignment 3

