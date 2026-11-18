from datetime import datetime
import numpy as np

class MovieBookingSystem:
    def __init__(self):
        self.movies = []

    def add_movie(self, name, price, start_time, end_time, n):
        start_time = datetime.strptime(start_time, '%H:%M')
        end_time = datetime.strptime(end_time, '%H:%M')
        seats = np.zeros((n, n))
        self.movies.append({'name': name, 'price': price, 'start_time': start_time, 'end_time': end_time, 'seats': seats})

    def book_ticket(self, name, seats_to_book):
        for movie in self.movies:
            if movie['name'] == name:
                for seat in seats_to_book:
                    if movie['seats'][seat] == 0:
                        movie['seats'][seat] = 1
                    else:
                        return 'Booking failed.'
                return 'Booking success.'
        return 'Movie not found.'

    def available_movies(self, start_time, end_time):
        start_time = datetime.strptime(start_time, '%H:%M')
        end_time = datetime.strptime(end_time, '%H:%M')
        available_movies = []
        for movie in self.movies:
            if start_time <= movie['start_time'] <= end_time or start_time <= movie['end_time'] <= end_time:
                available_movies.append(movie['name'])
        return available_movies

# Example usage
system = MovieBookingSystem()
system.add_movie('Batman', 49.9, '17:05', '19:25', 3)
print(system.available_movies('12:00', '22:00'))
print(system.book_ticket('Batman', [(0, 0), (0, 1)]))
print(system.book_ticket('Batman', [(0, 0)]))
print(system.book_ticket('batman', [(0, 0)]))