from datetime import datetime
import numpy as np

class MovieBookingSystem:
    def __init__(self):
        self.movies = []

    def add_movie(self, name, price, start_time, end_time, n):
        start_time = datetime.strptime(start_time, '%H:%M')
        end_time = datetime.strptime(end_time, '%H:%M')
        movie = {'name': name, 'price': price, 'start_time': start_time, 'end_time': end_time, 'seats': np.zeros((n, n), dtype=int)}
        self.movies.append(movie)

    def book_ticket(self, name, seats_to_book):
        for movie in self.movies:
            if movie['name'] == name:
                for seat in seats_to_book:
                    row, col = seat
                    if movie['seats'][row][col] == 0:
                        movie['seats'][row][col] = 1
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