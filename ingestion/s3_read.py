# Import required libraries
import boto3
import pandas as pd
import json

# Create an S3 client
s3 = boto3.client("s3", region_name="us-east-2")

# Define the bucket name
bucket_name = "sumanth-weather-data"

# List available weather files
response = s3.list_objects_v2(
    Bucket=bucket_name,
    Prefix="raw/weather/"
)

# Extract available objects
objects = response.get("Contents", [])

# Stop if no files are available
if not objects:
    raise SystemExit("No weather files found")

# Get the latest file using timestamp-based filenames
object_key = objects[-1]["Key"]

# Retrieve the file from S3
response = s3.get_object(
    Bucket=bucket_name,
    Key=object_key
)

# Read the file content
content = response["Body"].read()

# Convert JSON content into Python records
records = json.loads(content)

# Convert records into a Pandas DataFrame
df = pd.DataFrame(records)

# Display the weather data
print(df)

# Display the total number of records
print("Total records:", len(df))