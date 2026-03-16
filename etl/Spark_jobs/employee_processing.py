from pyspark.sql import SparkSession
from pyspark.sql.functions import sum as spark_sum, avg, count
from pyspark.sql.types import IntegerType

# Step 1: Create Spark Session
spark = SparkSession.builder \
    .appName("DepartmentSalarySummary") \
    .getOrCreate()

# Step 2: Read CSV
df = spark.read \
    .option("header", True) \
    .option("inferSchema", True) \
    .csv("data/users.csv")

# Step 3: Ensure salary column is numeric
df = df.withColumn("salary", df["salary"].cast(IntegerType()))

# Step 4: Department wise aggregation
dept_salary = df.groupBy("department").agg(
    spark_sum("salary").alias("total_salary"),
    avg("salary").alias("avg_salary"),
    count("id").alias("total_employees")
)

# Step 5: Show result (optional)
dept_salary.show()

# Step 6: Write output CSV
# Step 6: Write output CSV
dept_salary.coalesce(1).write \
    .option("header", True) \
    .mode("overwrite") \
    .csv("output/department_salary_summary")