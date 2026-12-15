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

# Get the current UTC date and time
now = datetime.now(timezone.utc)

# Generate the date-based partition path
partition = now.strftime("year=%Y/month=%m/day=%d")

# Generate a unique timestamp for the filename
timestamp = now.strftime("%H%M%S_%f")

# Create the partitioned S3 object key
object_key = f"raw/weather/{partition}/weather_{timestamp}.json"

# Upload the local file to S3
s3.upload_file(file_path, bucket_name, object_key)

# Display the uploaded file location
print(f"Uploaded to s3://{bucket_name}/{object_key}")