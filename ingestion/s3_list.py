# Import AWS SDK for Python
import boto3

# Create an S3 client
s3 = boto3.client("s3", region_name="us-east-2")

# Define the bucket name
bucket_name = "sumanth-weather-data"

# Define the prefix to search
prefix = "raw/weather/"

# Retrieve objects from S3
response = s3.list_objects_v2(
    Bucket=bucket_name,
    Prefix=prefix
)

# Extract the list of objects
objects = response.get("Contents", [])

# Loop through each object
for obj in objects:

    # Display the object key
    print(obj["Key"])

    # Display the file size in bytes
    print("Size:", obj["Size"], "bytes")

    # Display the last modified timestamp
    print("Last modified:", obj["LastModified"])

# Display the number of returned objects
print("Total files:", len(objects))