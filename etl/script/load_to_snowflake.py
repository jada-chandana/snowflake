import snowflake.connector
import pandas as pd

# Step 1: Read CSV file
file_path = r"C:\Users\chand\OneDrive\Desktop\etl\output\department_salary_summary\part-00000-1942385a-bf87-483c-853e-42d423dce570-c000.csv"
df = pd.read_csv(file_path)

# Step 2: Connect to Snowflake
conn = snowflake.connector.connect(
    user="Chandu",
    password="Chandu@9390554505",
    account="SPLGNEW-VM80694",
    warehouse="Compute_WH",
    database="company_db",
    schema="PUBLIC"
)

cursor = conn.cursor()

# Step 3: Insert data row by row
for index, row in df.iterrows():
    cursor.execute(
        """
        INSERT INTO DEPARTMENT_SALARY_SUMMARY 
        (department, total_salary, avg_salary, total_employees)
        VALUES (%s, %s, %s, %s)
        """,
        (row['department'], row['total_salary'], row['avg_salary'], row['total_employees'])
    )

print("Data loaded successfully")

# Step 4: Close connection
cursor.close()
conn.close()