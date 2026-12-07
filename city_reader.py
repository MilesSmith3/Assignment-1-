# city_reader.py
# Read the city data from a CSV File
# Starter Code from CSC 210
# Modified by: [Miles Smith]

from csv import DictReader
from city_data import CityData

def read_city_from_csv(file_path, city_name):
    years = []
    populations = []

    with open(file_path, newline='') as csv_file:
        reader = DictReader(csv_file)

        for row in reader:
            if row['City'].strip().lower() == city_name.strip().lower():
                years.append(int(row['Year']))
                populations.append(int(row['Population']))

    if not years:
        raise ValueError(f"City not found: {city_name}")

    return CityData(city_name, min(years), max(years), populations)
