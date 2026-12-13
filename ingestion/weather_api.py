# Import library to call REST APIs
import requests

# Import library to work with JSON files
import json

# Import datetime to record ingestion time
from datetime import datetime, timezone

# Open-Meteo API endpoint
url = "https://api.open-meteo.com/v1/forecast"

# Store city names with latitude and longitude
cities = {
    "Houston": (29.76, -95.37),
    "Dallas": (32.78, -96.80),
    "New York": (40.71, -74.01),
    "Chicago": (41.88, -87.63),
    "Los Angeles": (34.05, -118.24),
    "Seattle": (47.61, -122.33),
    "Miami": (25.76, -80.19),
    "Denver": (39.74, -104.99),
    "Boston": (42.36, -71.06),
    "Atlanta": (33.75, -84.39)
}

# Create an empty list to store weather records
records = []

# Loop through each city and its coordinates
for city, coordinates in cities.items():

    # Define API request parameters
    params = {
        "latitude": coordinates[0],
        "longitude": coordinates[1],
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "UTC"
    }

    # Send a GET request to the API
    response = requests.get(url, params=params, timeout=30)

    # Raise an error if the request fails
    response.raise_for_status()

    # Convert the JSON response into a Python dictionary
    data = response.json()

    # Extract current weather information
    weather = data["current"]

    # Create a weather record for the city
    record = {
        "city": city,
        "observation_time": weather["time"],
        "temperature": weather["temperature_2m"],
        "humidity": weather["relative_humidity_2m"],
        "wind_speed": weather["wind_speed_10m"],
        "ingested_at": datetime.now(timezone.utc).isoformat()
    }

    # Add the record to the list
    records.append(record)

    # Display the collection progress
    print(f"Collected weather data for {city}")

# Open a JSON file in write mode
with open("datasets/weather.json", "w") as file:

    # Write all weather records into the JSON file
    json.dump(records, file, indent=4)

# Display the total number of collected records
print("Total records:", len(records))