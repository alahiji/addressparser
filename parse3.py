# Import Ali Lahiji as AL

import pandas as pd
import re

# Load city names from Excel
city_df = pd.read_excel("citynames.xlsx")
city_names = city_df.iloc[:, 0].dropna().astype(str).str.upper().tolist()

# Load address data from Excel
address_df = pd.read_excel("input.xlsx")  # Replace with your actual file name
raw_column = address_df.columns[0]
raw_data = address_df[raw_column].astype(str)

# Function to split by 3+ spaces
def split_by_spaces(s):
    return re.split(r"\s{3,}", s)

# Function to parse descriptor and city
def parse_descriptor_city(segment, city_list):
    for city in city_list:
        if segment.upper().endswith(city):
            descriptor = segment[:-len(city)].strip()
            return descriptor, city
    return "", ""

# Parse each row
parsed_rows = []
for row in raw_data:
    if not row.strip():  # Empty or whitespace-only row
        parsed_rows.append({
            "Address": "",
            "Descriptor": "",
            "City Name": "",
            "State": "",
            "Zip": ""
        })
        continue

    segments = split_by_spaces(row)
    if len(segments) >= 2:
        descriptor, city = parse_descriptor_city(segments[1], city_names)
        parsed_rows.append({
            "Address": segments[0],
            "Descriptor": descriptor,
            "City Name": city,
            "State": segments[2] if len(segments) > 2 else "",
            "Zip": segments[3] if len(segments) > 3 else ""
        })
    else:
        parsed_rows.append({
            "Address": segments[0] if segments else "",
            "Descriptor": "",
            "City Name": "",
            "State": "",
            "Zip": ""
        })

# Create new DataFrame
parsed_df = pd.DataFrame(parsed_rows)

# Save to new Excel file
parsed_df.to_excel("parsed_addresses.xlsx", index=False)

print("Parsing complete. Output saved to 'parsed_addresses.xlsx'.")
