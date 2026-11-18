from datetime import datetime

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
            if start_time <= event['end_time'] and end_time >= event['start_time']:
                return False
        return True

    def get_available_slots(self, date):
        slots = []
        for event in self.events:
            if event['date'] == date:
                start_slot = (event['start_time'] - date).total_seconds() / 3600
                end_slot = (event['end_time'] - date).total_seconds() / 3600
                slots.append((start_slot, end_slot))
        for i in range(len(slots) - 1):
            for j in range(i + 1, len(slots)):
                if slots[i][1] >= slots[j][0]:
                    slots[i][1] = max(slots[i][1], slots[j][1])
        return [(start_slot, end_slot) for start_slot, end_slot in slots]

    def get_upcoming_events(self, num_events, date=datetime.now()):
        upcoming_events = [event for event in self.events if event['date'] > date]
        upcoming_events.sort(key=lambda x: x['date'] - date)
        return upcoming_events[:num_events]