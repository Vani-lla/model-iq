class TimeUtils:
    def __init__(self):
        self.datetime = datetime.datetime.now()

    def get_current_time(self):
        return datetime.datetime.now().strftime('%H:%M:%S')

    def get_current_date(self):
        return datetime.datetime.now().strftime('%Y-%m-%d')

    def add_seconds(self, seconds):
        new_time = self.datetime + datetime.timedelta(seconds=seconds)
        return new_time.strftime('%H:%M:%S')

    def string_to_datetime(self, string):
        return datetime.datetime.strptime(string, '%Y-%m-%d %H:%M:%S')

    def datetime_to_string(self, datetime):
        return datetime.strftime('%Y-%m-%d %H:%M:%S')

    def get_minutes(self, string_time1, string_time2):
        time_format = '%Y-%m-%d %H:%M:%S'
        time1 = datetime.datetime.strptime(string_time1, time_format)
        time2 = datetime.datetime.strptime(string_time2, time_format)
        diff = abs((time2 - time1).total_seconds()) / 60
        return round(diff)

    def get_format_time(self, year, month, day, hour, minute, second):
        return datetime.datetime(year, month, day, hour, minute, second).strftime('%Y-%m-%d %H:%M:%S')