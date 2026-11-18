def Strongest_Extension(class_name, extensions):
    strongest = extensions[0]
    for extension in extensions[1:]:
        cap = sum(1 for char in extension if char.isupper())
        sm = sum(1 for char in extension if char.islower())
        if cap - sm > 0 or (cap - sm == 0 and extension < strongest):
            strongest = extension
    return f'{class_name}.{strongest}'