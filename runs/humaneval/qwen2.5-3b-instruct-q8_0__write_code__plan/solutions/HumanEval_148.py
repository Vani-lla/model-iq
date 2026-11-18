def bf(planet1, planet2):
    # Define the list of planets in the solar system
    planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']

    # Validate planet names
    if planet1 not in planets or planet2 not in planets:
        return ()

    # Sort planets based on proximity to the Sun
    planets.sort()

    # Identify planets between the orbits of planet1 and planet2
    start_index = planets.index(planet1) + 1
    end_index = planets.index(planet2)
    if start_index > end_index:
        start_index, end_index = end_index, start_index

    # Return the identified planets as a tuple
    return tuple(planets[start_index:end_index])