def Strongest_Extension(class_name, extensions):
    def calculate_strength(extension):
        uppercase_count = sum(1 for letter in extension if letter.isupper())
        lowercase_count = sum(1 for letter in extension if letter.islower())
        return uppercase_count - lowercase_count

    strongest_extension = max(extensions, key=calculate_strength)
    return f'{class_name}.{strongest_extension}'
