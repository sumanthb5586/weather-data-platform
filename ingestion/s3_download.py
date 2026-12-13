# Import AWS SDK for Python
import boto3

# Create an S3 client
s3 = boto3.client("s3", region_name="us-east-2")

# Define the bucket name
bucket_name = "sumanth-weather-data"

# List weather files in S3
response = s3.list_objects_v2(
    Bucket=bucket_name,
    Prefix="raw/weather/"
)

# Extract the list of files
objects = response.get("Contents", [])

# Check if files are available
if objects:

    # Sort files by their last modified time
    objects.sort(key=lambda obj: obj["LastModified"])

    # Get the latest file
    object_key = objects[-1]["Key"]

    # Define the local destination
    file_path = "datasets/downloaded_weather.json"

    # Download the file from S3
    s3.download_file(bucket_name, object_key, file_path)

    # Display the downloaded file location
    print("Downloaded:", file_path)

else:

    # Display a message if no files exist
    print("No weather files found")