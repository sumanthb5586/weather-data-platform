# Import AWS SDK for Python
import boto3

# Import datetime to generate a unique filename
from datetime import datetime, timezone

# Create an S3 client
s3 = boto3.client("s3", region_name="us-east-2")

# Define the S3 bucket name
bucket_name = "sumanth-weather-data"

# Define the local file path
file_path = "datasets/weather.json"

# Generate the current UTC timestamp
timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%f")

# Define the S3 object key
object_key = f"raw/weather/weather_{timestamp}.json"

# Upload the local file to S3
s3.upload_file(file_path, bucket_name, object_key)

# Display the uploaded file location
print(f"Uploaded to s3://{bucket_name}/{object_key}")