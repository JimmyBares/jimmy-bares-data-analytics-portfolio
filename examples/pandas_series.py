"""Small pandas examples adapted from the Python for Analytics practice lab."""

import pandas as pd


temperatures = pd.Series(
    [28.5, 30.2, 25.8, 32.1, 27.4],
    name="temperature",
)
print("Daily temperatures:")
print(temperatures)

employee_data = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Charlie"],
        "Age": [28, 35, 30],
        "Department": ["HR", "IT", "Finance"],
    }
)
print("\nEmployee table preview:")
print(employee_data.head())

# A repeated label is permitted; it does not uniquely identify a row.
duplicate_index_data = pd.DataFrame(
    {"Score": [85, 90, 88, 92]},
    index=["A", "B", "A", "C"],
)
print("\nTable with a repeated index label:")
print(duplicate_index_data)
