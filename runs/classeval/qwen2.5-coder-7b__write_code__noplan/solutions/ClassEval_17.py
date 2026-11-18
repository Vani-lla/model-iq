from datetime import datetime, timedelta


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
            if start_time < event['end_time'] and end_time > event['start_time']:
                return False
        return True

    def get_available_slots(self, date):
        slots = [(datetime.min, datetime.min)]
        for event in self.events:
            if event['date'] == date:
                if event['start_time'] > slots[-1][1]:
                    slots.append((event['start_time'], event['end_time']))
                else:
                    slots[-1] = (slots[-1][0], max(slots[-1][1], event['end_time']))
        slots.append((datetime.max, datetime.max))
        return [(slots[i][1], slots[i+1][0]) for i in range(len(slots)-1) if slots[i+1][0] - slots[i][1] > timedelta(0)]

    def get_upcoming_events(self, date, num_events):
        upcoming_events = [event for event in self.events if event['date'] >= date]
        upcoming_events.sort(key=lambda x: x['start_time'])
        return upcoming_events[:num_events]