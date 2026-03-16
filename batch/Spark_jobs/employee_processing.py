from pyspark.sql import SparkSession

# Step 1: Create SparkSession
spark = SparkSession.builder \
    .appName("WriteCSVExample") \
    .getOrCreate()

# Example DataFrame
data = [("Jada", 25), ("Chandana", 30)]
columns = ["name", "age"]

df = spark.createDataFrame(data, columns)

# Step 2: Ensure at least 1 partition
df = df.coalesce(1)  # writes a single part file

# Step 3: Write to CSV
output_path = "output/users/"

df.write \
    .option("header", True) \
    .mode("overwrite") \
    .csv(output_path)

spark.stop()