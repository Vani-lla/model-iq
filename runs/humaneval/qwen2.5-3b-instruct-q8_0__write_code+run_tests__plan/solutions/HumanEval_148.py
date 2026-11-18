def bf(planet1, planet2):
    # Define the list of planets in the solar system
    planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']

    # Check if both planet1 and planet2 are valid planets
    if planet1 not in planets or planet2 not in planets:
        return ()

    # Sort the list of planets based on their proximity to the Sun
    sorted_planets = sorted(planets)

    # Find the indices of planet1 and planet2 in the sorted list
    index1 = sorted_planets.index(planet1)
    index2 = sorted_planets.index(planet2)

    # Slice the list to get the planets between the indices of planet1 and planet2
    between_planets = sorted_planets[index1+1:index2]

    # Return the sliced list as a tuple
    return tuple(between_planets)