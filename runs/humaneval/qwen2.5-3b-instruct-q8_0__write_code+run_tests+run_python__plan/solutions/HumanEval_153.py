def Strongest_Extension(class_name, extensions):
    strongest_extension = None
    strength = float('-inf')
    for extension in extensions:
        uppercase_count = sum(1 for char in extension if char.isupper())
        lowercase_count = sum(1 for char in extension if char.islower())
        current_strength = uppercase_count - lowercase_count
        if current_strength > strength:
            strength = current_strength
            strongest_extension = extension
        elif current_strength == strength and extension < strongest_extension:
            strongest_extension = extension
    return class_name + '.' + strongest_extension