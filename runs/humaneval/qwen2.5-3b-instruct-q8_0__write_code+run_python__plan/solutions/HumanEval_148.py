def bf(planet1, planet2):
    # Define the list of planets in order from closest to farthest from the Sun
    planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']

    # Check if planet1 and planet2 are valid planets
    if planet1 not in planets or planet2 not in planets:
        return ()

    # Find the indices of planet1 and planet2
    index1 = planets.index(planet1)
    index2 = planets.index(planet2)

    # Extract the sublist of planets between the indices
    sublist = planets[index1+1:index2]

    # Return the sorted sublist as a tuple
    return tuple(sorted(sublist))