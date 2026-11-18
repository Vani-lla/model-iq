class WeatherSystem:
    def __init__(self, city) -> None:
        self.temperature = None
        self.weather = None
        self.city = city
        self.weather_list = {}

    def query(self, weather_list, tmp_units='celsius'):
        if self.city != weather_list[self.city]['city']:
            self.set_city(weather_list[self.city]['city'])
        self.temperature = weather_list[self.city]['temperature']
        self.weather = weather_list[self.city]['weather']
        if tmp_units == 'fahrenheit':
            return self.celsius_to_fahrenheit(), self.weather
        return self.temperature, self.weather

    def set_city(self, city):
        self.city = city

    def celsius_to_fahrenheit(self):
        return self.temperature * 9 / 5 + 32

    def fahrenheit_to_celsius(self):
        return (self.temperature - 32) * 5 / 9