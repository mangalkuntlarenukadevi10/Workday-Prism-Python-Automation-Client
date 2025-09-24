import json
import pandas as pd

# Load mock datasets
with open("mock_datasets.json") as f:
    datasets = json.load(f)

print("Available Datasets:\n")
for d in datasets:
    print(f"Dataset Name: {d['name']}")
    print(f"Type: {d['type']}")
    print(f"Last Modified: {d['last_modified']}")
    print(f"Columns: {', '.join(d['columns'])}")
    print(f"Rows Available: {d['rows']}")
    print("-" * 40)

# Simulate loading first dataset
mock_data = [
    ["W001", "Alice Johnson", "HR", 85000, "2020-01-15"],
    ["W002", "Bob Smith", "Finance", 72000, "2019-07-01"],
    ["W003", "Charlie Lee", "IT", 95000, "2021-03-10"]
]

df = pd.DataFrame(mock_data, columns=datasets[0]["columns"])
df.to_csv("employee_data.csv", index=False)

print("\nLoaded dataset 'Employee_Data' and saved to employee_data.csv")
print(df)
