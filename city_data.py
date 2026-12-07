# city_data.py
# A class for storing a city's population data
# Starter Code from CSC 210
# Modified by: [Miles Smith]

class CityData:
    def __init__(self, name, start_year, end_year, data):
        self._name = name
        self._start_year = start_year
        self._end_year = end_year
        self._data = data

    @property
    def name(self):
        return self._name

    def __getitem__(self, year):
        if not isinstance(year, int):
            raise TypeError("Year must be an integer")
        if year < self._start_year or year > self._end_year:
            raise IndexError("Year out of range")
        return self._data[year - self._start_year]

    @property
    def start_year(self):
        return self._start_year

    @property
    def end_year(self):
        return self._end_year

    @property
    def max_year(self):
        return self._start_year + self._data.index(max(self._data))

    @property
    def min_year(self):
        return self._start_year + self._data.index(min(self._data))

    def population_growth(self, year1, year2):
        return self[year2] - self[year1]
