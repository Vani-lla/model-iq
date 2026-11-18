class CalendarUtil:
    def __init__(self):
        self.events = []

    def add_event(self, event):
        self.events.append(event)

    def remove_event(self, event):
        self.events.remove(event)

    def get_events(self, date):
        return [event for event in self.events if event['date'] == date]

    def is_available(self, start_time, end_time):
        for event in self.events:
            if start_time <= event['end_time'] and end_time >= event['start_time']:
                return False
        return True

    def get_available_slots(self, date):
        slots = []
        events_on_date = [event for event in self.events if event['date'] == date]
        for i in range(len(events_on_date) - 1):
            start_time = events_on_date[i]['end_time']
            end_time = events_on_date[i + 1]['start_time']
            slots.append((start_time, end_time))
        return slots

    def get_upcoming_events(self, date, num_events):
        upcoming_events = [event for event in self.events if event['date'] >= date]
        upcoming_events.sort(key=lambda x: x['date'])
        return upcoming_events[:num_events]