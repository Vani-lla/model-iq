import itertools

def car_race_collision(n: int):
    # Sort the cars
    left_to_right_cars = list(range(n))
    right_to_left_cars = list(range(n))
    left_to_right_cars.sort()
    right_to_left_cars.sort(reverse=True)

    # Initialize collision counter
    collisions = 0

    # Iterate through the sorted cars
    for left_to_right_car, right_to_left_car in zip(left_to_right_cars, right_to_left_cars):
        # Check for collision
        if left_to_right_car + right_to_left_car == n - 1:
            collisions += 1

    return collisions
