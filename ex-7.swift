import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Emma", "Frank", "Grace"],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "Finance", "IT"],
    "Salary": [50000, 65000, 72000, 80000, 55000, 90000, 85000]
}

df = pd.DataFrame(data)

percentile_75 = df["Salary"].quantile(0.75)
high_earners = df[df["Salary"] > percentile_75]

print("Employees with salary above 75th percentile:\n", high_earners)
