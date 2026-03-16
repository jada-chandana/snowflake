import snowflake.connector

# Step 1: Connect
conn = snowflake.connector.connect(
    user="Chandu",
    password="Chandu@9390554505",
    account="SPLGNEW-VM80694",
    warehouse="Compute_WH",
    database="company_db",
    schema="PUBLIC"
)

cursor = conn.cursor()

# Step 2: Create stage
cursor.execute("""
CREATE OR REPLACE STAGE department_unload_stage
FILE_FORMAT=(TYPE=CSV COMPRESSION=NONE)
""")

# Step 3: Unload table data to stage
cursor.execute("""
COPY INTO @department_unload_stage/department_data
FROM DEPARTMENT_SALARY_SUMMARY
FILE_FORMAT=(TYPE=CSV  COMPRESSION=NONE)
OVERWRITE=TRUE
""")

print("Data exported to stage")

# Step 4: Download from stage
cursor.execute("""
GET @department_unload_stage
file://C:/Users/chand/OneDrive/Desktop/snowflake_exports/
""")

print("File downloaded successfully")

cursor.close()
conn.close()