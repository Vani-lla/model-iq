class WeatherSystem:
    def __init__(self, city) -> None:
        self.temperature = None
        self.weather = None
        self.city = city
        self.weather_list = {}

    def query(self, weather_list, tmp_units='celsius') -> tuple:
        if self.city in weather_list:
            weather_info = weather_list[self.city]
            self.temperature = weather_info['temperature']
            self.weather = weather_info['weather']
            if tmp_units == 'fahrenheit':
                self.temperature = self.celsius_to_fahrenheit()
            return self.temperature, self.weather
        else:
            return None, None

    def set_city(self, city) -> None:
        self.city = city

    def celsius_to_fahrenheit(self) -> float:
        return (self.temperature * 9/5) + 32

    def fahrenheit_to_celsius(self) -> float:
        return (self.temperature - 32) * 5/9