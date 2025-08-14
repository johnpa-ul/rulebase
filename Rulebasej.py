def classify_weather(humidity, cloudiness, temperature):
    """
    More accurate rule-based weather classification.
    Inputs:
        humidity: 0-100 (%)
        cloudiness: 0-100 (%)
        temperature: degrees Celsius
    Output:
        String describing the weather condition.
    """

    # Rainy conditions: very high humidity + high cloudiness
    if humidity >= 85 and cloudiness >= 75:
        return "Rainy"

    # Thunderstorm possibility (very high humidity, high temp, and cloudiness)
    if humidity >= 90 and cloudiness >= 80 and temperature >= 25:
        return "Thunderstorm"

    # Clear & sunny: low humidity, low cloudiness, warm temp
    if humidity <= 40 and cloudiness <= 30 and temperature >= 25:
        return "Sunny"

    # Hot and humid but less cloudy
    if temperature > 30 and humidity > 70 and cloudiness < 50:
        return "Hot and Humid"

    # Overcast/cloudy but dry or moderate humidity
    if cloudiness >= 60 and humidity <= 80 and temperature >= 15:
        return "Cloudy"

    # Foggy: low temperature + high humidity + moderate cloudiness
    if temperature <= 10 and humidity >= 85 and cloudiness >= 40:
        return "Foggy"

    # Cold and dry: low temp and low humidity
    if temperature <= 10 and humidity < 40:
        return "Cold and Dry"

    # Cool and comfortable (mild temperature, moderate humidity and cloudiness)
    if 15 <= temperature <= 25 and 40 <= humidity <= 70 and cloudiness <= 60:
        return "Pleasant Weather"

    # Warm but slightly cloudy or humid
    if temperature > 25 and 40 <= humidity <= 70 and cloudiness <= 60:
        return "Warm and Mild"

    # Default fallback
    return "Moderate Weather"


if __name__ == "__main__":
    print("Enter weather parameters to classify the weather condition:")

    try:
        humidity = float(input("Humidity (0-100%): "))
        cloudiness = float(input("Cloudiness (0-100%): "))
        temperature = float(input("Temperature (°C): "))

        # Input validation
        if not (0 <= humidity <= 100):
            raise ValueError("Humidity must be 0-100%")
        if not (0 <= cloudiness <= 100):
            raise ValueError("Cloudiness must be 0-100%")
        if not (-50 <= temperature <= 60):
            raise ValueError("Temperature out of realistic range")

        result = classify_weather(humidity, cloudiness, temperature)
        print(f"Weather condition: {result}")

        if result == "Rainy" or result == "Thunderstorm":
            print("🌂 Don't forget to bring an umbrella!")

    except ValueError as e:
        print(f"Invalid input: {e}")
