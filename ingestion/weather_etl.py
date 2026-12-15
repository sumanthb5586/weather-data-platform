# Import required libraries
import boto3
import pandas as pd
import json

# Create an S3 client
s3 = boto3.client("s3", region_name="us-east-2")

# Define the bucket name
bucket_name = "sumanth-weather-data"

# List raw weather files
response = s3.list_objects_v2(
    Bucket=bucket_name,
    Prefix="raw/weather/"
)

# Extract the available files
objects = response.get("Contents", [])

# Stop if no files are available
if not objects:
    raise SystemExit("No weather files found")

# Sort files by their last modified time and select the latest weather file
objects.sort(key=lambda obj: obj["LastModified"])
object_key = objects[-1]["Key"]

# Retrieve the JSON file from S3
response = s3.get_object(Bucket=bucket_name, Key=object_key)

# Read and convert JSON data into Python records
records = json.loads(response["Body"].read())

# Create a Pandas DataFrame
df = pd.DataFrame(records)

# Remove records with missing values
df = df.dropna()

# Remove duplicate weather observations
df = df.drop_duplicates(subset=["city", "observation_time"])

# Convert observation time into UTC datetime
df["observation_time"] = pd.to_datetime(
    df["observation_time"], utc=True
)

# Convert ingestion time into UTC datetime
df["ingested_at"] = pd.to_datetime(df["ingested_at"], utc=True)

# Define the local Parquet file path
file_path = "datasets/weather.parquet"

# Save the cleaned data in Parquet format
df.to_parquet(file_path, index=False)

# Generate the processed object key from the raw object key
processed_key = object_key.replace("raw/", "processed/", 1)
processed_key = processed_key.replace(".json", ".parquet")

# Upload the Parquet file to S3
s3.upload_file(file_path, bucket_name, processed_key)

# Display the processing results
print("Processed records:", len(df))
print("Uploaded:", processed_key)