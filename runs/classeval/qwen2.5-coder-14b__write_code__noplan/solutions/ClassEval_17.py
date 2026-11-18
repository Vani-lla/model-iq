from datetime import datetime, timedelta
class CalendarUtil:
    def __init__(self):
        self.events = []

    def add_event(self, event):
        self.events.append(event)

    def remove_event(self, event):
        self.events.remove(event)

    def get_events(self, date):
        return [event for event in self.events if event['date'].date() == date.date()]

    def is_available(self, start_time, end_time):
        for event in self.events:
            if event['start_time'] < end_time and event['end_time'] > start_time:
                return False
        return True

    def get_available_slots(self, date):
        available_slots = []
        current_time = datetime.combine(date, datetime.min.time())
        for event in sorted(self.events, key=lambda x: x['start_time']):
            if event['start_time'] > current_time:
                available_slots.append((current_time, event['start_time']))
            current_time = max(current_time, event['end_time'])
        if current_time < datetime.combine(date + timedelta(days=1), datetime.min.time()):
            available_slots.append((current_time, datetime.combine(date + timedelta(days=1), datetime.min.time())))
        return available_slots

    def get_upcoming_events(self, num_events):
        return sorted(self.events, key=lambda x: x['start_time'])[:num_events]