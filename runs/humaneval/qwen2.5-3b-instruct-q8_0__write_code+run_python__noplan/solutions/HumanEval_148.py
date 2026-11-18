def bf(planet1, planet2):
    planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']
    planet_index1 = planets.index(planet1)
    planet_index2 = planets.index(planet2)
    if planet_index1 == -1 or planet_index2 == -1:
        return ()
    if planet_index1 > planet_index2:
        planet_index1, planet_index2 = planet_index2, planet_index1
    result = tuple(planets[planet_index1 + 1:planet_index2])
    return result