"""
Script to create sample Excel file for testing
Run this script to generate the employee_data.xlsx file
"""
import pandas as pd

data = {
    'Name': ['John Doe', 'Jane Smith', 'Mike Johnson', 'Sarah Williams', 'David Brown',
             'Emily Davis', 'Robert Wilson', 'Lisa Anderson', 'James Taylor', 'Mary Thomas',
             'Charles Jackson', 'Patricia White', 'Christopher Harris', 'Jennifer Martin', 'Daniel Thompson'],
    'Department': ['IT', 'HR', 'Sales', 'Marketing', 'IT', 'Finance', 'Sales', 'HR', 'IT', 'Marketing',
                   'Sales', 'Finance', 'IT', 'HR', 'Sales'],
    'Salary': [75000, 65000, 55000, 70000, 80000, 72000, 58000, 68000, 85000, 71000,
               60000, 74000, 90000, 70000, 57000],
    'Age': [28, 32, 25, 30, 35, 29, 27, 33, 38, 31, 26, 34, 40, 36, 24],
    'Experience': [5, 8, 3, 6, 10, 4, 4, 9, 12, 7, 5, 8, 15, 11, 2],
    'Performance': [85, 90, 75, 88, 92, 82, 78, 87, 95, 85, 80, 88, 98, 90, 73]
}

df = pd.DataFrame(data)
df.to_excel('sample_data/employee_data.xlsx', index=False)
print("Sample Excel file created successfully at sample_data/employee_data.xlsx")

