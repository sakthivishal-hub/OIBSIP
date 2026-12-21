import requests

city = input("Enter city name: ").strip()

if not city:
    print("Error: City name cannot be empty.")

else:
    try:
        # Get city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        geo_response = requests.get(geo_url, params=geo_params, timeout=10)
        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if "results" not in geo_data:
            print("Error: City not found.")

        else:
            latitude = geo_data["results"][0]["latitude"]
            longitude = geo_data["results"][0]["longitude"]
            city_name = geo_data["results"][0]["name"]

            # Get current weather
            weather_url = "https://api.open-meteo.com/v1/forecast"
            weather_params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
                "temperature_unit": "celsius",
                "wind_speed_unit": "ms"
            }

            weather_response = requests.get(
                weather_url, params=weather_params, timeout=10
            )
            weather_response.raise_for_status()

            weather_data = weather_response.json()
            current = weather_data["current"]

            temperature_c = current["temperature_2m"]
            temperature_f = (temperature_c * 9 / 5) + 32
            humidity = current["relative_humidity_2m"]
            wind_speed = current["wind_speed_10m"]
            weather_code = current["weather_code"]

            descriptions = {
                0: "Clear sky",
                1: "Mainly clear",
                2: "Partly cloudy",
                3: "Overcast",
                45: "Fog",
                48: "Depositing rime fog",
                51: "Light drizzle",
                53: "Moderate drizzle",
                55: "Dense drizzle",
                61: "Slight rain",
                63: "Moderate rain",
                65: "Heavy rain",
                71: "Slight snow",
                73: "Moderate snow",
                75: "Heavy snow",
                80: "Rain showers",
                81: "Moderate rain showers",
                82: "Violent rain showers",
                95: "Thunderstorm"
            }

            description = descriptions.get(weather_code, "Unknown weather")

            print("\n--- Current Weather ---")
            print("City:", city_name)
            print("Temperature:", temperature_c, "°C")
            print("Temperature:", round(temperature_f, 2), "°F")
            print("Humidity:", humidity, "%")
            print("Weather:", description)
            print("Wind Speed:", wind_speed, "m/s")

    except requests.exceptions.Timeout:
        print("Error: Network request timed out.")

    except requests.exceptions.RequestException:
        print("Error: Unable to connect to the weather service.")

    except (KeyError, IndexError, TypeError):
        print("Error: Unable to process weather information.")
