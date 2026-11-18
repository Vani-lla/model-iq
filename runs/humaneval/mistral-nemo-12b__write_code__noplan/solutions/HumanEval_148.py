def bf(planet1, planet2):
    planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']
    
    planet1_index = planets.index(planet1)
    planet2_index = planets.index(planet2)
    
    if planet1_index < 0 or planet2_index < 0:
        return ()
    
    return tuple(planets[min(planet1_index, planet2_index) + 1:max(planet1_index, planet2_index)])