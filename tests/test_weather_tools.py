from get_weather.weather_tools import get_weather


def test_empty_location():
    assert get_weather.invoke({"location": "  "}) == "Please provide a location name."
