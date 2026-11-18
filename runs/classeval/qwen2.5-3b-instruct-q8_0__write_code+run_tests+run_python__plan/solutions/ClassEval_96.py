class WeatherSystem:
    def __init__(self, city) -> None:
        self.temperature = None
        self.weather = None
        self.city = city
        self.weather_list = {}

    def set_city(self, city):
        self.city = city

    def query(self, weather_list, tmp_units = 'celsius'):
        if self.city in weather_list:
            weather_info = weather_list[self.city]
            if tmp_units == 'celsius' and weather_info['temperature units'] == 'fahrenheit':
                self.temperature = (float(weather_info['temperature']) - 32) * 5/9
            elif tmp_units == 'fahrenheit' and weather_info['temperature units'] == 'celsius':
                self.temperature = float(weather_info['temperature']) * 9/5 + 32
            else:
                self.temperature = float(weather_info['temperature'])
            self.weather = weather_info['weather']
        else:
            self.temperature = None
            self.weather = None
        return (self.temperature, self.weather)

    def celsius_to_fahrenheit(self):
        if self.temperature is not None:
            return (self.temperature * 9/5 + 32)
        else:
            return None

    def fahrenheit_to_celsius(self):
        if self.temperature is not None:
            return (self.temperature - 32) * 5/9
        else:
            return None