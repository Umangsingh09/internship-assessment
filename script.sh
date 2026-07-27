#!/bin/bash

URL="https://raw.githubusercontent.com/datasets/s-and-p-500-companies/refs/heads/main/data/constituents.csv"
TMP_FILE="companies.csv"

curl -s "$URL" -o "$TMP_FILE"

echo "Company Name | Location | Founded Year"
echo "-----------------------------------------------------------"

python << 'EOF'
import csv
import re

with open("companies.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

def get_year(value):
    match = re.search(r"\d{4}", value)
    return int(match.group()) if match else 9999

rows.sort(key=lambda row: get_year(row["Founded"]))

for row in rows:
    print(f'{row["Security"]} | {row["Headquarters Location"]} | {row["Founded"]}')
EOF

# Uncomment the next line after verifying the output
# rm "$TMP_FILE"