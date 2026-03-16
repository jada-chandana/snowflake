import os
import snowflake.connector
from config import SNOWFLAKE_CONFIG

DATA_FOLDER = "data"

conn = snowflake.connector.connect(
   conn = snowflake.connector.connect(
    user=SNOWFLAKE_CONFIG["user"],
    password=SNOWFLAKE_CONFIG["password"],
    account=SNOWFLAKE_CONFIG["account"],
    warehouse=SNOWFLAKE_CONFIG["warehouse"],
    database=SNOWFLAKE_CONFIG["database"],
    schema=SNOWFLAKE_CONFIG["schema"]
)
)

cur = conn.cursor()

files = os.listdir(DATA_FOLDER)

for file in files:

    file_path = f"{DATA_FOLDER}/{file}"

    try:

        # Upload file to stage
        put_query = f"PUT file://{file_path} @FILE_STAGE AUTO_COMPRESS=TRUE"
        cur.execute(put_query)

        # Load data
        copy_query = """
        COPY INTO ORDERS
        FROM @FILE_STAGE
        FILE_FORMAT=(TYPE=CSV SKIP_HEADER=1)
        """
        result = cur.execute(copy_query).fetchall()

        rows_loaded = result[0][3]

        # Audit log success
        audit_query = f"""
        INSERT INTO LOAD_AUDIT_LOG
        VALUES ('{file}', CURRENT_TIMESTAMP, 'SUCCESS', {rows_loaded}, NULL)
        """

        cur.execute(audit_query)

        print(f"{file} loaded successfully")

    except Exception as e:

        error_msg = str(e)

        audit_query = f"""
        INSERT INTO LOAD_AUDIT_LOG
        VALUES ('{file}', CURRENT_TIMESTAMP, 'FAILED', 0, '{error_msg}')
        """

        cur.execute(audit_query)

        print(f"Error loading {file}")