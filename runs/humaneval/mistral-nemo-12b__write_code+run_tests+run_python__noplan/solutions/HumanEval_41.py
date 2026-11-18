def car_race_collision(n: int):
    collisions = 0
    for i in range(n):
        for j in range(n):
            if i != j:
                collisions += 1
    return collisions
