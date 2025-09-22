import pandas as pd
import re

# Load the Excel file
df = pd.read_excel("example.xlsx")  # Replace with your actual file name

# Assume address data is in the first column
address_column = df.iloc[:, 0].astype(str)

# Function to process each entry
def process_entry(entry):
    # Split by 3 or more spaces
    parts = re.split(r"\s{3,}", entry.strip())

    # Pad to ensure at least 3 parts
    while len(parts) < 3:
        parts.append("")

    # Split second part by last number
    second = parts[1]
    matches = list(re.finditer(r"\d+", second))
    if matches:
        last = matches[-1]
        before = second[:last.end()].strip()
        after = second[last.end():].strip()
    else:
        before = ""
        after = second.strip()

    return pd.Series([parts[0], before, after, parts[2]])

# Apply the function
processed_df = address_column.apply(process_entry)
processed_df.columns = ['Column1', 'Column2A', 'Column2B', 'Column3']

# Append to original DataFrame
df = pd.concat([df, processed_df], axis=1)

# Save to Excel
df.to_excel("processed_addresses.xlsx", index=False)
