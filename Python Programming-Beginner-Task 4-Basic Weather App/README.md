# Basic Weather App

## Project Description
A simple Python application that retrieves current weather information based on the city entered by the user.

## Technologies Used
- Python
- Requests
- Open-Meteo API
- JSON

## Features
- Accepts a city name from the user.
- Retrieves city coordinates using the Geocoding API.
- Fetches current weather information.
- Displays temperature in Celsius and Fahrenheit.
- Displays humidity, weather description and wind speed.
- Handles invalid city names, empty input and network errors.

## How It Works
The application first uses the Open-Meteo Geocoding API to find the city's coordinates. It then uses the coordinates to retrieve current weather information from the Open-Meteo Weather API.

## How to Run
1. Install Python.
2. Install the required library:

   `pip install requests`

3. Run the application:

   `python weather_app.py`

## Screenshots

### Successful Execution
![Successful Execution](success_execution_weather.png)

### Error Handling
![Error Handling](error_handling_weather.png)

## API Used
Open-Meteo: https://open-meteo.com/