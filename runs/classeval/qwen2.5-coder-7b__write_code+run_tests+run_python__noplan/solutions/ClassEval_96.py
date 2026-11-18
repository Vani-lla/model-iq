class WeatherSystem:
    def __init__(self, city) -> None:
        self.temperature = None
        self.weather = None
        self.city = city
        self.weather_list = {}

    def query(self, weather_list, tmp_units = 'celsius'):
        if self.city in weather_list:
            self.temperature = weather_list[self.city]['temperature']
            self.weather = weather_list[self.city]['weather']
            if tmp_units == 'fahrenheit':
                self.temperature = self.celsius_to_fahrenheit()
            return self.temperature, self.weather
        else:
            return None, None

    def set_city(self, city):
        self.city = city

    def celsius_to_fahrenheit(self):
        return (self.temperature * 9/5) + 32

    def fahrenheit_to_celsius(self):
        return (self.temperature - 32) * 5/9